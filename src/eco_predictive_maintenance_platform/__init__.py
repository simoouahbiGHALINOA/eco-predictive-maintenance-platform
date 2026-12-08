"""Score synthetic or collected equipment readings against thresholds."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Reading:
    vibration_mm_s: float
    temperature_c: float


@dataclass(frozen=True)
class Assessment:
    score: float
    status: str


def _normalized(value: float, warning: float, critical: float) -> float:
    if not all(isfinite(item) for item in (value, warning, critical)):
        raise ValueError("readings and thresholds must be finite")
    if warning < 0 or critical <= warning:
        raise ValueError("thresholds must satisfy 0 <= warning < critical")
    if value < 0:
        raise ValueError("reading values must not be negative")
    return min(1.0, max(0.0, (value - warning) / (critical - warning)))


def assess(
    reading: Reading,
    *,
    vibration_warning: float = 4.0,
    vibration_critical: float = 10.0,
    temperature_warning: float = 70.0,
    temperature_critical: float = 100.0,
) -> Assessment:
    """Return the maximum normalized signal and a conservative band."""
    score = max(
        _normalized(reading.vibration_mm_s, vibration_warning, vibration_critical),
        _normalized(reading.temperature_c, temperature_warning, temperature_critical),
    )
    status = "high" if score >= 1.0 else "elevated" if score > 0 else "low"
    return Assessment(score=score, status=status)
