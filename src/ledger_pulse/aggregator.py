from collections import defaultdict, deque
from statistics import mean, median
from typing import Deque, Dict, Iterable, Sequence


def channel_average(records: Iterable[object], window: int = 5) -> Dict[str, float]:
    recent: Dict[str, Deque[float]] = defaultdict(lambda: deque(maxlen=window))
    for record in records:
        name = getattr(record, "channel", "unknown")
        value = getattr(record, "amount", 0.0)
        recent[name].append(value)
    return {channel: round(mean(values), 2) for channel, values in recent.items() if values}


def coherence_index(records: Iterable[object]) -> float:
    timestamps = [getattr(record, "timestamp", 0.0) for record in records]
    if len(timestamps) < 2:
        return 0.0
    sorted_ts = sorted(timestamps)
    spans = [b - a for a, b in zip(sorted_ts, sorted_ts[1:]) if b > a]
    if not spans:
        return 0.0
    return round(median(spans) / (max(spans) or 1), 3)


def flag_unusual_channels(channel_balance: Dict[str, float], trust_scores: Dict[str, float], threshold: float = 0.4) -> Sequence[str]:
    return [channel for channel, trust in trust_scores.items() if trust < threshold]
