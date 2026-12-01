# HANDOFF_NEXT_SESSION.md — POINTER ONLY (refreshed 2026-12-01T07:36:26Z)

The single durable handoff and binding initial task message is `HANDOFF.md`. Read Section 1 there first.

This file intentionally contains no campaign state. If anything disagrees with `HANDOFF.md`, that file wins. Re-derive runner, gate, progress, and pacing state with `bash scripts/next_c25_action.sh`.

**Every session MUST end by rewriting `HANDOFF.md` with a fresh timestamp + re-derived state** — that refresh is the committed meaningful change that satisfies the workflow controller's `project_progress` gate (see HANDOFF.md bottleneck #13/#16). Do not end a session without it.