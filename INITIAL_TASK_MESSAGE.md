# INITIAL TASK MESSAGE — POINTER ONLY (refreshed 2026-12-05T12:10:38Z)

The single durable initial task message for the next agentic work session is in **`HANDOFF.md`** (Section: "INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION"). That file is the source of truth and wins on any disagreement.

This file intentionally carries no campaign state to avoid stale/conflicting snapshots. Re-derive live state at session start with:

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```

Then follow the branch guidance in `HANDOFF.md`. Every session MUST end by rewriting `HANDOFF.md` with a fresh timestamp + re-derived state (see HANDOFF.md § Completion Contract).