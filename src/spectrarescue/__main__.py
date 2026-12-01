"""Run the Stage 1 SpectraRescue calibration-drift experiment."""
from __future__ import annotations

import json
import numpy as np

from .simulator import simulate_detector
from .calibration import fit_pixel_calibration, evaluate_recovery


def main() -> None:
    run = simulate_detector()
    gains, offsets = fit_pixel_calibration(
        run.observed_calibration_channels, run.reference_energies_kev
    )
    metrics = evaluate_recovery(
        run.observed_event_channels,
        run.event_pixel_ids,
        run.true_event_energies_kev,
        gains,
        offsets,
    )
    metrics["pixels_calibrated"] = int(gains.size)
    metrics["mean_absolute_gain_fit_error"] = float(
        np.mean(np.abs(gains - 1.0 / run.true_gain))
    )
    metrics["mean_absolute_offset_fit_error_kev"] = float(
        np.mean(np.abs(offsets + run.true_offset / run.true_gain))
    )
    metrics["validation_passed"] = bool(
        metrics["mae_after_kev"] < metrics["mae_before_kev"]
    )
    print(json.dumps(metrics, indent=2))
    if not metrics["validation_passed"]:
        raise SystemExit("Recovery did not improve the independent test set.")


if __name__ == "__main__":
    main()
