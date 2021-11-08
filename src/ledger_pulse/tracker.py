from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, Sequence

from .heuristics import (compute_velocity, channel_trust_score,
                         summarize_counterparties)


@dataclass
class TransactionRecord:
    tx_hash: str
    channel: str
    amount: float
    timestamp: float
    counterparty: str


@dataclass
class PulseSummary:
    velocity: float
    channel_balance: Dict[str, float]
    trust_scores: Dict[str, float]
    top_counterparties: Sequence[str]


class PulseTracker:
    """Track ledger activity and compute heuristic summaries."""

    def __init__(self) -> None:
        self._records: List[TransactionRecord] = []

    @property
    def records(self) -> Iterable[TransactionRecord]:
        return tuple(self._records)

    def ingest(self, raw: Mapping[str, Any]) -> TransactionRecord:
        channel = raw.get("channel", "unknown").strip() or "unknown"
        counterparty = raw.get("counterparty", "anonymous")
        timestamp = float(raw.get("timestamp", 0))
        amount = float(raw.get("amount", 0.0))
        record = TransactionRecord(
            tx_hash=raw.get("tx_hash", f"tx-{len(self._records)}"),
            channel=channel,
            amount=amount,
            timestamp=timestamp,
            counterparty=counterparty,
        )
        self._records.append(record)
        return record

    def summary(self) -> PulseSummary:
        timestamps = [record.timestamp for record in self._records]
        velocity = compute_velocity(timestamps)
        channel_balance: Dict[str, float] = {}
        channel_interactions: Dict[str, int] = {}
        for record in self._records:
            channel_balance[record.channel] = channel_balance.get(record.channel, 0.0) + record.amount
            channel_interactions[record.channel] = channel_interactions.get(record.channel, 0) + 1

        trust_scores = {
            channel: channel_trust_score(volume, channel_interactions[channel])
            for channel, volume in channel_balance.items()
        }
        top_counterparties = summarize_counterparties(self._records)
        return PulseSummary(
            velocity=velocity,
            channel_balance=channel_balance,
            trust_scores=trust_scores,
            top_counterparties=top_counterparties,
        )

    def recent_counterparties(self, limit: int = 5) -> Sequence[str]:
        return summarize_counterparties(self._records[-limit:], limit=limit)
