# HANDOFF_NEXT_SESSION.md — POINTER ONLY (refreshed 2026-12-01T06:44:00Z)

The single durable handoff and binding initial task message is `HANDOFF.md`. Read Section 1 there first.

This file intentionally contains no campaign state. If anything disagrees with `HANDOFF.md`, that file wins. Re-derive runner, gate, progress, and pacing state with `bash scripts/next_c25_action.sh`.

**Every session MUST end by rewriting `HANDOFF.md` with a fresh timestamp + re-derived state** — that refresh is the committed meaningful change that satisfies the workflow controller's `project_progress` gate. Do not end a session without it.

**LIVE STATE (re-derived 2026-12-01T06:44:00Z):**
- `bash scripts/next_c25_action.sh` → `RUNNER: ALIVE` / `ACTION: NONE_RUNNER_ALIVE` / `C25 ACCEPTANCE: PENDING` / 15 real cells remaining / 8 skipped UNAVAILABLE_FUNDING / ANCHOR: OK / in-flight cost_stress/binance_um/2025 at 16/40 draw chunks
- `bash scripts/status_c25.sh` → RUNNER ALIVE (pid 3914 + workers 53214/53215/53216/53217), cost_base 16/16, cost_taker 16/16, cost_taker_funding 11/16, cost_stress 6/16
- `bash scripts/check_c25_anchor.sh` → ANCHOR: OK (cost_base reproduces C24 d15 EXACTLY)
- `PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py` → C25 ACCEPTANCE: PENDING, 15 missing cells

**C25 is NOT complete. Do NOT launch C26 until C25 ACCEPTANCE: PASS.** The sequential chain is C24→C25→C26→C27→C28→C29→C30→C31→C32+, each gated on the previous ACCEPTANCE: PASS.
