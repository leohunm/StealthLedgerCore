# Architectural Notes

- `PulseTracker` keeps a simple append-only history so the heuristics can re-evaluate windows without caching stale refs.
- `channel_average`, `coherence_index`, and `flag_unusual_channels` mirror the kinds of checks I keep in my notebooks for suspicious throughput.
- CLI helpers stay text-oriented so it is easy to drop them into a cron job or ad-hoc shell script later.

## Future ideas

1. Add a small scraper to pull real ledger feeds.
2. Persist summaries to a CSV/JSON ledger for offline comparison.
3. Introduce lightweight alerts that can push to terminal-notify or Slack webhooks without bundling a full stack.
