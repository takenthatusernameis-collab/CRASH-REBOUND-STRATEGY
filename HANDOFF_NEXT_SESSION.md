# HANDOFF_NEXT_SESSION.md — POINTER ONLY (converted 2026-12-07T00:38:17Z)

The single durable handoff and binding initial task message for the next agentic work session is `HANDOFF.md` (Section: "INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION"). That file is the source of truth and wins on any disagreement.

This file intentionally carries no campaign state. It previously held a full conflicting snapshot claiming C25 was a terminal NO_GO (`C25_NO_GO_ROBUST_TO_COST`) and that C26–C32 are permanently blocked — directly contradicting `HANDOFF.md`'s live state (runner ALIVE, 16 real cells remaining, `C25 ACCEPTANCE: PENDING`, `ANCHOR: OK`). Per the single-source-of-truth rule, `HANDOFF.md` wins; this file is converted to a pointer.

Re-derive live state at session start with `bash scripts/next_c25_action.sh`.

**END OF HANDOFF_NEXT_SESSION.md — POINTER ONLY**
