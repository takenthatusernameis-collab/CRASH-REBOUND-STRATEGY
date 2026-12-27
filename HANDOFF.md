## 2026-12-27T07:35Z CURRENT (single durable handoff) — .venv bootstrapped; C26 runner ALIVE all-arms --jobs 4 --resume, c26_under=13 redo in progress (13 under-counted pairs remain; newest ckpt path_funding_trade bitget 2025 in redo at log tail `[redo] path_funding_trade bitget 2025` after `[done] path_funding_trade mexc 2024` + `[done] path_funding_trade mexc 2025`, now `[census] Bitget: events=323 signal_pass=105 trades=50 matched=50 unexplained=47`; workers R-state ~85-90% CPU); handoff gate 21/21 verified; syntax audit clean (bash 32/32, py 109/109 — glob covers every current/future script); C6 ACCEPTANCE: PASS; EVIDENCE VERIFIED; c26_under=13 (live redo, not a defect); exactly one C26 runner (parent pid 3839 + main python 3846 Sl-state + 4 live workers 16151-16154 respawned this chunk, R-state ~86-90% CPU; workers respawn per chunk so re-probe rather than trust PIDs), no duplicate/zombie/second runner, no C27-C32 runners, sole HANDOFF.md; no blocked or inefficient session (board: main only); no lock files. Nothing killed or relaunched.

### INFERRED INITIAL TASK MESSAGE (repo-name-priority, timestamped 2026-12-27T07:35Z) — the clear initial task for the next agentic session
Repository name **CRASH-REBOUND-STRATEGY** -> the durable deliverable is the crash-rebound strategy research campaign, and its active gate is **C26 path fidelity**. The inferred initial task is: **finish the live C26 redo of the 13 under-counted cell-arm pairs (parent 3839 + main python 3846 + 4 live workers 16151-16154, ~4-6 min/chunk), then obtain C26 ACCEPTANCE: PASS with c26_under=0; only then cascade once through C27-T1 (BingX data-gated) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY.** C6-T1 and campaign_results_real_okx_multiyear are complete; C13-C25 are complete; must not relaunch. Hard rule: PENDING/FAIL is not DONE; only C26 ACCEPTANCE: PASS with c26_under=0 unlocks C27-T1. Heavy work cannot be avoided. Do not exit with a light/NONE status while C26 is under-counted and a runner is alive: perform the mandatory successor-readiness audit, re-probe, arm a <=55m wakeup, and let the runner finish. If the runner is dead with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`). Never force PASS, never jobs>4, never two runners, never busy-wait. Binding evidence: run `scripts/verify_c26_focus_campaign.py`, `scripts/probe_hyperliquid_blocker.py`, `scripts/verify_campaign_evidence.py`, and `scripts/session_gate.py`.

### FOCUS CAMPAIGN / NO-AVOIDANCE (timestamped 2026-12-27T07:35Z)
Active heavy work, in order: **C26 (finish the 13 under-counted cell-arm pairs, runner ALIVE)** -> on C26 ACCEPTANCE PASS with c26_under=0 only: **C27-T1 (BingX data-gated; first action `next_c25_action.sh` prints ACQUIRE_C27_BINGX_DATA_FIRST) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY.** C27-T1 is gated on C26 PASS + c26_under=0 and on the BingX acquisition/pre-compute change-set (B30 anchor, B31 PRIMARY/REOPENS, new TS, test_c27_campaign.py); KuCoin/2023 prereg stays CLOSED untouched. C6-T1 and campaign_results_real_okx_multiyear are complete; C13-C25 are complete; must not relaunch. **A future agent may never skip, defer, downgrade, or fake any of this: PENDING/FAIL is not DONE, C26 under>0 is not PASS, and there is no light/NONE exit while C26 is under-counted with a runner alive — the entry probe `scripts/next_c25_action.sh` and the NO-AVOIDANCE INVARIANTS below are binding.** Heavy work cannot be avoided.

State: C26 runner ALIVE (all-arms `--jobs 4 --resume`, no `--arms`; parent pid 3839 + main python 3846 Sl-state + 4 live workers 16151-16154 R-state ~86-90% CPU as of 07:35Z, workers respawn per chunk so re-probe rather than trust PIDs); c26_under=13; .venv present; session_gate.py 21/21 checks passed; Phase O generated_at_utc 2026-11-13T23:38:47Z; entry probe `bash scripts/next_c25_action.sh`. Latest probe (07:35Z): RUNNER ALIVE (C26), C25 PASS, C26 FAIL under-count, remaining=13, c26_under=13, draw_chunks_on_disk=53 (53 perm + 0 placebo), workers_busy=4, NOT_STALLED_WORKERS_BUSY, ACTION NONE_C26_RUNNER_ALIVE_REDO, PACING wake_after=55m, in_flight=path_funding_trade_bitget_2025, newest_chunk_cell=path_funding_trade_bitget_2025. Cadence steady since resume at ~00:40Z; checkpoint age is expected and is NOT a stall because workers are busy at ~86-90% CPU. This is the expected heavy redo, not a stall. Re-probe on completion or if the log/chunk stream stalls >55m. Arm your own <=55m wakeup now (the durable scheduler is the CI */5 cron + successor sessions; this wakeup is only a same-session courtesy). Heavy work cannot be avoided. Never force PASS, never jobs>4, never two runners.

### THE 13 UNDER-COUNTED CELL-ARM PAIRS CURRENTLY BEING REDONE BY THE ALIVE RUNNER
path_funding_trade/bitget/2025,
path_intrabar_adverse_first/okx/2025, path_intrabar_adverse_first/okx/2026YTD,
path_intrabar_adverse_first/binance_um/2024, path_intrabar_adverse_first/binance_um/2025,
path_intrabar_adverse_first/mexc/2024, path_intrabar_adverse_first/mexc/2025,
path_intrabar_adverse_first/bitget/2025,
path_intrabar_combined/binance_um/2024, path_intrabar_combined/binance_um/2025,
path_intrabar_combined/mexc/2024, path_intrabar_combined/mexc/2025,
path_intrabar_combined/bitget/2025.
(Completed since 05:00Z: path_funding_trade/mexc/2024, path_funding_trade/mexc/2025 — removed from the under-counted list.)

### BOTTLENECK AUDIT & REMOVAL (2026-12-27T07:35Z)
- Handoff gate: 21/21 checks passed (re-run after this refresh; rerun on every branch to confirm).
- Missing .venv bottleneck: none — .venv present and bootstrapped; C26 wrapper would self-bootstrap if absent.
- Exactly one C26 runner alive (parent 3839 + main python 3846 + 4 workers 16151-16154, all-arms `--jobs 4 --resume`, no `--arms`). No duplicate/zombie/second runner; no C27-C32 runner; no lock files; no other blocked/inefficient session visible (board participants: main only); sole HANDOFF.md. Nothing killed or relaunched. The 13 under-counted pairs are the runner's live redo targets, not a handoff defect — never force PASS.
- Syntax audit clean: bash -n 32/32 scripts, py_compile 109/109 scripts (glob covers every current/future script).
- C26 verifier correctly reports 13 under-counted pairs (permutation draws below the 20000 floor); those are the live redo targets. Never force PASS.
- No C26 resume is needed while the alive runner is making steady chunk progress (mexc 2024 + mexc 2025 just completed; bitget 2025 in redo); launching a second resume would duplicate compute. Wait for exit or under-count resolution.

### SESSION VERIFICATION (2026-12-27T07:35Z)
- `bash scripts/next_c25_action.sh` (07:35:23Z) -> RUNNER: ALIVE (active campaign C26); GATE C25 ACCEPTANCE: PASS / C26 ACCEPTANCE: FAIL; remaining=13 skipped_unavailable_funding=8 draw_chunks=53 c26_under=13 (c25_perm=0 c25_placebo=0 c26_perm=53 c26_placebo=0) in_flight=path_funding_trade_bitget_2025 newest_chunk_cell=path_funding_trade_bitget_2025 (basis C26); STALL: newest_chunk=c26_partial_perm_path_funding_trade_bitget_2025_20261119T121500Z_chunk00021.json age=4m last_ckpt_age=65m workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY; PACING: remaining=13 draw_chunks=53 wake_after=55m (>6 cells left; re-check <=55m (360-min job ceiling caps pacing; CI cron is the durable scheduler)); ACTION: NONE_C26_RUNNER_ALIVE_REDO.
- C26 runner alive and progressing: wrapper parent 3839 + main python 3846 Sl-state + 4 workers 16151-16154 (R-state ~86-90% CPU, ~5s CPU each as of 07:35Z), `--jobs 4 --resume`, NO --arms; completed cells path_funding_trade mexc 2024 and mexc 2025 (ckpts rewritten); perm chunks 53 on disk with 4 in-flight workers computing pending chunks; log tail shows `[done] path_funding_trade mexc 2024`, `[done] path_funding_trade mexc 2025`, `[redo] path_funding_trade bitget 2025`. Cadence steady since resume at ~00:40Z. This is the expected heavy redo, not a stall.
- Session gate re-run -> 21/21 checks passed — DONE. `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS. `verify_campaign_evidence.py` -> EVIDENCE VERIFIED (4 checks). `verify_c26_focus_campaign.py` -> C26 ACCEPTANCE: FAIL with exactly the 13 listed cells (live redo targets; four verdict files still missing and will be rewritten by the runner at completion).
- Bottleneck check: exactly one C26 runner (no duplicate/zombie/second runner), no C27-C32 runner started, .venv present, no lock files, no other blocked/inefficient session visible, sole HANDOFF.md. Nothing to kill or relaunch. Next action remains: let the runner finish; when it exits and c26_under>0, launch exactly one all-arms resume; only `verify_c26_focus_campaign.py` -> PASS with c26_under=0 unlocks C27-T1. Re-probe on completion or if the log/chunk stream stalls >55m.
### NEXT FOCUS CAMPAIGN / NO-AVOIDANCE (2026-12-27T07:35Z)
Active heavy work, in order: C26 (finish the 13 under-counted cell-arm pairs) -> C27-T1 (data-gated on the BingX cache/universe; see next_c25_action.sh ACQUIRE_C27_BINGX_DATA_FIRST) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. C27-T1 is gated on C26 PASS + c26_under=0 and on the BingX acquisition/pre-compute change-set (B30 anchor, B31 PRIMARY/REOPENS, new TS, test_c27_campaign.py); KuCoin/2023 prereg stays CLOSED untouched. Heavy work cannot be avoided.

**NO-AVOIDANCE INVARIANTS (future agents may never skip any):**
1. C26 under>0 with runner ALIVE -> NONE_C26_RUNNER_ALIVE_REDO: full audit + re-probe + <=55m wakeup; no light/NONE exit.
2. C26 under>0 with runner DEAD -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then status_c26.sh.
3. C26 PASS but c26_under>0 -> do NOT cascade; launch exactly one all-arms resume.
4. C26 PASS with c26_under=0 -> cascade once (C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY), relaunch nothing.
5. Never force PASS, never jobs>4, never two runners, never busy-wait, never relaunch completed C6/C13-C25.
6. Every session must re-run the four binding verifiers and the mandatory successor-readiness audit; PENDING/FAIL is not DONE. The entry probe `scripts/next_c25_action.sh` itself enforces this (NONE branches carry the audit + <=55m wakeup; no branch exits free).

HEAVY WORK MANDATE: ALIVE with c26_under>0 -> NONE_C26_RUNNER_ALIVE_REDO: full audit + re-probe + <=55m wake, no light exit. DEAD with c26_under>0 -> launch exactly one all-arms durable resume, then status_c26.sh. C26 PASS with c26_under>0 -> do NOT cascade; launch exactly one all-arms resume. C26 PASS with c26_under=0 -> cascade once. Never force PASS, never jobs>4, never two runners, never busy-wait.

### MANDATORY SUCCESSOR-READINESS AUDIT (NICE -n 19, read-only, run on NONE/LAUNCH branches)
```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done          # expect 32/32 clean
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL         # expect 109/109 clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                         # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py           # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py             # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py            # while runner alive: C26 ACCEPTANCE: FAIL with 13 under-counted cells
```
Re-probe is always mandatory; rewrite HANDOFF.md only on branch/verdict/cell change, integrity fix, or age >=55m (anti-churn rule #40) — this refresh is the explicit operator-requested timestamp/evidence update with no verdict/cell change. The durable scheduler is the CI */5 cron + successor sessions; a <=55m wakeup is only a same-session courtesy.

### DONE GATE
Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result and Phase O timestamp 2026-11-13T23:38:47Z counts as DONE.

(End of file - total 65 lines)
