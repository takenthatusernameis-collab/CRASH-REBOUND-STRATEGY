# CRASH-REBOUND-STRATEGY — single durable handoff

# INITIAL TASK MESSAGE (inferred from repo name `CRASH-REBOUND-STRATEGY` + live state; timestamped 2026-12-28T23:09:17Z)
Next agentic work session: CRASH-REBOUND-STRATEGY repo. Priority inferred from the repo name (crash-rebound strategy research/backtesting): complete the crash-rebound backtest evidence pipeline; binding gate C26 path fidelity. C6 multi-year cross-venue acceptance is PASS: C6-T1 is implemented and the canonical artifact `campaign_results_real_okx_multiyear.json` is the C6-T1 evidence that must stay referenced by this handoff.

Live probe 2026-12-28T23:09:17Z (`bash scripts/status_c26.sh`): C26 runner ALIVE (PID 3457, python run_c26_path_fidelity_campaign.py --jobs 4 --resume; 4 workers all R state/busy on path_intrabar_combined cells; started ~23:02:03Z, ~7 min elapsed). c26_under=3 FAIL: path_intrabar_combined/mexc/2024=19999, path_intrabar_combined/mexc/2025=4907, path_intrabar_combined/bitget/2025=19996 (all <20000 permutation-draws floor). Runner on path_intrabar_combined cells; newest checkpoint under research_state/c25_draw_ckpts/. ACTION: C26_RUNNER_ALIVE_REDO — do NOT kill/relaunch/start a second runner; re-probe <=55m (by 2026-12-29T00:04:17Z) via `bash scripts/status_c26.sh` + `PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py`. If runner dies with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`) and re-probe.

Verifiers live (2026-12-28T23:07:00Z): session_gate 21/21 DONE (durable_handoff Phase O `2026-11-13T23:38:47Z`, `21/21 checks passed`); verify_c26_focus_campaign.py -> C26 ACCEPTANCE: FAIL with exactly the 3 under-counted cells; verify_next_focus_campaign.py -> C6 ACCEPTANCE: PASS (C6-T1 and `campaign_results_real_okx_multiyear` referenced); verify_campaign_evidence.py -> EVIDENCE VERIFIED; probe_hyperliquid_blocker.py -> FULL_283D_BLOCKED_BY_API_RETENTION (2820/6792 bars, 3972 missing, earliest served 2026-06-03T12:00:00Z); verify_c27_focus_campaign.py -> C27 ACCEPTANCE: PENDING with the 8 missing BingX cells (path_base/bingx/2024PARTIAL, path_base/bingx/2025, path_base/bingx/2026YTD, cost_taker_funding/bingx/2024PARTIAL, cost_taker_funding/bingx/2025, cost_taker_funding/bingx/2026YTD, path_intrabar_combined/bingx/2024PARTIAL, path_intrabar_combined/bingx/2025).

Bottlenecks: none remain as of 2026-12-28T23:08:05Z. No multi-session blockage: one board participant (main), one kilo session, no messages, one C26 runner (no duplicate, no lock file, no dead runner), `.venv` present, single worktree on main, sole `HANDOFF.md`. Hyperliquid is a documented external API-retention limit (not a session bottleneck; never fabricate). Nothing to kill/relaunch/merge; the runner is CPU-efficient (4 workers on 4 cores, all busy). No duplicate-runner/lock/dead-runner inefficiency to remove — the single alive runner must finish its path_intrabar_combined cells uninterrupted.

# CURRENT STATE

- C26 binding gate: FAIL with c26_under=3. Under-counted cells (all <20000): path_intrabar_combined/mexc/2024 (19999), path_intrabar_combined/mexc/2025 (4907), path_intrabar_combined/bitget/2025 (19996). binance_um/2025 now at floor 20000. Runner ALIVE (PID 3457 + workers) on path_intrabar_combined cells per 2026-12-28T23:06:04Z probe; re-probe <=55m (by 2026-12-29T00:01:04Z). Newest checkpoint under research_state/c25_draw_ckpts/. 4 workers on 4 CPUs fully busy (no idle-core inefficiency).
- C25 ACCEPTANCE: PASS; C6 ACCEPTANCE: PASS (C6-T1); EVIDENCE VERIFIED; session_gate 21/21 DONE (Phase O artifact `research_state/episode_edge_okx_full.json` generated_at_utc=2026-11-13T23:38:47Z).
- Hyperliquid blocker: FULL_283D_BLOCKED_BY_API_RETENTION (2820/6792 bars, 3972 missing, earliest served 2026-06-03T12:00:00Z) — do not fabricate Hyperliquid data.
- C27 pre-compute change-set already implemented (B30/B31/B32 prereg corrections, BingX loader, verifier, 12 passing tests). BingX cache + provenance present (first_continuous_bar=2024-04-27T10:00:00+00:00, taker_bps=5.0, universe_bingx_verified.json selected_count=32). C27 PENDING — gated solely on C26 PASS with c26_under=0.
- No `.venv`, lock-file, dead-runner, duplicate-runner, or multi-session bottleneck remains.

# NEXT FOCUS CAMPAIGN (no-avoidance; heavy work cannot be skipped)

Binding gate: C26 ACCEPTANCE: PASS with c26_under=0. No light/NONE/smoke/stub/partial exit is valid while C26 is not PASS with c26_under=0.

1. C26 — finish the 3 under-counted cells (single runner ALIVE on `path_intrabar_combined` cells). Do NOT kill/relaunch/start a second runner. Re-probe <=55m. If runner dies with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`) and re-probe.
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
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py     # C26 ACCEPTANCE: FAIL with the 3 under-counted cells (while runner alive)
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py     # expected C27 ACCEPTANCE: PENDING with the 8 missing BingX cells
```

# DONE GATE

Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result counts as DONE.
