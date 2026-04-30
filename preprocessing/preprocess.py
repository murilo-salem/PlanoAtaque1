from __future__ import annotations

import json
from dataclasses import dataclass, field
from functools import partial
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import requests
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import SelectKBest, mutual_info_classif
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder


NSL_KDD_HF_REPO = "Mireu-Lab/NSL-KDD"
CICIDS2017_HF_REPO = "c01dsnap/CIC-IDS2017"

CICIDS2017_DEFAULT_FILES = [
    "Monday-WorkingHours.pcap_ISCX.csv",
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Wednesday-workingHours.pcap_ISCX.csv",
    "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv",
    "Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv",
    "Friday-WorkingHours-Morning.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
]


@dataclass(slots=True)
class RemoteArtifact:
    name: str
    urls: list[str]


@dataclass(slots=True)
class DatasetConfig:
    dataset_name: str
    data_dir: Path
    initial_feature_cap: int = 8
    test_size: float = 0.2
    random_state: int = 42
    max_preprocess_train_rows: int | None = None
    max_preprocess_test_rows: int | None = None
    max_train_samples: int | None = 256
    max_test_samples: int | None = 256
    cicids_files: list[str] | None = None
    cicids_rows_per_file: int | None = 25_000
    request_timeout: int = 120
    use_local_only: bool = False

    def __post_init__(self) -> None:
        self.dataset_name = self.dataset_name.lower()
        self.data_dir = Path(self.data_dir)


@dataclass(slots=True)
class PreparedDataset:
    dataset_name: str
    X_train: np.ndarray
    X_test: np.ndarray
    y_train: np.ndarray
    y_test: np.ndarray
    feature_names: list[str]
    metadata: dict[str, Any] = field(default_factory=dict)


def get_dataset_sources(dataset_name: str) -> list[RemoteArtifact]:
    dataset_name = dataset_name.lower()
    if dataset_name == "nsl_kdd":
        base = f"https://huggingface.co/datasets/{NSL_KDD_HF_REPO}/resolve/main"
        return [
            RemoteArtifact(
                name="train.csv",
                urls=[f"{base}/train.csv?download=true"],
            ),
            RemoteArtifact(
                name="test.csv",
                urls=[f"{base}/test.csv?download=true"],
            ),
        ]
    if dataset_name == "cicids2017":
        base = f"https://huggingface.co/datasets/{CICIDS2017_HF_REPO}/resolve/main"
        files = CICIDS2017_DEFAULT_FILES
        return [
            RemoteArtifact(
                name=file_name,
                urls=[f"{base}/{file_name}?download=true"],
            )
            for file_name in files
        ]
    raise ValueError(f"Unsupported dataset: {dataset_name}")


def _download_artifact(
    artifact: RemoteArtifact,
    dataset_dir: Path,
    timeout: int,
    use_local_only: bool,
) -> Path:
    destination = dataset_dir / artifact.name
    if destination.exists():
        return destination
    if use_local_only:
        raise FileNotFoundError(
            f"Artifact {artifact.name} is missing in {dataset_dir} and use_local_only=True."
        )

    dataset_dir.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    for url in artifact.urls:
        try:
            with requests.get(url, stream=True, timeout=timeout) as response:
                response.raise_for_status()
                with destination.open("wb") as output_handle:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        if chunk:
                            output_handle.write(chunk)
            return destination
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{url}: {exc}")
            if destination.exists():
                destination.unlink()
    joined = "\n".join(errors)
    raise RuntimeError(f"Unable to download {artifact.name}.\n{joined}")


def ensure_dataset_files(config: DatasetConfig) -> dict[str, Path]:
    dataset_dir = config.data_dir / config.dataset_name
    artifacts = get_dataset_sources(config.dataset_name)
    if config.dataset_name == "cicids2017" and config.cicids_files:
        selected = set(config.cicids_files)
        artifacts = [artifact for artifact in artifacts if artifact.name in selected]
    return {
        artifact.name: _download_artifact(
            artifact=artifact,
            dataset_dir=dataset_dir,
            timeout=config.request_timeout,
            use_local_only=config.use_local_only,
        )
        for artifact in artifacts
    }


def _normalize_columns(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = [column.strip() for column in frame.columns]
    return frame


def _coerce_numeric_columns(frame: pd.DataFrame) -> pd.DataFrame:
    cleaned = frame.copy()
    for column in cleaned.columns:
        if cleaned[column].dtype == "O":
            candidate = pd.to_numeric(cleaned[column], errors="coerce")
            if candidate.notna().mean() > 0.95:
                cleaned[column] = candidate
    return cleaned


def _select_stratified_indices(
    y: np.ndarray,
    max_samples: int | None,
    random_state: int,
) -> np.ndarray:
    if max_samples is None or y.shape[0] <= max_samples:
        return np.arange(y.shape[0])

    classes, counts = np.unique(y, return_counts=True)
    if max_samples < classes.size:
        raise ValueError(
            f"max_samples={max_samples} is too small to preserve all {classes.size} classes."
        )

    proportions = counts / counts.sum()
    desired = proportions * max_samples
    allocations = np.floor(desired).astype(int)
    allocations = np.maximum(allocations, 1)
    allocations = np.minimum(allocations, counts)

    while allocations.sum() > max_samples:
        reducible = np.where(allocations > 1)[0]
        if reducible.size == 0:
            break
        idx = reducible[np.argmax(allocations[reducible] - desired[reducible])]
        allocations[idx] -= 1

    while allocations.sum() < max_samples:
        expandable = np.where(allocations < counts)[0]
        if expandable.size == 0:
            break
        idx = expandable[np.argmax(desired[expandable] - allocations[expandable])]
        allocations[idx] += 1

    rng = np.random.default_rng(random_state)
    sampled_parts: list[np.ndarray] = []
    for class_value, allocation in zip(classes, allocations, strict=True):
        class_indices = np.where(y == class_value)[0]
        sampled = rng.choice(class_indices, size=allocation, replace=False)
        sampled_parts.append(np.sort(sampled))

    sampled_indices = np.sort(np.concatenate(sampled_parts))
    return sampled_indices


def _sample_split(
    X: np.ndarray,
    y: np.ndarray,
    max_samples: int | None,
    random_state: int,
) -> tuple[np.ndarray, np.ndarray]:
    sampled_indices = _select_stratified_indices(y, max_samples, random_state)
    return X[sampled_indices], y[sampled_indices]


def _sample_frame_and_target(
    X: pd.DataFrame,
    y: pd.Series,
    max_rows: int | None,
    random_state: int,
) -> tuple[pd.DataFrame, pd.Series]:
    sampled_indices = _select_stratified_indices(y.to_numpy(dtype=int), max_rows, random_state)
    return (
        X.iloc[sampled_indices].reset_index(drop=True),
        y.iloc[sampled_indices].reset_index(drop=True),
    )


def _selector_feature_names(
    selector: SelectKBest,
    input_features: list[str],
) -> list[str]:
    support = selector.get_support()
    return [name for name, keep in zip(input_features, support, strict=True) if keep]


def _build_feature_pipeline(
    train_frame: pd.DataFrame,
) -> tuple[ColumnTransformer, list[str]]:
    categorical_columns = train_frame.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()
    numeric_columns = [
        column for column in train_frame.columns if column not in categorical_columns
    ]

    transformers: list[tuple[str, Pipeline, list[str]]] = []
    if numeric_columns:
        transformers.append(
            (
                "numeric",
                Pipeline(
                    steps=[
                        ("imputer", SimpleImputer(strategy="median")),
                        ("scaler", MinMaxScaler()),
                    ]
                ),
                numeric_columns,
            )
        )
    if categorical_columns:
        transformers.append(
            (
                "categorical",
                Pipeline(
                    steps=[
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        (
                            "encoder",
                            OneHotEncoder(
                                handle_unknown="ignore",
                                sparse_output=False,
                            ),
                        ),
                    ]
                ),
                categorical_columns,
            )
        )

    preprocessor = ColumnTransformer(
        transformers=transformers,
        remainder="drop",
        verbose_feature_names_out=False,
    )
    return preprocessor, categorical_columns


def _load_nsl_kdd(files: dict[str, Path]) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    train_frame = pd.read_csv(files["train.csv"])
    test_frame = pd.read_csv(files["test.csv"])

    train_frame = _normalize_columns(train_frame)
    test_frame = _normalize_columns(test_frame)

    y_train = train_frame["class"].astype(str).str.strip().str.lower().ne("normal").astype(int)
    y_test = test_frame["class"].astype(str).str.strip().str.lower().ne("normal").astype(int)
    X_train = train_frame.drop(columns=["class"])
    X_test = test_frame.drop(columns=["class"])
    return X_train, X_test, y_train, y_test


def _load_cicids2017(
    files: dict[str, Path],
    selected_files: list[str] | None,
    rows_per_file: int | None,
    test_size: float,
    random_state: int,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    selected = selected_files or CICIDS2017_DEFAULT_FILES
    frames: list[pd.DataFrame] = []

    for file_name in selected:
        file_path = files[file_name]
        frame = pd.read_csv(file_path, nrows=rows_per_file, low_memory=False)
        frame = _normalize_columns(frame)
        frame = frame.loc[:, ~frame.columns.str.contains("^Unnamed")]
        frames.append(frame)

    dataset = pd.concat(frames, axis=0, ignore_index=True)
    dataset = _coerce_numeric_columns(dataset)
    dataset = dataset.replace([np.inf, -np.inf], np.nan)
    dataset = dataset.dropna(axis=0, subset=["Label"])

    y = (
        dataset["Label"]
        .astype(str)
        .str.strip()
        .str.upper()
        .ne("BENIGN")
        .astype(int)
    )
    X = dataset.drop(columns=["Label"])

    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )


def prepare_dataset(config: DatasetConfig) -> PreparedDataset:
    files = ensure_dataset_files(config)
    if config.dataset_name == "nsl_kdd":
        X_train_frame, X_test_frame, y_train_series, y_test_series = _load_nsl_kdd(files)
    elif config.dataset_name == "cicids2017":
        X_train_frame, X_test_frame, y_train_series, y_test_series = _load_cicids2017(
            files=files,
            selected_files=config.cicids_files,
            rows_per_file=config.cicids_rows_per_file,
            test_size=config.test_size,
            random_state=config.random_state,
        )
    else:
        raise ValueError(f"Unsupported dataset: {config.dataset_name}")

    X_train_frame = _coerce_numeric_columns(_normalize_columns(X_train_frame))
    X_test_frame = _coerce_numeric_columns(_normalize_columns(X_test_frame))
    X_train_frame = X_train_frame.replace([np.inf, -np.inf], np.nan)
    X_test_frame = X_test_frame.replace([np.inf, -np.inf], np.nan)
    raw_train_rows = int(X_train_frame.shape[0])
    raw_test_rows = int(X_test_frame.shape[0])
    X_train_frame, y_train_series = _sample_frame_and_target(
        X_train_frame,
        y_train_series,
        config.max_preprocess_train_rows,
        config.random_state,
    )
    X_test_frame, y_test_series = _sample_frame_and_target(
        X_test_frame,
        y_test_series,
        config.max_preprocess_test_rows,
        config.random_state,
    )

    preprocessor, categorical_columns = _build_feature_pipeline(X_train_frame)
    X_train_processed = preprocessor.fit_transform(X_train_frame)
    X_test_processed = preprocessor.transform(X_test_frame)
    preprocessed_feature_names = preprocessor.get_feature_names_out().tolist()

    k_best = min(config.initial_feature_cap, X_train_processed.shape[1])
    selector = SelectKBest(
        score_func=partial(mutual_info_classif, random_state=config.random_state),
        k=k_best,
    )
    X_train_selected = selector.fit_transform(X_train_processed, y_train_series)
    X_test_selected = selector.transform(X_test_processed)
    selected_feature_names = _selector_feature_names(selector, preprocessed_feature_names)

    final_scaler = MinMaxScaler()
    X_train_scaled = final_scaler.fit_transform(X_train_selected)
    X_test_scaled = final_scaler.transform(X_test_selected)

    y_train = y_train_series.to_numpy(dtype=int)
    y_test = y_test_series.to_numpy(dtype=int)

    X_train_scaled, y_train = _sample_split(
        X_train_scaled,
        y_train,
        config.max_train_samples,
        config.random_state,
    )
    X_test_scaled, y_test = _sample_split(
        X_test_scaled,
        y_test,
        config.max_test_samples,
        config.random_state,
    )

    metadata = {
        "dataset_name": config.dataset_name,
        "raw_train_samples": raw_train_rows,
        "raw_test_samples": raw_test_rows,
        "preprocess_train_rows": int(X_train_frame.shape[0]),
        "preprocess_test_rows": int(X_test_frame.shape[0]),
        "post_sample_train_samples": int(X_train_scaled.shape[0]),
        "post_sample_test_samples": int(X_test_scaled.shape[0]),
        "initial_feature_cap": int(k_best),
        "selected_feature_names": selected_feature_names,
        "categorical_columns": categorical_columns,
        "class_balance_train": {
            "benign": int((y_train == 0).sum()),
            "attack": int((y_train == 1).sum()),
        },
        "class_balance_test": {
            "benign": int((y_test == 0).sum()),
            "attack": int((y_test == 1).sum()),
        },
    }

    return PreparedDataset(
        dataset_name=config.dataset_name,
        X_train=np.asarray(X_train_scaled, dtype=float),
        X_test=np.asarray(X_test_scaled, dtype=float),
        y_train=np.asarray(y_train, dtype=int),
        y_test=np.asarray(y_test, dtype=int),
        feature_names=selected_feature_names,
        metadata=metadata,
    )


def save_metadata(metadata: dict[str, Any], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        json.dump(metadata, handle, indent=2, sort_keys=True)
