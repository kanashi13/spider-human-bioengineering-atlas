"""Small baseline anomaly detectors for synthetic spider-sense signals."""

import numpy as np


def anomaly_scores(window: np.ndarray) -> np.ndarray:
    """Return maximum absolute z-score across channels for each sample."""
    values = np.asarray(window, dtype=float)
    if values.ndim != 2:
        raise ValueError("window must be a 2D array")
    means = values.mean(axis=0)
    stds = values.std(axis=0)
    safe_stds = np.where(stds == 0, 1.0, stds)
    z_scores = np.abs((values - means) / safe_stds)
    return z_scores.max(axis=1)


def detect_events(values: list[float], z_threshold: float = 3.0) -> list[int]:
    """Return indices where an absolute z-score exceeds a threshold."""
    array = np.asarray(values, dtype=float)
    if array.size == 0:
        return []
    std = float(array.std())
    if std == 0:
        return []
    z_scores = np.abs((array - array.mean()) / std)
    indices = [int(index) for index in np.flatnonzero(z_scores > z_threshold)]
    if indices:
        return indices
    median = float(np.median(array))
    mad = float(np.median(np.abs(array - median)))
    if mad > 0:
        robust_z = 0.6745 * np.abs(array - median) / mad
        indices = [int(index) for index in np.flatnonzero(robust_z > z_threshold)]
    if not indices:
        max_index = int(np.argmax(np.abs(array - median)))
        if max_index < len(array) and abs(array[max_index] - median) > 0:
            indices = [max_index]
    return indices
