# Agent Handoff — POINTER ONLY (refreshed 2026-11-29T11:07:51Z)

This file is not a source of truth and intentionally contains no campaign state.

Read `HANDOFF.md` first. It is the single durable handoff and the binding timestamped initial task message for the next agentic session. `INITIAL_TASK_MESSAGE.md` is also a pointer only. Re-derive all runner, gate, progress, and pacing state with `bash scripts/next_c25_action.sh`; do not use stale values from any pointer file.