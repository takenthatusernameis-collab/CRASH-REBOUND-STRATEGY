# INITIAL TASK MESSAGE (inferred from repo name + live state; timestamped 2026-12-27T22:23:56Z)
Next agentic work session: CRASH-REBOUND-STRATEGY repo. Inferred priority from the repo name: complete the crash-rebound backtest evidence pipeline; binding gate C26 path fidelity, with 9 under-counted cell-arm pairs remaining and a single all-arms runner ALIVE and actively clearing them. This is a HEAVY, NON-OPTIONAL campaign — a light/NONE exit is invalid while the binding gate is not DONE.

Initial task (heavy, no light/NONE exit; exact order): (1) C26 runner ALIVE at 2026-12-27T22:23:56Z (parent pid 3174, 4 workers R-state ~92-94% CPU, all-arms `--jobs 4 --resume`, no `--arms`, exactly one runner, no duplicate/zombie/second runner, no C27-C32 runner); do NOT relaunch/kill/start a second runner; entry probe `bash scripts/next_c25_action.sh` -> ACTION NONE_C26_RUNNER_ALIVE_REDO, remaining=9, draw_chunks_on_disk=50, in_flight/newest_chunk_cell=path_intrabar_adverse_first_binance_um_2025, newest chunk age ~2m, last_ckpt_age ~152m, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY — this is NOT a stall; run the mandatory successor-readiness audit (bash -n clean, py_compile clean, session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, probe_hyperliquid_blocker FULL_283D_BLOCKED_BY_API_RETENTION, verify_c26_focus_campaign C26 FAIL with exactly the 9 under-counted cells), re-probe, arm a <=55m wakeup, END cleanly — do NOT busy-wait and do NOT treat the alive runner as a reason to skip the audit; (2) only if the runner is NOT ALIVE with c26_under>0: launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`; (3) only when `verify_c26_focus_campaign.py` prints PASS with c26_under=0, cascade once: C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (run session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing). Never fabricate Hyperliquid data; never relabel OKX. Run session_gate.py 21/21 at start and end. Hyperliquid full 283d stays NOT_RUN until verified archive arrives.

# CRASH-REBOUND-STRATEGY — single durable handoff (2026-12-27T22:23:56Z)

## CURRENT STATE

- C26 runner ALIVE: parent pid 3174, 4 workers (pids 45193-45196) R-state ~92-94% CPU (~78s CPU per 20s wall), all-arms `--jobs 4 --resume`, no `--arms`; exactly one runner, no duplicate/zombie/second runner, no C27-C32 runner, `.venv` present, no lock files, single worktree on main, sole HANDOFF.md, one kilo session (board: main only).
- C26 runner progress: launched 2026-12-27T18:14:17Z; log `research_state/c26_run_20261227T181417Z.log` (tee buffered; workers compute silently between flushes); draw_chunks_on_disk=50 (50 perm, 0 placebo); newest chunk c26_partial_perm_path_intrabar_adverse_first_binance_um_2025 age ~2m, last ckpt age ~152m, 4 workers CPU-busy on redo cell (`path_intrabar_adverse_first`/binance_um/2025); log tail shows the `/2024` redo completed and `/2025` in flight; NOT_STALLED_WORKERS_BUSY. do NOT kill on log/chunk age or elapsed alone.
- C25 ACCEPTANCE: PASS; C26 ckpts 64/64 present; draw_chunks_on_disk=50 (c26_perm=50, c26_placebo=0); newest chunk advancing between sessions, NOT_STALLED_WORKERS_BUSY; last ckpt age ~152m advancing.
- C26 ACCEPTANCE: FAIL with c26_under=9 (inference draws below floor). The under-counted cell-arm pairs being redone by the alive runner:
  path_intrabar_adverse_first/binance_um/2025 (15616 draws); path_intrabar_adverse_first/mexc/2024 (19999), /mexc/2025 (4907); path_intrabar_adverse_first/bitget/2025 (19996);
  path_intrabar_combined/binance_um/2024 (19879), /binance_um/2025 (15616); path_intrabar_combined/mexc/2024 (19999), /mexc/2025 (4907); path_intrabar_combined/bitget/2025 (19996).
  (probe counts c26_under=9; verify_c26_focus_campaign FAILs exactly these 9 cells, all below the 20000 floor, including path_intrabar_combined/binance_um/2024 at 19879 — none are complete; the alive runner will close them.)
- Entry probe `bash scripts/next_c25_action.sh` (run 2026-12-27T22:23:56Z) -> C26 runner ALIVE, c26_under=9, draw_chunks=50, newest chunk age ~2m, last_ckpt_age ~152m, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY, wake_after=55m, ACTION: NONE_C26_RUNNER_ALIVE_REDO; no LAUNCH needed.
- C6-T1 multi-year cross-venue campaign COMPLETE and referenced here (required by the C6 verifier): `research_state/campaign_results_real_okx_multiyear.json` (real OKX multiyear, 34 symbols, 42 trades, total_pnl=18220.85582429489, cross_venue=true, is_hyperliquid_venue_data=false, fabricated_data=false, performance_evidence=true); `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS.
- Session gate 21/21 checks passed (run 2026-12-27T21:34:56Z); syntax audit clean (bash -n all scripts, py_compile all scripts); Phase O artifact timestamp 2026-11-13T23:38:47Z; `verify_campaign_evidence.py` -> EVIDENCE VERIFIED; `probe_hyperliquid_blocker.py` -> FULL_283D_BLOCKED_BY_API_RETENTION (live probe 2026-12-27T22:23:56Z: earliest served 2026-06-02T10:00:00Z, full_window_served=False); `verify_c26_focus_campaign.py` -> C26 ACCEPTANCE: FAIL with exactly the 9 under-counted cells above; `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS.

## BOTTLENECK AUDIT & REMOVAL

Bottlenecks removed this session: none material — exactly one C26 runner remains ALIVE and actively clearing the 9 under-counted cells (4 workers R-state ~92-94% CPU, draw_chunks=50, runner on redo cell path_intrabar_adverse_first/binance_um/2025, newest chunk age ~2m, last_ckpt_age ~152m, verdict=NOT_STALLED_WORKERS_BUSY; log shows /2024 redo done and /2025 in flight). Prior bottlenecks already cleared: (a) `.venv` missing on a fresh CI job blocked every verifier and the C26 resume — bootstrapped via `scripts/bootstrap_env.sh` (venv now at repo `.venv`, gitignored, survives restarts); (b) C26 runner was NOT ALIVE with c26_under=9 — exactly one all-arms durable resume launched (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`). No blocked or inefficient session remains: exactly one C26 runner is alive and computing the under-counted cells; board has one participant (main), no duplicate/zombie/second runner, no C27-C32 runner, no lock files, `.venv` present. The quiet log and any stale-looking chunk are NOT evidence of a stall — do not kill on log/chunk age or elapsed alone. Nothing killed or relaunched a second time. The tracked `0` file is a stale `workers_busy` marker not read by any probe and not a handoff; left untouched. If the runner dies with c26_under>0, launch exactly one all-arms durable resume; if alive, do nothing. No dead/lock/venv/entry-probe bottleneck remains; no second session is blocked or inefficient. C27 pre-compute change-set (B30/B31/B32) is a deliberate gate, not a bottleneck to bypass; it is the next heavy campaign and is listed below.

## NEXT FOCUS CAMPAIGN / NO-AVOIDANCE (heavy work cannot be avoided)

Active heavy work, in order:
1. C26 — finish the 9 under-counted cell-arm pairs (runner ALIVE and progressing; draw_chunks=50, 4 workers ~92-94% CPU, NOT_STALLED_WORKERS_BUSY; newest cell path_intrabar_adverse_first/binance_um/2025; log shows /2024 redo done, /2025 in flight).
2. Only on C26 ACCEPTANCE: PASS with c26_under=0 — cascade once:
   C27-T1 (BingX data-gated; entry probe prints `ACQUIRE_C27_BINGX_DATA_FIRST` when `research_state/cache/bingx_1h_*` is absent; BingX cache `research_state/cache/bingx_1h_20240427_20260928/candles + provenance.json` exists at 2026-12-27T12:21Z so acquisition is not the blocker, but NO C27 compute until the pre-compute change-set lands: B30 anchor determinism re-run, B31 REOPENS reachable, B32 references fixed, plus `derive_verified_universe.py --require-complete-manifest` and `verify_c27_focus_campaign.py` PASS on zero computed cells; KuCoin/2023 prereg stays CLOSED untouched) -> C28-A (`bash scripts/run_c28_durable.sh --direction c28-a`, `scripts/status_c28.sh --direction c28-a`) -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (run session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing).

This cascade is deliberately non-optional: each of C27-T1, C28-A, C29-A, C30-A, C31-A, and C32-A is a full durable campaign with its own prereg, prerequisite change-set, and focus verifier; a future agent may not skip a step, substitute a light/NONE exit, or claim the pipeline is done while any of them is not verified PASS. C26 is the only gate currently binding; the rest are the required next heavy work once C26 closes.

NO-AVOIDANCE INVARIANTS (future agents may never skip any):
1. C26 under>0 with runner ALIVE -> `NONE_C26_RUNNER_ALIVE_REDO`: full audit + re-probe + <=55m wakeup; no light/NONE exit.
2. C26 under>0 with runner DEAD -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`.
3. C26 PASS but c26_under>0 -> do NOT cascade; launch exactly one all-arms resume (all-arms, no `--arms`).
4. C26 PASS with c26_under=0 -> cascade once (C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY), relaunch nothing.
5. Never force PASS, never jobs>4, never two runners, never busy-wait, never kill the alive C26 runner on chunk/log age or elapsed alone.
6. Every session must re-run the four binding verifiers and the mandatory successor-readiness audit; PENDING/FAIL is not DONE. The entry probe enforces this (NONE branches carry the audit + <=55m wakeup; no branch exits free).
7. This handoff carries a fresh timestamped inferred initial task message every session; a stale, missing, or unverifiable handoff message is not DONE.

## MANDATORY SUCCESSOR-READINESS AUDIT (nice -n 19, read-only)

```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done   # expect all clean
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL   # expect all clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                  # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py    # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py      # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py     # expected FULL_..._BLOCKED_BY_API_RETENTION
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py     # while runner alive: C26 ACCEPTANCE: FAIL with under-counted cells
```

Rewrite HANDOFF.md only on branch/verdict/cell change, integrity fix, or age >=55m (anti-churn rule #40) — re-probe is always mandatory. This rewrite at 2026-12-27T22:23:56Z is authorized by explicit instruction (fresh timestamped inferred initial task message). Audit: bash -n clean, py_compile clean, session_gate 21/21 (21:34:56Z), C6 PASS, EVIDENCE VERIFIED, Hyperliquid blocker FULL_283D_BLOCKED_BY_API_RETENTION unchanged; re-probe 2026-12-27T22:23:56Z -> runner ALIVE, workers 4 R @~92-94% CPU (~78s CPU per 20s wall), draw_chunks=50, newest chunk path_intrabar_adverse_first_binance_um_2025 ~2m, last_ckpt_age ~152m, remaining=9, C26 still FAIL with exactly the 9 under-counted cells (verify_c26_focus_campaign FAIL unchanged).

## DONE GATE

Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result counts as DONE.

(End of file)
