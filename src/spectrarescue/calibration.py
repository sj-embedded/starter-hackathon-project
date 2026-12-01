"""Per-pixel least-squares energy calibration and independent verification."""
from __future__ import annotations

import numpy as np


def fit_pixel_calibration(
    observed_channels: np.ndarray, reference_energies_kev: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Fit E = gain * channel + offset independently for each pixel."""
    pixels = observed_channels.shape[0]
    gains = np.empty(pixels)
    offsets = np.empty(pixels)
    for pixel in range(pixels):
        design = np.column_stack(
            [observed_channels[pixel], np.ones(observed_channels.shape[1])]
        )
        gains[pixel], offsets[pixel] = np.linalg.lstsq(
            design, reference_energies_kev, rcond=None
        )[0]
    return gains, offsets


def evaluate_recovery(
    raw_channels: np.ndarray,
    pixel_ids: np.ndarray,
    true_energies_kev: np.ndarray,
    gains: np.ndarray,
    offsets: np.ndarray,
) -> dict[str, float]:
    """Compare nominal (uncorrected) and calibrated energy errors."""
    raw_error = np.abs(raw_channels - true_energies_kev)
    corrected = gains[pixel_ids] * raw_channels + offsets[pixel_ids]
    corrected_error = np.abs(corrected - true_energies_kev)
    before = float(np.mean(raw_error))
    after = float(np.mean(corrected_error))
    improvement = 100.0 * (before - after) / before if before > 0 else 0.0
    return {
        "mae_before_kev": before,
        "mae_after_kev": after,
        "error_reduction_percent": improvement,
        "events_evaluated": int(true_energies_kev.size),
    }
