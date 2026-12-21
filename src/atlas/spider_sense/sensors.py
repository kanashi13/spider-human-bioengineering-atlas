"""Synthetic sensor-channel readings and z-score helpers."""

import statistics
from dataclasses import dataclass, field


@dataclass(frozen=True)
class SensorReading:
    """One timestamped sensor value."""

    timestamp: float
    channel: str
    value: float
    unit: str = "au"


@dataclass
class SensorChannel:
    """Running baseline and gain for a synthetic sensor channel."""

    name: str
    baseline: float = 0.0
    gain: float = 1.0
    history: list[float] = field(default_factory=list)

    def read(self, value: float, timestamp: float) -> SensorReading:
        """Record a reading and return it."""
        self.history.append(value)
        return SensorReading(timestamp, self.name, value * self.gain)

    def z_score(self) -> float:
        """Return the z-score of the latest reading; zero for insufficient history."""
        if len(self.history) == 0:
            return 0.0
        std = statistics.pstdev(self.history)
        if std == 0:
            return 0.0
        mean = statistics.mean(self.history)
        return (self.history[-1] - mean) / std


def default_channels() -> dict[str, SensorChannel]:
    """Create the four baseline synthetic sensor channels."""
    return {
        "vibration": SensorChannel("vibration"),
        "pressure": SensorChannel("pressure"),
        "proximity": SensorChannel("proximity"),
        "temp": SensorChannel("temp"),
    }
