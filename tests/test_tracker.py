from ledger_pulse import (
    PulseTracker,
    channel_average,
    coherence_index,
    flag_unusual_channels,
    format_summary_lines,
)


SAMPLE_TRANSACTIONS = [
    {
        "tx_hash": "tx-alpha-1",
        "channel": "relay-1",
        "amount": 1200,
        "timestamp": 1636483205,
        "counterparty": "alpha",
    },
    {
        "tx_hash": "tx-beta-1",
        "channel": "relay-1",
        "amount": 1500,
        "timestamp": 1636570408,
        "counterparty": "beta",
    },
    {
        "tx_hash": "tx-gamma-1",
        "channel": "cross",
        "amount": 450,
        "timestamp": 1636656803,
        "counterparty": "gamma",
    },
    {
        "tx_hash": "tx-alpha-2",
        "channel": "relay-1",
        "amount": 900,
        "timestamp": 1636743207,
        "counterparty": "alpha",
    },
    {
        "tx_hash": "tx-shadow-1",
        "channel": "shadow-net",
        "amount": 12100,
        "timestamp": 1636829602,
        "counterparty": "shadow",
    },
    {
        "tx_hash": "tx-shadow-2",
        "channel": "shadow-net",
        "amount": 22300,
        "timestamp": 1636916004,
        "counterparty": "shadow",
    },
]


def test_tracker_summary_tracks_balance_and_counters() -> None:
    tracker = PulseTracker()
    for payload in SAMPLE_TRANSACTIONS:
        tracker.ingest(payload)

    summary = tracker.summary()

    assert summary.channel_balance["relay-1"] == 3600
    assert summary.channel_balance["cross"] == 450
    assert summary.channel_balance["shadow-net"] == 34400
    assert "shadow" in summary.top_counterparties
    assert any(score >= 0.25 for score in summary.trust_scores.values())


def test_aggregator_helpers_flag_high_risk_channel() -> None:
    tracker = PulseTracker()
    for payload in SAMPLE_TRANSACTIONS:
        tracker.ingest(payload)

    avg = channel_average(tracker.records, window=3)
    assert round(avg["relay-1"], 2) == 1200.0
    assert avg["shadow-net"] >= 17_200

    assert coherence_index(tracker.records) > 0
    summary = tracker.summary()
    low_trust = flag_unusual_channels(summary.channel_balance, summary.trust_scores)
    assert "shadow-net" in low_trust


def test_cli_format_highlights_flags() -> None:
    tracker = PulseTracker()
    for payload in SAMPLE_TRANSACTIONS:
        tracker.ingest(payload)

    summary = tracker.summary()
    report = list(format_summary_lines(summary))
    assert any("Flagged channels" in line for line in report)
