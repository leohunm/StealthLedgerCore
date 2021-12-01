from typing import Iterable

from .aggregator import flag_unusual_channels
from .tracker import PulseSummary


def format_summary_lines(summary: PulseSummary) -> Iterable[str]:
    flagged = flag_unusual_channels(summary.channel_balance, summary.trust_scores)
    total_balance = sum(summary.channel_balance.values())
    yield f"Velocity index: {summary.velocity:.2f}"
    yield f"Total observed volume: {total_balance:.2f}"
    yield "Top counterparties: " + ", ".join(summary.top_counterparties)
    if flagged:
        yield "Flagged channels: " + ", ".join(flagged)


def simple_report(summary: PulseSummary) -> str:
    return "\n".join(format_summary_lines(summary))
