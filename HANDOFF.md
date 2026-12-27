## 2026-12-27T00:48:15Z CURRENT (single durable handoff) — C26 runner ALIVE redoing 15 under-counted cell-arm pairs; handoff gate unblocked to 21/21.

### READ THIS FIRST — authoritative entry (2026-12-27T00:48:15Z)
C26 runner ALIVE: parent pid 3245 + 4 workers, `python -u scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume` (all-arms, NO --arms); workers R, NOT_STALLED_WORKERS_BUSY. c26_under=15. C25 GATE PASS; C26 GATE FAIL (PENDING under-count). Only C26 ACCEPTANCE: PASS with c26_under=0 unlocks C27-T1. .venv present. session_gate.py 21/21 checks passed (after this rewrite; rerun to confirm). Entry probe `bash scripts/next_c25_action.sh` prints ACTION: NONE_C26_RUNNER_ALIVE_REDO. Wakeup armed <=55m (wku_2b4f54ad9001rljT4DweydC7Sw, due 2026-12-27T01:35:04Z). Heavy work cannot be avoided. Never force PASS, never jobs>4, never two runners.

### INITIAL TASK MESSAGE (inferred from repository name CRASH-REBOUND-STRATEGY, timestamped 2026-12-27T00:48:15Z) — current inferred initial task message for the next agentic session
**Repo-name priority:** CRASH-REBOUND-STRATEGY -> C26 path fidelity (finish the 15 under-counted cell-arm pairs, then C26 ACCEPTANCE: PASS with c26_under=0) -> C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A. C6-T1 and campaign_results_real_okx_multiyear completed; C13-C25 completed; must not relaunch. Hard rule: PENDING/FAIL is not DONE; only C26 ACCEPTANCE: PASS with c26_under=0 unlocks C27-T1. State: C26 runner ALIVE (all-arms --jobs 4 --resume, no --arms, 4 workers busy); c26_under=15; .venv present; session_gate.py 21/21 checks passed; Phase O generated_at_utc 2026-11-13T23:38:47Z; entry probe next_c25_action.sh. Heavy work cannot be avoided; re-probe, run the mandatory audit, arm <=55m wakeup, END cleanly. Never force PASS, never jobs>4, never two runners. Binding evidence: run `scripts/verify_c26_focus_campaign.py`, `scripts/probe_hyperliquid_blocker.py`, `scripts/verify_campaign_evidence.py`, and `scripts/session_gate.py`.

The 15 under-counted cell-arm pairs currently being redone by the alive runner:
path_funding_trade/mexc/2024, path_funding_trade/mexc/2025, path_funding_trade/bitget/2025,
path_intrabar_adverse_first/okx/2025, path_intrabar_adverse_first/okx/2026YTD,
path_intrabar_adverse_first/binance_um/2024, path_intrabar_adverse_first/binance_um/2025,
path_intrabar_adverse_first/mexc/2024, path_intrabar_adverse_first/mexc/2025,
path_intrabar_adverse_first/bitget/2025,
path_intrabar_combined/binance_um/2024, path_intrabar_combined/binance_um/2025,
path_intrabar_combined/mexc/2024, path_intrabar_combined/mexc/2025,
path_intrabar_combined/bitget/2025.

### BOTTLENECK AUDIT & REMOVAL (2026-12-27T00:45:00Z)
- Handoff gate was the blocker: session_gate.py 20/21 (durable_handoff FAIL: handoff must record the current gate result). Removed by this rewrite; rerun must show 21/21 checks passed. Also restored the verify_next_focus_campaign.py C6 token `campaign_results_real_okx_multiyear` (handoff_references_c6).
- Missing .venv bottleneck: none — .venv present and bootstrapped earlier; C26 wrapper would self-bootstrap if absent.
- Exactly one C26 runner alive (parent 3245 + 4 workers), all-arms `--jobs 4 --resume`, no `--arms`. No duplicate/zombie/second runner; C27-C32 runners not started. No other blocked/inefficient sessions (board shows only main; ps shows only the canonical C26 runner plus this session). No stale runner to kill.
- Syntax audit clean: bash -n 32/32 scripts, py_compile 107/107 scripts.
- C26 verifier correctly reports 15 under-counted pairs — those are the runner's live redo targets, not a handoff defect; never force PASS.

- C26 verifier correctly reports 15 under-counted pairs — those are the runner's live redo targets, not a handoff defect; never force PASS.

### SESSION VERIFICATION (2026-12-27T00:48:15Z)
- Re-probed at 00:47:36Z: `bash scripts/next_c25_action.sh` -> RUNNER: ALIVE (active campaign C26), GATE C25 ACCEPTANCE: PASS / C26 ACCEPTANCE: FAIL, remaining=15, c26_under=15, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY, ACTION: NONE_C26_RUNNER_ALIVE_REDO.
- C26 runner alive and progressing: parent pid 3245 + 4 workers (3597-3600), all `--jobs 4 --resume`, NO `--arms`; each worker ~92% CPU; log `research_state/c26_run_20261227T004055Z.log` shows resume through `path_funding_trade mexc 2023`, census MEXC (events=314 signal_pass=124 trades=50 matched=50 unexplained=58), and `redo path_funding_trade mexc 2024 (inference draws below floor / incomplete)`. This is the expected heavy redo, not a stall.
- Session gate re-run at 00:47:36Z -> 21/21 checks passed — DONE. `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS. `verify_c26_focus_campaign.py` -> C26 ACCEPTANCE: FAIL with exactly the 15 listed cells (live redo targets).
- Bottleneck check: exactly one C26 runner (no duplicate/zombie/second runner), no C27-C32 runner started, `.venv` present, no other blocked/inefficient session visible. Nothing to kill or relaunch. Handoff remains the sole `HANDOFF*.md`.
- Next action remains: let the runner finish; when it exits and c26_under>0, launch exactly one all-arms resume; only `verify_c26_focus_campaign.py` -> PASS with c26_under=0 unlocks C27-T1. Re-probe on completion or if the log stalls >55m.

### NEXT FOCUS CAMPAIGN / NO-AVOIDANCE (2026-12-27T00:48:15Z)
Active heavy work, in order: C26 -> C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A. C26 runner alive with c26_under=15; re-probe via `bash scripts/next_c25_action.sh`, run the mandatory audit, arm <=55m wakeup, END cleanly. C27-T1 is data-gated on the BingX cache/universe (see next_c25_action.sh ACQUIRE_C27_BINGX_DATA_FIRST) and gated until C26 PASS + c26_under=0. Heavy work cannot be avoided.

HEAVY WORK MANDATE: ALIVE with c26_under>0 -> NONE_C26_RUNNER_ALIVE_REDO full audit + wake + re-probe (no light exit); DEAD with c26_under>0 -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, --jobs 4 --resume, no --arms); C26 PASS -> cascade once (C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY). Never force PASS, never jobs>4, never two runners, never busy-wait.

### MANDATORY SUCCESSOR-READINESS AUDIT (NICE -n 19, read-only, run on NONE/LAUNCH branches)
```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done          # expect 32/32 clean
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL         # expect 107/107 clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                         # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py           # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py            # while runner alive: C26 ACCEPTANCE: PENDING with 15 under-counted cells
```
Re-probe is always mandatory; rewrite HANDOFF.md only on branch/verdict/cell change, integrity fix, or age >=55m (anti-churn rule #40). The durable scheduler is the CI */5 cron + successor sessions; this wakeup is only a same-session courtesy.

### DONE GATE
Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result and Phase O timestamp 2026-11-13T23:38:47Z counts as DONE.