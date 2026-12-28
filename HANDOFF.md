# CRASH-REBOUND-STRATEGY — single durable handoff

# INITIAL TASK MESSAGE (inferred from repo name + live state; timestamped 2026-12-28T17:03:50Z; refreshed after live probe 2026-12-28T17:02:53Z)

Next agentic work session: CRASH-REBOUND-STRATEGY repo. Priority inferred from the repo name (crash-rebound strategy research/backtesting): complete the crash-rebound backtest evidence pipeline; binding gate C26 path fidelity.

Live probe 2026-12-28T17:02:53Z (`bash scripts/next_c25_action.sh` -> `bash scripts/status_c26.sh`): C26 runner ALIVE and CPU-busy on `path_intrabar_combined/binance_um/2025` (single durable background_process bgp_2bc795a57001eEmlJVtS4Y6ZI9 persistent, shell PID 3059 -> main python PID 3066 + workers R-state ~90-95% CPU, log `research_state/c26_run_20261228T114639Z.log`; draw_chunks_on_disk=36, newest chunk c26_partial_perm_path_intrabar_combined_binance_um_2025_20261119T121500Z_chunk00035.json age=2m, last_ckpt_age=284m not a stall signal, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY). c26_under=4: /2025=15616, /mexc/2024=19999, /mexc/2025=4907, /bitget/2025=19996 (all <20000 floor); `path_intrabar_combined/binance_um/2024` completed this cycle with pnl=-2640037.47, perm_p=0.9544, placebo p_ge=0.9965.

ACTION: NONE_C26_RUNNER_ALIVE_REDO — re-probe, keep the single runner, wake <=45m (PACING wake_after=45m -> ~17:47Z; hard <=55m -> ~17:57Z), do NOT kill/relaunch/start a second runner. If it dies with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`) and re-probe.

Verifiers live (2026-12-28T17:02:53Z): session_gate 21/21 DONE; verify_c26_focus_campaign.py -> C26 ACCEPTANCE: FAIL with exactly the 4 under-counted cells; verify_next_focus_campaign.py -> C6 ACCEPTANCE: PASS; verify_campaign_evidence.py -> EVIDENCE VERIFIED; probe_hyperliquid_blocker.py -> FULL_283D_BLOCKED_BY_API_RETENTION (2827/6792 bars, 3965 missing, earliest served 2026-06-03T05:00:00Z); verify_c27_focus_campaign.py -> C27 ACCEPTANCE: PENDING with the 8 missing BingX cells.

Bottlenecks: none — board one participant (main), one kilo session, no messages; exactly one C26 runner, `.venv` present, no lock files, single worktree on main, sole HANDOFF.md. No multi-session blockage and no inefficient session to clear. Nothing to kill/relaunch/merge.

# CURRENT STATE

- C26 binding gate: FAIL with c26_under=4. Under-counted cells (all <20000): path_intrabar_combined/binance_um/2025 (15616), path_intrabar_combined/mexc/2024 (19999), path_intrabar_combined/mexc/2025 (4907), path_intrabar_combined/bitget/2025 (19996). `/2024` completed this cycle (pnl=-2640037.47, perm_p=0.9544, placebo p_ge=0.9965). Runner ALIVE on /2025, NOT_STALLED_WORKERS_BUSY.
- C25 ACCEPTANCE: PASS; C6 ACCEPTANCE: PASS; EVIDENCE VERIFIED; session_gate 21/21 DONE.
- Hyperliquid blocker: FULL_283D_BLOCKED_BY_API_RETENTION (earliest served 2026-06-03T05:00:00Z) — do not fabricate Hyperliquid data.
- C27 pre-compute change-set already implemented (B30/B31/B32 prereg corrections, BingX loader, verifier, 12 passing tests). BingX cache + provenance present (first_continuous_bar=2024-04-27T10:00:00+00:00, taker_bps=5.0, universe_bingx_verified.json selected_count=32). C27 PENDING — gated solely on C26 PASS with c26_under=0.
- No `.venv`, lock-file, dead-runner, duplicate-runner, or multi-session bottleneck remains.

# NEXT FOCUS CAMPAIGN (no-avoidance; heavy work cannot be skipped)

Binding gate: C26 ACCEPTANCE: PASS with c26_under=0. No light/NONE/smoke/stub/partial exit is valid while C26 is not PASS with c26_under=0.

1. C26 — finish the 4 under-counted cell-arm pairs (single runner ALIVE on `path_intrabar_combined/binance_um/2025`). Do NOT kill/relaunch/start a second runner. Re-probe <=55m. If runner dies with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`) and re-probe.
2. Only on C26 ACCEPTANCE: PASS with c26_under=0 — cascade once, in exact order, never skipping: C27-T1 (BingX data-gated; change-set implemented; zero C27 cells must hold) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (session_gate 21/21, C6 PASS, EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing).

NO-AVOIDANCE INVARIANTS (future agents may never skip any):
1. C26 under>0 with runner ALIVE -> NONE_C26_RUNNER_ALIVE_REDO: full audit + re-probe + <=55m wakeup; no light/NONE exit.
2. C26 under>0 with runner DEAD -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`.
3. C26 PASS but c26_under>0 -> do NOT cascade; launch exactly one all-arms resume (all-arms, no `--arms`).
4. C26 PASS with c26_under=0 -> C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, relaunch nothing.
5. Never force PASS, never jobs>4, never two runners, never busy-wait, never kill the alive C26 runner on chunk/log/ckpt age or elapsed alone.
6. Every session must re-run the four binding verifiers and the mandatory successor-readiness audit; PENDING/FAIL is not DONE.
7. This handoff carries a fresh timestamped inferred initial task message every session; a stale, missing, or unverifiable handoff message is not DONE.

# MANDATORY SUCCESSOR-READINESS AUDIT (nice -n 19, read-only)

```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done   # expect all clean
bash scripts/next_c25_action.sh   # entry probe (prints one ACTION line)
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL   # expect all clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                  # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py    # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py      # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py     # expected FULL_..._BLOCKED_BY_API_RETENTION
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py     # C26 ACCEPTANCE: FAIL with the 4 under-counted cells (while runner alive)
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py     # expected C27 ACCEPTANCE: PENDING with the 8 missing BingX cells
```

# DONE GATE

Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result counts as DONE.
