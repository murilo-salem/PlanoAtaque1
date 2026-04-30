from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.path_test_utils import (  # noqa: E402
    DATASET_PRESETS,
    PATH_TEST_ROOT,
    apply_isotonic_scaler,
    apply_platt_scaler,
    build_calibration_curve_payload,
    evaluate_scores,
    fit_isotonic_scaler,
    fit_platt_scaler,
    load_or_prepare_dataset,
    make_calibration_split,
    plot_calibration_curves,
    plot_roc_pr_curves,
    plot_threshold_curve,
    save_json,
    threshold_sweep,
    transform_for_quantum_pipeline,
)
from quantum.vqc import VQCConfig, predict_with_vqc, train_vqc_classifier  # noqa: E402


def best_threshold_row(frame: pd.DataFrame) -> pd.Series:
    ordered = frame.sort_values(
        by=["f1", "balanced_accuracy", "recall", "precision"],
        ascending=False,
    )
    return ordered.iloc[0]


def main() -> None:
    output_dir = PATH_TEST_ROOT / "threshold_calibration"
    output_dir.mkdir(parents=True, exist_ok=True)

    thresholds = np.round(np.arange(0.05, 0.951, 0.01), 2)
    summary_rows: list[dict[str, Any]] = []
    sweep_frames: list[pd.DataFrame] = []
    payload: dict[str, Any] = {"datasets": {}}

    for dataset_name, preset in DATASET_PRESETS.items():
        dataset = load_or_prepare_dataset(dataset_name)
        split = make_calibration_split(dataset, calibration_fraction=0.25, random_state=preset.seed)
        payload["datasets"][dataset_name] = {}

        for pipeline_name in ["qpca_vqc", "swap_vqc"]:
            transformed_train, transformed_targets, reducer_metadata = transform_for_quantum_pipeline(
                pipeline_name=pipeline_name,
                X_train=split.X_train,
                y_train=split.y_train,
                X_targets={"calib": split.X_calib, "test": split.X_test},
                feature_names=split.feature_names,
                preset=preset,
            )

            artifact = train_vqc_classifier(
                transformed_train,
                split.y_train,
                VQCConfig(
                    num_qubits=transformed_train.shape[1],
                    reps=3,
                    optimizer_name="cobyla",
                    maxiter=60,
                    backend="auto",
                    random_state=preset.seed,
                ),
            )
            _calib_pred, calib_probabilities = predict_with_vqc(artifact, transformed_targets["calib"])
            _test_pred, test_probabilities = predict_with_vqc(artifact, transformed_targets["test"])
            calib_scores = calib_probabilities[:, 1]
            test_scores = test_probabilities[:, 1]

            raw_calib_payload = evaluate_scores(split.y_calib, calib_scores, threshold=0.5)
            raw_test_payload = evaluate_scores(split.y_test, test_scores, threshold=0.5)

            raw_calib_sweep = threshold_sweep(
                split.y_calib,
                calib_scores,
                thresholds=thresholds,
                dataset_name=dataset_name,
                pipeline_name=pipeline_name,
                split_name="calibration",
            )
            raw_test_sweep = threshold_sweep(
                split.y_test,
                test_scores,
                thresholds=thresholds,
                dataset_name=dataset_name,
                pipeline_name=pipeline_name,
                split_name="test",
            )
            sweep_frames.extend([raw_calib_sweep, raw_test_sweep])

            chosen = best_threshold_row(raw_calib_sweep)
            tuned_threshold = float(chosen["threshold"])
            tuned_test_payload = evaluate_scores(split.y_test, test_scores, threshold=tuned_threshold)

            platt_model = fit_platt_scaler(calib_scores, split.y_calib)
            platt_scores = apply_platt_scaler(platt_model, test_scores)
            platt_payload = evaluate_scores(split.y_test, platt_scores, threshold=0.5)

            isotonic_model = fit_isotonic_scaler(calib_scores, split.y_calib)
            isotonic_scores = apply_isotonic_scaler(isotonic_model, test_scores)
            isotonic_payload = evaluate_scores(split.y_test, isotonic_scores, threshold=0.5)

            calibration_curves = {
                "raw": build_calibration_curve_payload(split.y_test, test_scores),
                "platt": build_calibration_curve_payload(split.y_test, platt_scores),
                "isotonic": build_calibration_curve_payload(split.y_test, isotonic_scores),
            }

            plot_threshold_curve(
                pd.concat([raw_calib_sweep, raw_test_sweep], ignore_index=True),
                output_dir / "plots" / f"{dataset_name}_{pipeline_name}_f1_threshold.png",
                metric="f1",
            )
            plot_calibration_curves(
                calibration_curves,
                output_dir / "plots" / f"{dataset_name}_{pipeline_name}_calibration.png",
                title=f"{dataset_name} {pipeline_name} Calibration",
            )
            plot_roc_pr_curves(
                raw_test_payload,
                output_dir / "plots" / f"{dataset_name}_{pipeline_name}",
                title_prefix=f"{dataset_name} {pipeline_name}",
            )

            payload["datasets"][dataset_name][pipeline_name] = {
                "reducer_metadata": reducer_metadata,
                "vqc_metadata": artifact.metadata,
                "loss_history": artifact.loss_history,
                "raw_calibration": raw_calib_payload,
                "raw_test": raw_test_payload,
                "tuned_test": tuned_test_payload,
                "platt_test": platt_payload,
                "isotonic_test": isotonic_payload,
                "chosen_threshold": tuned_threshold,
                "calibration_curves": calibration_curves,
            }

            summary_rows.append(
                {
                    "dataset": dataset_name,
                    "pipeline": pipeline_name,
                    "train_time_seconds": artifact.train_time_seconds,
                    "num_parameters": artifact.num_parameters,
                    "chosen_threshold": tuned_threshold,
                    "default_f1": raw_test_payload["metrics"]["f1"],
                    "tuned_f1": tuned_test_payload["metrics"]["f1"],
                    "f1_gain_threshold": tuned_test_payload["metrics"]["f1"] - raw_test_payload["metrics"]["f1"],
                    "platt_f1": platt_payload["metrics"]["f1"],
                    "isotonic_f1": isotonic_payload["metrics"]["f1"],
                    "default_precision": raw_test_payload["metrics"]["precision"],
                    "default_recall": raw_test_payload["metrics"]["recall"],
                    "default_balanced_accuracy": raw_test_payload["metrics"]["balanced_accuracy"],
                    "tuned_precision": tuned_test_payload["metrics"]["precision"],
                    "tuned_recall": tuned_test_payload["metrics"]["recall"],
                    "tuned_balanced_accuracy": tuned_test_payload["metrics"]["balanced_accuracy"],
                    "platt_balanced_accuracy": platt_payload["metrics"]["balanced_accuracy"],
                    "isotonic_balanced_accuracy": isotonic_payload["metrics"]["balanced_accuracy"],
                    "roc_auc": raw_test_payload["metrics"]["roc_auc"],
                    "pr_auc": raw_test_payload["metrics"]["pr_auc"],
                }
            )

    summary = pd.DataFrame(summary_rows).sort_values(
        by=["dataset", "tuned_f1", "f1_gain_threshold"],
        ascending=[True, False, False],
    )
    sweep_frame = pd.concat(sweep_frames, ignore_index=True)
    summary.to_csv(output_dir / "summary.csv", index=False)
    sweep_frame.to_csv(output_dir / "threshold_sweep.csv", index=False)
    save_json(payload, output_dir / "results.json")

    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
