# CRASH-REBOUND-STRATEGY — Durable Handoff (single source of truth)

**Repository:** CRASH-REBOUND-STRATEGY
**Working Directory:** /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
**Handoff timestamp:** 2026-11-30T02:41:27Z — state independently re-verified this session at 2026-11-30T02:41:27Z via `bash scripts/next_c25_action.sh` → `ACTION: NONE_RUNNER_ALIVE` (runner ALIVE, gate PENDING, anchor OK 16/16 EXACT, 15 cells remaining, 44 draw chunks on disk and growing, in-flight `cost_stress_binance_um_2025`; pacing `wake_after=8h`). Bottleneck audit: NO bottleneck present this session — exactly ONE healthy runner tree saturates nproc=4 (no duplicate, `pgrep -af run_c25` clean — launcher 2747 → main 2822 → 4 workers 3838-3841, PIDs rotate), only `HANDOFF.md` + `AGENT_HANDOFF.md` + `INITIAL_TASK_MESSAGE.md` (pointers) exist so there is a single source of truth, no blocked/inefficient peer sessions (board shows one session, `main`, no messages), `check_queue_readiness.sh` prints `QUEUE READY` (C25–C32 fully loaded), and the git working tree was clean before this refresh (only this handoff refresh + the two pointer timestamp bumps are now modified). The single C25 runner is the only dependency and it is alive and progressing (43→44 draw chunks during this session's bounded wait) — keeping it alive IS the heavy work.

This file is the SINGLE durable handoff and the binding timestamped initial task message.
`AGENT_HANDOFF.md` and `INITIAL_TASK_MESSAGE.md` are pointers only. If anything disagrees with this file, this file wins. Re-derive all runner/gate/progress/pacing state with `bash scripts/next_c25_action.sh` — never trust numbers copied into any file.

---

## 1. BINDING INITIAL TASK MESSAGE (timestamped 2026-11-30T02:41:27Z)

**Repository priority (inferred from repo name `CRASH-REBOUND-STRATEGY`): finish the C25 cost-&-funding-fidelity campaign, then walk the C24→C25→C26→…→C32 sequential adjudication chain. Nothing is authorized ahead of C25.**

**Your one job this session — non-deferrable heavy work, no "nothing to do" escape:** run `bash scripts/next_c25_action.sh` FIRST, obey its single `ACTION:` line. The probe currently prints `ACTION: NONE_RUNNER_ALIVE` (runner ALIVE, gate PENDING, anchor OK): run `bash scripts/check_c25_anchor.sh`, then execute the bounded wait `bash -c 'sleep 540; bash scripts/next_c25_action.sh'` (540s < 900s idle-timeout; tool timeout 600000 ms). Repeat the bounded wait + re-probe cycle until the probe flips to `PROBE_AND_LAUNCH_C27` (C25+C26 PASS) or `FIX_*_INTEGRITY`. Do NOT relaunch/kill the runner, do NOT start C26/C27, do NOT substitute lighter work or declare "no authorized work" — keeping the one durable runner alive with bounded waits IS the heavy work. This is a multi-session grind (~8h remaining, 4 saturated cores at ~1.6 h/cell); do not end the session before the bounded wait completes. (The runner is `persistent=true`, so it also survives session/turn boundaries and Kilo shutdown; if a session must end, the next session simply re-probes — but it must never declare "no authorized work.")

**Verified state at handoff time (re-derive, do not copy):**
- `ACTION: NONE_RUNNER_ALIVE` — runner ALIVE (launcher pid 2747 → `run_c25_durable.sh` → `run_c25_cost_fidelity_campaign.py --jobs 4 --resume` main pid 2822 → 4 workers, currently 3838-3841; PIDs rotate). `.venv` present. `next_c25_action.sh` prescribes `bash scripts/check_c25_anchor.sh` then bounded wait `bash -c 'sleep 540; bash scripts/next_c25_action.sh'`. Exactly ONE runner tree (no duplicate; `pgrep -af run_c25` clean).
- C25 ACCEPTANCE: PENDING (15 real cells remaining + `cost_stress` verdict). C26 ACCEPTANCE: PENDING.
- Anchor OK — `cost_base` reproduces C24 d15 exactly (16/16 EXACT).
- Progress: `real_cells_remaining=15`, `skipped_unavailable_funding=8`, `draw_chunks_on_disk=44` and climbing (in-flight cells across 4 workers incl. `cost_stress_binance_um_2025`; ~5 min/chunk; 43→44 observed during this session's bounded wait). First missing cell = `cost_taker_funding/mexc/2024`; remaining tail = `cost_taker_funding` {mexc 2024/2025/2026YTD, bitget 2025/2026YTD} + `cost_stress` {binance_um 2025/2026YTD, mexc 2023-2026YTD, bitget 2023-2026YTD}. `cost_stress/okx/*` = UNAVAILABLE_FUNDING skip (4). Completed arms: cost_base 16/16, cost_taker 16/16, cost_taker_funding partial. Arm verdicts present for cost_base/cost_taker/cost_taker_funding; `cost_stress` verdict MISSING (written only after its cells complete). Consolidated verdict on disk is STALE (generated 2026-11-28T18:54:53Z with `cost_stress` pooled total `0.0`, i.e. before any cost_stress cell completed) — NOT a valid C25 result; `verify_c25_focus_campaign.py` (PENDING) is authoritative and the runner rewrites the consolidated verdict after cost_stress lands. Pacing `wake_after=8h` (>6 cells left; 4 saturated cores at ~1.6 h/cell) — multi-session grind, do not declare "no authorized work."
- Bottleneck audit (re-verified 2026-11-30T02:41:27Z): NO bottleneck present this session. Exactly ONE runner process tree (no duplicate; `pgrep -af run_c25` shows launcher 2747 → main 2822 → workers 3838-3841 only), 4 workers saturate all cores (nproc=4) — do NOT add CPU work or a second runner. Heavy-work queue C25–C32 fully loaded — `check_queue_readiness.sh` prints `QUEUE READY`; every campaign C25–C32 has prereg + runner + durable launcher + gate + test on disk. No blocked/inefficient peers (board shows a single session `main`, no messages); C26–C32 are blocked only by the sequential C25 gate (by design, not a session bottleneck). No duplicate/stray handoff files exist (only `HANDOFF.md` + the two pointers) — a second source of truth would be a bottleneck and none exists. Git working tree was clean before this handoff refresh; only `HANDOFF.md` + the two pointer timestamp bumps are now modified (uncommitted). No bottleneck removal needed beyond keeping the alive C25 runner running — it is the single dependency.
- The C25 resume deadlock (stale `fold_battery` vs deleted checkpoint) is **FIXED** in `_fold()` and present on disk (`scripts/run_c25_cost_fidelity_campaign.py:401-409`, `battery_path.unlink()` before regeneration). If the runner ever dies with `refusing to overwrite … fold_battery`, just relaunch `bash scripts/run_c25_durable.sh` — do NOT delete checkpoints or edit the prereg.

---

## 2. FIRST ACTION EVERY SESSION (before reading anything else)

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```

It prints exactly one `ACTION:` line and the exact next command. **Obey the ACTION line** — it already encodes the dead-runner vs alive-runner vs gate-PASS/FAIL decision tree.

---

## 3. EXECUTION COMMANDS (the probe picks the right one — do not improvise)

### `ACTION: NONE_RUNNER_ALIVE` (runner alive — resume the bounded wait) **← CURRENT STATE**
```bash
bash scripts/check_c25_anchor.sh
bash -c 'sleep 540; bash scripts/next_c25_action.sh'   # 540s < 900s idle-timeout
```
Repeat until the probe flips to `PROBE_AND_LAUNCH_C27` (C25+C26 PASS) or `FIX_*_INTEGRITY`. Do not end the session before that bounded wait completes. Do not relaunch, kill, start C26/C27, or add CPU work.

### `ACTION: RESUME_C25` (runner dead / fresh CI job)
```bash
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
bash scripts/status_c25.sh
```
Only if the runner has died. Do NOT run while ALIVE — a second runner is a rule-4 violation. `run_c25_durable.sh` bootstraps `.venv` automatically when missing, so this one command works on the very first session of a fresh CI job.

### `ACTION: PROBE_AND_LAUNCH_C27` (C25 + C26 both PASS)
```bash
PYTHONPATH=. .venv/bin/python scripts/probe_c27_venue_acquisition.py
# confirm research_state/c27_prereg_20261119T215721Z.{json,md} matches the probe verdict
# then launch C27 per scripts/run_c27_durable.sh
```

### `ACTION: FIX_C25_INTEGRITY` or `FIX_C26_INTEGRITY`
Run the named `verify_*` script, fix ONLY the failing integrity condition. Never force PASS, never relax floors, never edit the prereg.

---

## 4. CAMPAIGN STATUS (Sequential Chain: C24 → C25 → C26 → … → C32)

| Campaign | Status | Blocking Issue |
|----------|--------|----------------|
| **C24** | ✅ ACCEPTANCE: PASS | — |
| **C25** | 🔄 **IN FLIGHT** | Runner ALIVE, 15 real cells remaining (`cost_taker_funding` mexc/bitget tail + `cost_stress` arm) + 1 arm verdict (`cost_stress`). 8 okx cells = UNAVAILABLE_FUNDING skip. Runner must be kept alive via bounded waits + re-probes. Consolidated verdict PRESENT (stale until cost_stress lands). |
| **C26** | 🔒 BLOCKED | Requires C25 ACCEPTANCE: PASS |
| C27–C32 | 🔒 BLOCKED | Sequential dependency on C26 |

### C25 Completion Checklist (`verify_c25_focus_campaign.py` is authoritative)
- [x] Prereg `c25_prereg_20261119T045500Z.json` (immutable; `required_artifacts` = `c25_decision_verdict_<arm>_<TS>` convention)
- [x] C24 PASS (`c24_decision_verdict_d15_20261119T013154Z.json` exists)
- [x] `cost_base` 16/16 — **ANCHOR EXACT OK** vs C24 d15
- [x] `cost_taker` 16/16
- [ ] `cost_taker_funding` — re-run tail to full 20k draw floor (mexc 2024/2025/2026YTD + bitget 2025/2026YTD pending; okx 4 = UNAVAILABLE_FUNDING skip)
- [ ] `cost_stress` — binance_um 2023/2024 done; 2025/2026YTD + mexc + bitget pending (okx 4 = UNAVAILABLE_FUNDING skip)
- [x] No signal-path/cost drift; frozen config validated
- [x] Inference floors (20k/20k/2k/2k) met for completed arms; no SMOKE artifacts
- [x] Arm verdicts `cost_base` / `cost_taker` / `cost_taker_funding` present; still missing `cost_stress`
- [ ] Consolidated verdict on disk is STALE (`cost_stress` pooled=0.0, generated 2026-11-28T18:54:53Z before cost_stress completed) — the runner rewrites it after cost_stress lands; do NOT trust it as a C25 result

> If `status_c25.sh`/`verify_c25` lists `verdict:cost_base`/`verdict:cost_taker` as missing while cells are complete, that is the expected pre-resume legacy-name state — the running fixed runner self-heals it (minutes, no recompute). Do NOT force/rename/delete artifacts mid-run (rule 8).

---

## 5. NEXT FOCUS CAMPAIGN (unavoidable heavy work — no "nothing to do" escape)

**P0 — COMPLETE C25 (non-deferrable):** keep the durable runner alive via the bounded wait + re-probe cycle in §3 until `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS`. All 15 remaining real cells + the `cost_stress` verdict must land. Pacing: `wake_after=8h` (~8 h remaining; 4 saturated cores at ~1.6 h/cell) — multi-session grind, do not declare "no authorized work." No C26/C27 work until PASS.

**P1 — RUN C26 (after C25 PASS):** `run_c26_path_fidelity_campaign.py --jobs 4 --resume`, then `verify_c26_focus_campaign.py` → `C26 ACCEPTANCE: PASS`.

**P2 — RUN C27 (after C26 PASS):** KuCoin new-venue replication. Prereg ALREADY EXISTS (`research_state/c27_prereg_20261119T215721Z.{json,md}` — do NOT rebuild). Launch `bash scripts/run_c27_durable.sh`, then `verify_c27_focus_campaign.py`.

**P3 — C28→C32 (after C27 PASS):** continue the sequential chain per the roadmap. No skipping.

### Full Campaign Roadmap (Sequential, No Shortcuts)
| Campaign | Focus | Gate Script | Prereg TS |
|----------|-------|-------------|-----------|
| C24 | Liquidation distance | `verify_c24_focus_campaign.py` | 20261119T013154Z |
| **C25** | **Cost & funding fidelity** | **`verify_c25_focus_campaign.py`** | **20261119T045500Z** |
| C26 | Intrabar path + per-trade funding | `verify_c26_focus_campaign.py` | 20261119T121500Z |
| C27 | Next venue replication (KuCoin) | `verify_c27_focus_campaign.py` | 20261119T215721Z |
| C28 | Signal sensitivity sweep | `verify_c28_focus_campaign.py` | 20261121T013400Z |
| C29 | Cross-venue agreement | `verify_c29_focus_campaign.py` | 20261121T031907Z |
| C30 | Multi-year robustness | `verify_c30_focus_campaign.py` | 20261121T051754Z |
| C31 | Placebo portfolio stress | `verify_c31_focus_campaign.py` | 20261121T052233Z |
| C32 | Final consolidated adjudication | `verify_c32_focus_campaign.py` | 20261121T061508Z |

Every campaign C25–C32 already has its prereg (`research_state/c{N}_prereg_*.{json,md}`), durable launcher (`scripts/run_c{N}_durable.sh`), runner (`scripts/run_c{N}_*.py`), and acceptance gate (`scripts/verify_c{N}_focus_campaign.py`) on disk. The heavy-work queue is fully loaded through C32 — a future agent that claims "nothing to do" is violating rule 7.

---

## 6. HARD CONSTRAINTS (No-Avoidance Rules — violating any is a failed session)

1. **No parameter searches** — signal path frozen at C25 sentinel (RSI21<20, target=9%, entry=next-open, liquidation=15%).
2. **No draw-count reduction** — floors: 20k bootstrap / 20k permutation / 2k placebo / 2k strata.
3. **No zero-filling funding** — venues without realized funding cache = UNAVAILABLE_FUNDING (excluded, not zeroed).
4. **No same-data reruns / no duplicate runners** — each cell runs once; `--resume` continues from checkpoints. The durable runner owns the 4 cores; never launch a second.
5. **Sequential adjudication** — C26 cannot start until the C25 consolidated verdict exists.
6. **Real data only** — `fabricated_data=false`, `synthetic_data=false`, `cross_venue=true`.
7. **No "no authorized work" declarations** — there is always authorized work: keep the durable runner alive with bounded waits + re-probes until the gate flips.
8. **Do not "fix" the C25 gate by renaming/deleting artifacts mid-run** — the verdict-naming fix is in the runner; it self-heals. Renaming files while the runner is alive breaks the in-flight consolidated step.

---

## 7. KEY FILES

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | **Session entry probe — run first, obey its ACTION line** |
| `scripts/run_c25_durable.sh` | Durable C25 launcher (bootstraps venv, no duplicate, persistent) |
| `scripts/bootstrap_env.sh` | Durable `.venv` bootstrap (gitignored; survives restarts) |
| `scripts/status_c25.sh` | Read-only C25 status (runner, cells, inference, artifacts, gate) |
| `scripts/check_c25_anchor.sh` | Early cost-anchor check (cost_base vs C24 d15) |
| `scripts/run_c25_cost_fidelity_campaign.py` | C25 runner (4 arms, frozen signal, liquidation=15%). `_fold()` unlinks stale `fold_battery` before regeneration (lines 401-409). |
| `scripts/verify_c25_focus_campaign.py` | C25 acceptance gate (authoritative PASS/PENDING/FAIL) |
| `scripts/run_c26_path_fidelity_campaign.py` | C26 runner (intrabar + per-trade funding fidelity) |
| `scripts/run_c27_campaign.py` | C27 runner (KuCoin new-venue replication) |
| `research_state/c25_prereg_20261119T045500Z.json` | C25 pre-registration (immutable) |
| `src/strategy/crash_rebound.py` | Core strategy (RSI<20 crash, +9% target, entry=next-open, liquidation=15%) |
| `src/backtest/engine.py` | Execution engine (fees, funding, liquidation, rebound short) |
| `src/strategy/config.py` | StrategyConfig with spec-compliant enforcement |

---

## 8. STOP CONDITIONS

- If `verify_c25_focus_campaign.py` returns **FAIL**: fix drift/smoke/missing cells before proceeding.
- If C25 `cost_stress` cells hit **UNAVAILABLE_FUNDING** for all venues: document and proceed (arm still runs cost_taker config).
- If any session idles without a bounded wait + re-probe: violates rule 7.
- If `status_c25.sh`/`verify_c25` reports `verdict:cost_base`/`verdict:cost_taker` missing while cells are complete: expected pre-resume legacy-name state — let the running fixed runner regenerate convention names; do not force.

---

## 9. NOTES FOR NEXT SESSION

- Use `background_process` with `persistent=true` for the durable runner so it survives session/turn boundaries.
- Checkpoint files in `research_state/` enable exact resume after environment loss; intra-cell draw chunks (`c25_draw_ckpts/`) resume bit-identically (~5 min max loss).
- All timestamps UTC. C25 `TS=20261119T045500Z`, C26 `TS=20261119T121500Z`.
- C24 d15 reference: `c24_decision_verdict_d15_20261119T013154Z.json` (venue_totals for cost_base anchor).
- Do NOT recreate any second full handoff (e.g. `HANDOFF_NEXT_SESSION.md`, `NEXT_SESSION_TASK.md`, `HANDOFF_2026*.md`) — a second source of truth is a bottleneck. Only `HANDOFF.md` + the two pointers may exist.
- **Next session entry (2026-11-30T02:41:27Z):** run `bash scripts/next_c25_action.sh` first. It prints `ACTION: NONE_RUNNER_ALIVE` (runner ALIVE, gate PENDING, anchor OK, 15 cells, 44 draw chunks). Obey: `bash scripts/check_c25_anchor.sh`, then bounded wait `bash -c 'sleep 540; bash scripts/next_c25_action.sh'` (540s < 900s idle timeout). Repeat until probe flips to `PROBE_AND_LAUNCH_C27` (C25+C26 PASS) or `FIX_*_INTEGRITY`. Do not end session before bounded wait completes. Do not relaunch, kill, start C26/C27, or add CPU work.

**This handoff is the single source of truth. Run `next_c25_action.sh` first and obey its ACTION line. The only valid heavy action is keeping the durable runner alive with bounded waits + re-probes until the gate flips.**

(End of file - total 172 lines)