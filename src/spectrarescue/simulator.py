"""Synthetic pixel detector with controlled per-pixel energy calibration drift."""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass
class DetectorRun:
    reference_energies_kev: np.ndarray
    observed_calibration_channels: np.ndarray  # (pixels, reference lines)
    true_event_energies_kev: np.ndarray
    observed_event_channels: np.ndarray
    event_pixel_ids: np.ndarray
    true_gain: np.ndarray
    true_offset: np.ndarray


def simulate_detector(
    pixels: int = 64,
    events: int = 20_000,
    seed: int = 7,
    drift_strength: float = 0.06,
    calibration_noise: float = 0.12,
) -> DetectorRun:
    """Create synthetic calibration lines and independent test events.

    Channel = (energy - offset) / gain. A nominal detector would have
    gain=1 and offset=0, so raw channel values are treated as keV.
    """
    rng = np.random.default_rng(seed)
    reference = np.array([20.0, 40.0, 60.0, 80.0])
    gain = 1.0 + rng.normal(0.0, drift_strength, pixels)
    offset = rng.normal(0.0, 2.0 * drift_strength * 20.0, pixels)

    calibration = (
        (reference[None, :] - offset[:, None]) / gain[:, None]
        + rng.normal(0.0, calibration_noise, (pixels, reference.size))
    )

    pixel_ids = rng.integers(0, pixels, events)
    # A reproducible mixed spectrum, deliberately separate from calibration lines.
    components = rng.choice([0, 1, 2], size=events, p=[0.45, 0.35, 0.20])
    centres = np.array([28.0, 52.0, 72.0])
    widths = np.array([2.0, 3.0, 2.5])
    true_energy = rng.normal(centres[components], widths[components])
    true_energy = np.clip(true_energy, 5.0, 95.0)
    observed_channel = (
        (true_energy - offset[pixel_ids]) / gain[pixel_ids]
        + rng.normal(0.0, 0.08, events)
    )

    return DetectorRun(
        reference_energies_kev=reference,
        observed_calibration_channels=calibration,
        true_event_energies_kev=true_energy,
        observed_event_channels=observed_channel,
        event_pixel_ids=pixel_ids,
        true_gain=gain,
        true_offset=offset,
    )
