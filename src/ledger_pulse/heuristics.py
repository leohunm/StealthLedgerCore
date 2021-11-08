from collections import Counter
from statistics import median
from typing import Iterable, Sequence


def compute_velocity(timestamps: Sequence[float]) -> float:
    if len(timestamps) < 2:
        return 0.0
    sorted_stamps = sorted(timestamps)
    intervals = [b - a for a, b in zip(sorted_stamps, sorted_stamps[1:])]
    if not intervals or all(interval == 0 for interval in intervals):
        return float(len(timestamps))
    return float(len(intervals)) / median(intervals)


def channel_trust_score(volume: float, interactions: int) -> float:
    volume_factor = min(volume / 50_000, 0.45)
    interaction_factor = min(interactions / 8, 0.4)
    score = 1.0 - volume_factor - interaction_factor
    return round(max(0.25, score), 3)


def summarize_counterparties(records: Iterable[object], limit: int = 3) -> Sequence[str]:
    counter = Counter(getattr(record, "counterparty", "unknown") for record in records)
    return [entry for entry, _ in counter.most_common(limit)]
