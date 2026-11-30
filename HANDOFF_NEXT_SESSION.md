# HANDOFF NEXT SESSION — POINTER ONLY (refreshed 2026-11-30T07:52:23Z)

The single durable handoff for the next agentic session is **`HANDOFF.md`**. It contains the binding initial task message, the live C25 state, the sequential C25→C32 chain, guardrails, and bottleneck log. That file wins on any disagreement.

This file intentionally carries no campaign state to avoid stale/conflicting snapshots. Re-derive live state at session start with:

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```

No session may claim "no authorized work" — the heavy queue C25→C32 in `HANDOFF.md` is the authorized work. Every session MUST end by rewriting `HANDOFF.md` with a fresh timestamp + re-derived state (bottleneck #13).