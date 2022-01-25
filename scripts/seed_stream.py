"""Minimal loader to rehydrate a snapshot as though a connector wrote it."""
import json
from pathlib import Path

from ledger_pulse import PulseTracker, simple_report

FIXTURE_PATH = Path(__file__).resolve().parents[1] / "tests" / "fixtures" / "ledger_snapshot.json"


def main() -> None:
    tracker = PulseTracker()
    payload = json.loads(FIXTURE_PATH.read_text())
    for row in payload:
        tracker.ingest(row)
    print(simple_report(tracker.summary()))


if __name__ == "__main__":
    main()
