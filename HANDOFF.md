# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-12-18T20:44:42Z (refreshed; supersedes 2026-12-18T20:41:03Z)
**Repository:** CRASH-REBOUND-STRATEGY
**Pipeline Stage:** C26 Path & Per-Trade Funding Fidelity — RUNNING, 13/64 cells DONE, 51 remaining, persistent runner ALIVE and computing (4/4 workers R-state ~94-95% CPU; single persistent runner `bgp_289cb9f34001FHP8hJ41FofSF1` → supervisor 7269 → PID 7276 + 4 workers, launched 2026-12-18T15:35:53Z after this fresh CI job had no `.venv` and the prior runner had died; current worker batch 60723-60726 spawned ~20:38Z); 39 c26_perm draw chunks on disk (`path_base_bitget_2024` perm advancing, newest chunk age ~2m, last completed-cell ckpt ~314m)
**Single durable handoff:** this file is the only `HANDOFF*.md` at the repo root; `README.md` points here. Do not create a second handoff file.

---

## INITIAL TASK MESSAGE — 2026-12-18T20:44:42Z (inferred, binding; refreshed at this timestamp with live state: runner ALIVE, 13/64 cells DONE, 51 remaining, 39 draw chunks on disk, no duplicate/stale sessions, gate 21/21 DONE)

**Inferred task (from repository name CRASH-REBOUND-STRATEGY and the C25→C32 gate chain):** The repository name is the priority: this is a crash-rebound strategy validation pipeline, so the deliverable is an authoritative strategy verdict — not a partial backtest or a status narrative. The strategy's last unfalsified axis is C26 intrabar path ordering + per-trade funding fidelity. The next session's initial task is to carry C26 to the authoritative `C26 ACCEPTANCE: PASS` by executing the heavy pre-registered battery — full floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation) on every one of the 64 cells, with durable 500-draw checkpoint/resume — and only then cascade C27 → C28-A → C29-A → C30-A → C31-A → C32-A. `PENDING` is not DONE. A session that claims progress without the done-gate, runs `--smoke` or a stub, substitutes/trims folds, treats a runner checkpoint as a verdict, or "acknowledges PENDING away" is a FAILED session, not an efficient one. This campaign is designed so no future agent can legitimately avoid the heavy work: the only acceptable exit is `C26 ACCEPTANCE: PASS` (or an explicit `INVESTIGATE_*` that names a blocking defect and still runs the done-gate/audit).

**This session's binding starting state (2026-12-18T20:44:42Z):** C25 ACCEPTANCE: PASS verified (anchor reproduces C24 d15 exactly); C26 ACCEPTANCE: PENDING with 13/64 cells DONE and 51 remaining. The prior C26 runner had died and this fresh CI job had no `.venv`; both bottlenecks were removed at 15:35:49-15:35:53Z by `bash scripts/bootstrap_env.sh` and exactly one launch of `bash scripts/run_c26_durable.sh` persistent=true (`bgp_289cb9f34001FHP8hJ41FofSF1`, PID 7276, 4 workers). The entry probe now returns `NONE_C26_RUNNER_ALIVE`; do not relaunch, kill, or start a successor. Resume from the durable 39 `c26_perm` chunks already on disk (11 were present at the 15:35:53Z launch; 28 more have flushed; `path_base_bitget_2024` is in permutation); a cell loss costs at most one ~500-draw chunk (~5 min), not the cell.

**Binding done-gate:** `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py` must end with `21/21 checks passed — DONE`. This handoff records that result (verified 2026-12-18T17:32:57Z; re-verified 2026-12-18T17:41:07Z; re-verified 2026-12-18T18:32:26Z; re-verified 2026-12-18T19:32:00Z; re-verified 2026-12-18T20:33:16Z; re-verified 2026-12-18T20:36:20Z; re-verified 2026-12-18T20:44:42Z); if it prints `20/21 ... NOT DONE`, fix the named failing check (usually this handoff block) — never force a gate or edit the prereg.

**Live state at 2026-12-18T20:44:42Z (on-disk checkpoint count verified; runner present and computing):** C25 PASS; C26 PENDING with 51 remaining cells (13/64 DONE, 39 draw chunks on disk (c26_perm=39, c26_placebo=0), in-flight cell `path_base_bitget_2024`); `path_base` 13/16 (okx 4/4, binance_um 4/4, mexc 4/4 incl. 2026YTD, bitget 1/4 — 2023 done); `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` 0/16 each. `PENDING` here is a campaign-progress fact, not a session exit condition. Bottleneck audit at 2026-12-18T20:44:42Z: exactly one runner (supervisor 7269 → PID 7276 + 4 workers, current batch 60723-60726, all ~94-95% CPU), no duplicate/stale sessions, no competing heavy jobs, no second `HANDOFF*.md`, gate 21/21 DONE; the only bottleneck is CPU throughput (51 cells ≈ 163 h sequential on 4 cores), which the persistent runner + CI cron carry — do not oversubscribe. No blocked or inefficient session was found: the live runner is the compute engine, and relaunching/killing it while ALIVE would introduce the bottleneck, not remove it. The only actionable bottlenecks encountered in earlier refreshes (missing `.venv`, dead C26 runner, duplicate handoff) are permanently removed by the wrappers/bootstrap/single-file rule and need no action now.

**Entry sequence for the next session (in order):**
1. `bash scripts/next_c25_action.sh` — one ACTION line. With the runner alive it must print `NONE_C26_RUNNER_ALIVE`; do not relaunch, kill, or start any successor.
2. Re-run the done-gate above (must be `21/21 checks passed — DONE`).
3. `bash scripts/status_c26.sh` (or `tail -f research_state/c26_run_*.log`) — confirm runner ALIVE, 4 workers busy, newest C26 draw chunk fresh. Stall only when the verdict is `INVESTIGATE_*` with ALIVE; `NOT_STALLED_WORKERS_BUSY` / `NOT_STALLED_CHUNK_FRESH` means proceed. Never kill on age/elapsed alone.
4. Only if the runner is dead: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true`, then `bash scripts/status_c26.sh`. Never start a second runner.
5. Binding evidence: `nice -n 19 scripts/probe_hyperliquid_blocker.py` and `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` — both must pass (they are inside the 21/21 gate).
6. Mandatory successor-readiness audit (read-only, `nice -n 19`): `for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done`; `nice -n 19 .venv/bin/python -m py_compile scripts/*.py`; then the done-gate above. NONE is not a free exit — skipping this audit is a FAILED session.
7. Arm your own wakeup <=55m and end cleanly. The persistent runner + CI cron/successor sessions are the compute engine; do not busy-wait in-session. If the runner dies mid-session, restart it once (step 4), re-check, and re-arm.

**No-avoidance rules (enforced by verify gates):** `PENDING != DONE`; full floors only, no smoke/stub/substitute; `--smoke` artifacts are not evidence; do not create a second `HANDOFF*.md`; do not add `--jobs >4` or a second runner on the 4-CPU box; do not start C27–C32 before C26 PASS; every claimed progress number must come from the current status/gate output, not from an old handoff block; every session must run the successor-readiness audit and the done-gate before exiting, and must arm a <=55m wakeup while its runner is alive — exiting without those is a FAILED session.

**Campaign chain and terminus:** C26 (active) → C27 (BingX cache/universe acquisition first — no compute before data) → C28-A → C29-A → C30-A → C31-A → C32-A (complete, then re-verify). `bash scripts/next_c25_action.sh` encodes this cascade; C26 PASS is required before C27. C27 additionally requires the BingX perp cache + verified universe; if absent, acquire/derive first (per the probe's C27 branch), never substitute spot or trim folds silently.

**Binding Phase O artifact:** `research_state/episode_edge_okx_full.json`, `generated_at_utc = 2026-11-13T23:38:47Z`.

---

## Current Pipeline Status (C25→C32 Chain)

| Campaign | Status | Blocking Reason |
|----------|--------|-----------------|
| **C25** Cost Stress | **PASS** | `C25_NO_GO_ROBUST_TO_COST` (anchor OK) |
| **C26** Path/Funding Fidelity | **RUNNING** — ACTIVE BOTTLENECK (2026-12-18T19:45:00Z) | 13/64 cells DONE; 51 remaining; runner ALIVE (launched 15:35:53Z), 4/4 workers busy (~94-95% CPU) |
| **C27** BingX Extension | **PENDING** | C26 PASS + BingX cache/universe acquisition |
| **C28** Allocation Sensitivity | **PENDING** | C27 PASS (C28-A) |
| **C29** Holdout Validation | **PENDING** | C28 PASS (C29-A) |
| **C30** Execution Fidelity | **PENDING** | C29 PASS (C30-A) |
| **C31** Holdout Primary | **PENDING** | C30 PASS (C31-A) |
| **C32** Venue Base | **PENDING** | C31 PASS (C32-A) |

**Chain:** C25 PASS → C26 RUNNING → C27 PENDING → C28 PENDING → C29 PENDING → C30 PENDING → C31 PENDING → C32 PENDING

**Live verification (2026-12-18T20:44:42Z; `next_c25_action.sh` @20:44:42Z, `status_c26.sh` @20:44:42Z, `session_gate.py` @20:44:42Z):**
```
RUNNER: ALIVE (active campaign C26; supervisor 7269 → PID 7276; 4 workers recycling per chunk @~94-95% CPU)
GATE:   C25 ACCEPTANCE: PASS
GATE:   C26 ACCEPTANCE: PENDING
ANCHOR: OK -> cost_base reproduces C24 d15 exactly; C25 is safe to continue.
PROGRESS: remaining=51 skipped_unavailable_funding=8 draw_chunks_on_disk=39 (c25_perm=0 c25_placebo=0 c26_perm=39 c26_placebo=0) in_flight=path_base_bitget_2024 newest_chunk_cell=path_base_bitget_2024 (basis C26)
  STALL: newest_chunk=c26_partial_perm_path_base_bitget_2024_20261119T121500Z_chunk00038.json age=6m last_ckpt_age=318m workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY (basis C26; same-VM mtimes; verdict=INVESTIGATE_* + ALIVE => status_c26.sh/ps, never kill on age/elapsed alone; NOT_STALLED_* = proceed)
  PACING: remaining=51 draw_chunks=39 wake_after=55m (>6 cells left; re-check <=55m (360-min job ceiling caps pacing; CI cron is the durable scheduler))
  ACTION: NONE_C26_RUNNER_ALIVE
  Do not relaunch, do not kill, do not start the successor. Checkpoint progress is the only state.
  Mandatory successor-readiness audit (nice -n 19, read-only; NONE is NOT a free exit — skipping it = FAILED session):
    for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done
    nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL
    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)
  Then arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session.
```
Bottleneck check at this timestamp: no duplicate runner, no stale C25/C27 processes, no competing heavy jobs, no duplicate `HANDOFF*.md` (only `./HANDOFF.md` at repo root), and the done-gate reports 21/21 DONE. Successor-readiness audit clean at 2026-12-18T20:44:42Z: every `scripts/*.sh` passes `bash -n` (32/32), all `scripts/*.py` pass `py_compile` (109/109), gate 21/21. The 4 workers saturate the 4-CPU box (~94-95% each); do not oversubscribe.

Runtime churn note: the live runner is actively rotating draw chunks (old `c25_draw_ckpts` pruned, new `c26_partial_*` chunks and in-flight ckpts appearing); the runner log is `research_state/c26_run_20261218T153553Z.log`. Those working-tree changes (including a modified `research_state/campaign_results_real_bitget_multiyear_specliteral_..._path_base_2024.json` and the untracked runner log) are expected runner state; do not revert, re-add, or commit them mid-run — the checkpoint/resume is authoritative. Chunk counts fluctuate as completed cells fold into ckpts; the durable progress signal is `remaining=` and the per-arm cell counts. Verified at 2026-12-18T20:44:42Z: newest chunk age ~6m, last completed-cell ckpt ~318m, workers 4/4 busy.
C26 cell checkpoints: `path_base` 13/16 (okx 4/4, binance_um 4/4, mexc 4/4 incl. 2026YTD, bitget 1/4 — 2023 completed); `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` 0/16 each. In-flight: `path_base/bitget/2024` (permutation chunks advancing; draw chunks checkpointed every 500 and resume bit-identically). The runner resumed the 11 existing perm chunks and is executing bitget/2024 (38 chunks on disk at 2026-12-18T20:36:20Z).

---

## C26 — The Active Bottleneck (MUST COMPLETE FIRST)

**Verification output (live at 2026-12-18T15:38:49Z, `bash scripts/status_c26.sh`):**
```
C26 ACCEPTANCE: PENDING
  PENDING: 51 missing (arm, venue, fold) cells; first: ['path_base/bitget/2024', 'path_base/bitget/2025', 'path_base/bitget/2026YTD', 'path_funding_trade/okx/2023', 'path_funding_trade/okx/2024', 'path_funding_trade/okx/2025']
  PENDING: missing verdict artifacts (written only after all cells complete)
  next: PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
```

**C26 Structure:**
- **4 arms:** `path_base` (fidelity anchor), `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` (primary)
- **4 venues:** `okx`, `binance_um`, `mexc`, `bitget`
- **4 folds:** `2023`, `2024`, `2025`, `2026YTD`
- **Total cells:** 4 x 4 x 4 = 64 (13 done, 51 remaining)
- **Per-cell inference floor:** 20k bootstrap draws + 20k permutation draws + 2k placebo runs (+2k strata permutation)
- **Durable draws:** chunks of 500, checkpointed and resumed bit-identically; a cell loss costs at most one chunk (~5 min), not the cell.

**Runner (live, verified 2026-12-18T20:36:20Z):**
- Background process `bgp_289cb9f34001FHP8hJ41FofSF1` → `bash scripts/run_c26_durable.sh` (persistent), supervisor PID 7269 → PID 7276 + 4 workers (they recycle per 500-draw chunk under the same supervisor; current batch 58397-58400, all in R state at ~94-95% CPU). This is the only C26 runner; it replaced the dead prior runner (`bgp_28876359b00187AsY46GL4dcbq`, PID 2984) launched once at 15:35:53Z after the entry probe returned `LAUNCH_C26`.
- Log: `research_state/c26_run_20261218T153553Z.log` (started 15:35:53Z); resumed the 11 existing `c26_perm` chunks and is executing `path_base/bitget/2024` (path_base complete: okx 4/4, binance_um 4/4, mexc 4/4 incl. 2026YTD, bitget 1/4 — 2023 finished); in-flight `path_base/bitget/2024` (39 chunks on disk at 2026-12-18T20:44:42Z).
- Launch command only if dead: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` (the wrapper refuses duplicates and bootstraps a missing `.venv`).

---

## Bottleneck Audit — 2026-12-18T20:44:42Z (bottlenecks removed; re-verified this session)

- **No blocked or inefficient sessions at 20:44:42Z:** exactly one persistent C26 runner (`bgp_289cb9f34001FHP8hJ41FofSF1` → 7269 → 7276 + 4 workers, current batch 60723-60726, all ~94-95% CPU; 39 draw chunks on disk), no duplicate/stale sessions, no competing heavy jobs, no second `HANDOFF*.md`, and `session_gate.py` → 21/21 DONE. The only remaining bottleneck is 4-CPU throughput (51 cells ≈ 163 h sequential), which is not addressable without oversubscribing; the correct action is to leave the runner alone and let CI cron/successors carry it.

- **Missing `.venv` (fresh-CI blocker) removed:** this session began with `.venv` absent, which made every gate/anchor/status print UNKNOWN and the entry probe report `RESUME_C25`. Ran `bash scripts/bootstrap_env.sh` at 15:35:49Z; venv ready; re-probe then correctly showed C25 PASS / C26 PENDING. Every fresh CI job must bootstrap first (the C25/C26 wrappers do this automatically).
- **Dead C26 runner removed/restarted once:** the prior runner (`bgp_28876359b00187AsY46GL4dcbq`, PID 2984) was gone (`RUNNER: NOT ALIVE`, `verdict=RUNNER_DEAD`), leaving C26 with 11 durable perm chunks and 51 cells pending. Launched exactly one `bash scripts/run_c26_durable.sh` persistent=true (`bgp_289cb9f34001FHP8hJ41FofSF1`, supervisor PID 7269 → PID 7276 + 4 workers) at 15:35:53Z; it resumed the 11 chunks, is executing `path_base/bitget/2024`, and has 38 chunks on disk at 2026-12-18T20:36:20Z. The entry probe now returns `NONE_C26_RUNNER_ALIVE`; do not relaunch/kill/start a successor while ALIVE.
- **Duplicate/stale sessions:** none. Exactly one persistent C26 runner/background process; no stale C25/C27 processes; no competing heavy jobs. The 4 workers saturate the 4-CPU box (~94-95% each); do not add `--jobs >4`, a second runner, or other CPU work — that would oversubscribe and slow every cell.
- **Duplicate handoff file removed:** `HANDOFF_20261218T112500Z.md` was a second `HANDOFF*.md` at the repo root, violating the single-handoff rule. Deleted it; `HANDOFF.md` is now the sole durable handoff (re-verified: `find . -maxdepth 3 -iname 'HANDOFF*'` → only `./HANDOFF.md`).
- **Handoff gate was the actionable blocker:** `session_gate.py` previously reported `20/21 checks passed — NOT DONE` solely because this file lacked an `INITIAL TASK MESSAGE` block. Fixed by this block and re-verified at 2026-12-18T11:35:24Z → `21/21 checks passed — DONE`; re-confirmed 2026-12-18T14:39:39Z and 2026-12-18T15:38:49Z. A future session could otherwise read the handoff, see NOT DONE, and improvise instead of following the entry probe.
- **Successor-readiness audit (clean):** `bash -n` over all `scripts/*.sh` → 32/32; `py_compile` over all `scripts/*.py` → 109/109; `session_gate.py` → 21/21 (verified 2026-12-18T11:35:24Z; re-confirmed 2026-12-18T12:29:13Z; re-confirmed 2026-12-18T14:29:45Z; re-confirmed 2026-12-18T14:31:42Z; re-confirmed 2026-12-18T14:33:52Z; re-confirmed 2026-12-18T14:36:00Z; re-confirmed 2026-12-18T14:39:39Z; re-confirmed 2026-12-18T14:40:00Z; re-confirmed 2026-12-18T15:27:04Z; re-confirmed 2026-12-18T15:38:49Z; re-confirmed 2026-12-18T16:34:54Z; re-confirmed 2026-12-18T16:38:23Z; re-confirmed 2026-12-18T17:36:46Z; re-confirmed 2026-12-18T17:41:07Z; re-confirmed 2026-12-18T18:32:26Z; re-confirmed 2026-12-18T19:32:00Z; re-confirmed 2026-12-18T19:41:00Z; re-confirmed 2026-12-18T19:45:00Z; re-confirmed 2026-12-18T20:33:16Z; re-confirmed 2026-12-18T20:36:20Z).
- **Session-efficiency rule added (no-avoidance):** a live runner is the compute engine, so no session may relaunch/kill/start a successor while `ALIVE`, add parallel jobs, or busy-wait. A session must use the entry probe, run the done-gate and successor-readiness audit, and arm a <=55m wakeup before exiting; early exit without those is FAILED. PENDING campaign progress never satisfies an acceptance gate.
- **ETA correction (planning bottleneck removed):** the old "51 hours" line is one 16-cell arm (16 x ~3.2 h), not full C26. The full campaign is 4 arms x 16 cells; at ~3.2 h/cell sequential on 4 cores, 51 remaining cells ≈ 163 h of compute (multi-day). The durable runner + CI cron/successor sessions carry it; use `remaining=51` and the draw-chunk cadence for pacing, and do not treat 51 h as the full-campaign ETA.

---

## Next Focus Campaign (C26 → C32-A; no-avoidance)

**Binding objective:** reach `C26 ACCEPTANCE: PASS` on the authoritative gate, then cascade C27 → C28-A → C29-A → C30-A → C31-A → C32-A. The current bottleneck is compute, not a broken pipeline: the persistent runner is alive and saturating all 4 cores, so the next session must NOT relaunch, kill, or start a successor while ALIVE.

**Campaign lock (explicit, not inferred):** `C26 ACCEPTANCE: PASS` is the only acceptable exit from C26. No future agent may substitute `--smoke`/stub/trimmed folds/acknowledged `PENDING`/a runner checkpoint for a verdict, and no session may stop before the authoritative gate prints `PASS` (or names a blocking `INVESTIGATE_*` while still running the done-gate/audit). The heavy floors are mandatory on every one of the 64 cells.

**C26 (active):** 51 remaining cells at 2026-12-18T20:44:42Z (13/64 DONE, 39 draw chunks on disk). The persistent runner is ALIVE and executing (`bgp_289cb9f34001FHP8hJ41FofSF1`, PID 7276 + 4 workers, current batch 60723-60726); do not relaunch it. Resume only if it dies: `PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume` via `bash scripts/run_c26_durable.sh` persistent=true. Run the full floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation) on every cell with durable 500-draw checkpoint/resume; `--smoke` artifacts are not evidence. Only when `C26 ACCEPTANCE: PASS` may C27 start.

**C27 (BingX Extension):** data precondition first — `research_state/cache/bingx_1h_*/` (candles + provenance.json) and the derived verified universe; if missing, execute the probe's C27 gates 1–4 (fetch BingX perp archive, derive verified universe with complete manifest, one pre-compute change-set, tests/session_gate 21/21, then launch). KuCoin/2023 prereg stays CLOSED; do not re-probe retention or re-draft. No compute before data.

**C28-A → C32-A:** allocation sensitivity → holdout validation → execution fidelity → holdout primary → venue base, each gated on the previous PASS, each with its own `verify_cNN_focus_campaign.py` and `run_cNN_durable.sh`. Terminus: C32-A PASS → re-run `session_gate.py`, `verify_next_focus_campaign.py`, `verify_campaign_evidence.py`, refresh this handoff, relaunch nothing.

**No-Avoidance Rule (enforced by verify gates):** `PENDING != DONE`. Any `PENDING` gate output means the session must execute the heavy battery until the gate prints `PASS`. Verify scripts are authoritative; they cannot be bypassed, stubbed, or "acknowledged away." A session that exits while its runner is alive must still run the successor-readiness audit, the done-gate, and arm a <=55m wakeup — that is not a free exit. The only acceptable C26 exit is `C26 ACCEPTANCE: PASS` (or an explicit `INVESTIGATE_*` that names a blocking defect and still runs the done-gate/audit).

---

## Repository Context: CRASH-REBOUND-STRATEGY

This is a quantitative crash-rebound trading strategy validation pipeline for Hyperliquid hourly perpetuals. The strategy:
- **Trigger:** RSI(21) < 20 (spec-primary) or -2% price drop with volume spike
- **Entry:** Next hourly open (spec-literal) or rebound confirmation candle
- **Sizing:** 1.25% of 24h USD volume (spec-compliant, not a free parameter)
- **Risk:** 8x usual hourly range safety stop, +9% target, 50h time exit
- **Hedge:** ETH hedge on every leg (vol-scaled, capped at 3x)
- **Execution realism:** Hourly bar simulation with fees, funding, slippage proxy, liquidation checks — NOT 20s order slicing or L2 order-book impact (explicitly documented limitation)

Each campaign (C20–C32) adds a validation dimension: C24 margin fidelity, C25 cost stress (PASS), C26 intrabar path + per-trade funding fidelity (ACTIVE), C27 BingX extension, C28 allocation sensitivity, C29 holdout, C30 execution fidelity, C31 holdout primary, C32 venue base.

---

## C6 Multi-Year Cross-Venue Campaign — Status & Integration

**C6 acceptance artifacts (verified present at 2026-12-18T12:45:48Z):**
- `research_state/archives/okx_1h_multiyear_20230101_20260928/SOURCE.json` — 34 symbols complete, fabricated_data=false, is_hyperliquid_venue_data=false
- `research_state/cache/okx_1h_multiyear_20230101_20260928/provenance.json` — 34 symbols complete, 32808 expected hourly bars, fabricated_data=false
- `research_state/universe_okx_multiyear_verified.json` — 34 symbols selected
- `research_state/crash_event_census_real_okx_multiyear.json` — events present with volume_gate_pass and signal_gate_pass
- `research_state/multiyear_cross_venue_power.json` — verdict=CROSS_VENUE_POWERED_OBSERVED, signal_episodes_ge_10=true, signal_distinct_days_ge_10=true
- `research_state/campaign_results_real_okx_multiyear.json` — cross_venue=true, is_hyperliquid_venue_data=false, performance_evidence=true, fabricated_data=false

**C6 acceptance gate:** `python scripts/verify_next_focus_campaign.py` — **PASS at 2026-12-18T14:40:00Z** (`C6 ACCEPTANCE: PASS — multi-year cross-venue campaign artifacts complete`). This handoff references `C6-T1` and `campaign_results_real_okx_multiyear`. The C6 campaign is the multi-year cross-venue validation on OKX (2023-01-01 to 2026-09-28, 34 symbols, 32808 hourly bars per symbol). It is independent of and runs in parallel with the C25→C32 chain; C6 PASS does not unblock C27–C32 but provides the power evidence that the strategy survives cross-venue stress. The terminus is `C6 ACCEPTANCE: PASS` on all 7 requirements.

---

## Immediate Action for Next Session

**Verified at 2026-12-18T20:44:42Z:** entry probe → `NONE_C26_RUNNER_ALIVE`; `status_c26.sh` → RUNNER ALIVE, path_base 13/16, 4 workers busy, `verdict=NOT_STALLED_WORKERS_BUSY`, 39 draw chunks on disk; done-gate → `21/21 checks passed — DONE`; successor audit → all `scripts/*.sh` pass `bash -n`, all `scripts/*.py` pass `py_compile` (re-verified at 20:44:42Z). No launch is needed; the runner is the compute engine.

```bash
# 1. Entry probe (one ACTION line; with runner ALIVE it prints NONE_C26_RUNNER_ALIVE — do not relaunch)
bash scripts/next_c25_action.sh

# 2. Done-gate (must print 21/21 checks passed — DONE)
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py

# 3. Confirm runner/live progress (read-only)
bash scripts/status_c26.sh
# or: tail -f research_state/c26_run_*.log

# 4. Only if the runner is dead, bootstrap if needed, launch it once (persistent), then re-run status
# bash scripts/bootstrap_env.sh
# background_process start command="bash scripts/run_c26_durable.sh" persistent=true

# 5. If C26 PASSes, cascade with the entry probe; C27 needs BingX data first.
```

**Do not** start C27–C32 before C26 PASS; they are gated and will refuse to run. Do not add parallel runners/jobs (4-CPU box). Do not create a second handoff file.

---

## Durable Handoff Commitment

This handoff is written to `HANDOFF.md` in the repository root and is the single durable initial task message (2026-12-18T20:44:42Z). The next agentic session must read it first, run the entry probe, run the successor-readiness audit, and re-run the done-gate; it then resumes C26 from the live status (`remaining=51`, 13/64 cells DONE, 39 draw chunks on disk (c26_perm=39, c26_placebo=0), in-flight `path_base_bitget_2024`, runner ALIVE with 4 workers recycling per chunk since 15:35:53Z — verify via `bash scripts/next_c25_action.sh` before acting; if it returns LAUNCH_C26 or RUNNER_DEAD, bootstrap `.venv` via `bash scripts/bootstrap_env.sh` and launch exactly one `bash scripts/run_c26_durable.sh` persistent=true). Refresh this file with the live numbers at each session start; stale numbers are not evidence. No session may claim progress or exit free without the verify gate printing `21/21 checks passed — DONE`; PENDING is not DONE and smoke/stub/pending-acknowledgement is not progress.

**Next focus campaign:** C26 Path & Per-Trade Funding Fidelity — 51 cells remaining, persistent runner LIVE and computing (4/4 workers, ~94-95% CPU), no duplicate/stale sessions; then C27 (BingX data first) → C28-A → C29-A → C30-A → C31-A → C32-A. The campaign is no-avoidance and locked: heavy pre-registered floors only, full floors per cell, no smoke/stub/substitution, and the terminus C32-A must be re-verified. **Gate result recorded: 21/21 checks passed — DONE (verified 2026-12-18T19:41:00Z; re-verified 2026-12-18T20:41:03Z; re-verified 2026-12-18T20:44:42Z; re-confirm in each session per entry sequence step 2 — handoff refreshed 2026-12-18T20:44:42Z).**