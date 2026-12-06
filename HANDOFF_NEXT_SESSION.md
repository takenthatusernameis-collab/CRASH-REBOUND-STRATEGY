# HANDOFF_NEXT_SESSION.md — POINTER ONLY (converted 2026-12-06T18:57:37Z)

The single durable handoff and binding initial task message for the next agentic work session is `HANDOFF.md` (Section: "INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION"). That file is the source of truth and wins on any disagreement.

This file intentionally carries no campaign state. Re-derive live state at session start with:

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
bash scripts/check_c25_anchor.sh
```

This file was a full conflicting snapshot (18:52:39Z, 131 lines) with stale claims (64 checkpoints "present", a nonexistent `run_c25_campaign.py` resume command, nonexistent `--direction` flags on `verify_c25_focus_campaign.py`) and was converted to a pointer per the single-source-of-truth rule in `HANDOFF.md`.
