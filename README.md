# StealthLedger Pulse

A lightweight solo project that sketches a ledger observability utility for privacy-sensitive Web3 operators. It combines synthesis of anonymized on-chain feeds with developer tooling so the ledger-holder can watch for repeating patterns without storing user identities.

## Goals

- Keep the codebase readable and intentionally low dependency so it could run inside a portable shell container.
- Model both a streaming tracker and a small CLI dashboard so I can iterate through scenarios quickly.
- Stay entirely documentation-first, since I treat this as a sketchbook project that I would commit frequently while experimenting.

## Core Flow

1. **Stream collection:** pretend a connector places JSON snapshots into a working folder. The tracker normalizes every block and stamps it with derived heuristics (velocity, recurrence, channel trust score).
2. **Aggregation layer:** the metric helpers build summaries (e.g., moving medians, top counterparties, exponential decay on suspicious ratios).
3. **Reporting:** a CLI command can emit concise bullet reports. Per instructions, actual connections and builds stay theoretical, but the code depicts how the pieces connect.

## Directory layout

- `src/` - Python module that models the ledger watch logic.
- `tests/` - Unit tests that mimic typical usage patterns.
- `docs/` (future) - placeholder for walkthrough notes.

## Next steps

- Flesh out a `PulseTracker` that accepts ledger snapshots.
- Add helpers for heuristic scoring and trend detection.
- Write tests that validate aggregated output and CLI helpers.

## Usage Notes

1. Read the JSON fixtures under `tests/fixtures` to see the shape of payloads that `PulseTracker.ingest` expects.
2. Use the exported helper functions (`channel_average`, `coherence_index`, `flag_unusual_channels`) to derive health signals.
3. Call `format_summary_lines` from the CLI helpers to render a concise, human-readable digest.

## Fixtures

Fixture files mirror the lightweight, solo-project style of the tracker and make it easy to rehydrate the state inside a REPL or unit test.
