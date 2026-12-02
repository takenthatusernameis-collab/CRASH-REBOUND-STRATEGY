# HANDOFF_NEXT_SESSION — POINTER ONLY (refreshed 2026-12-02T20:56:48Z)

The single durable handoff and binding initial task message for the next agentic work session is **`HANDOFF.md`** (Section: "INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION"). That file is the source of truth and wins on any disagreement.

This file intentionally carries no campaign state, to avoid stale/conflicting snapshots (bottleneck #15/#18). Re-derive live state at session start:

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```

Then follow the branch guidance in `HANDOFF.md`. Every session MUST end by rewriting `HANDOFF.md` with a fresh timestamp + re-derived state (bottleneck #13) — that refresh is the committed meaningful change satisfying the workflow controller's `project_progress` gate.