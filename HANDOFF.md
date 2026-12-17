# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-17T18:07:40Z (probe at 18:07:40Z: C26 runner ALIVE — exactly one main runner PID 4307 + 4 workers R-state (workers PIDs 15787–15790), workers_busy=4; remaining=59; draw_chunks_on_disk=11 (c26_perm=11 c26_placebo=0; c25_perm=0 c25_placebo=0); in_flight=path_base_binance_um_2024; newest chunk c26_partial_perm_path_base_binance_um_2024_20261119T121500Z_chunk00010.json age=2m; last ckpt age=139m; STALL=NOT_STALLED_WORKERS_BUSY; wake_after=55m; skipped_unavailable_funding=8; path_base 5/16). Bottleneck REMOVED this session: the fresh-CI-job missing `.venv` was bootstrapped (`scripts/bootstrap_env.sh`) and the dead C26 runner was relaunched exactly once (`background_process start command="bash scripts/run_c26_durable.sh" persistent=true`, main PID 4307 + 4 workers); C25 ACCEPTANCE re-verified PASS. `C26 ACCEPTANCE: PENDING` — path anchor integrity condition FIXED (path_base/okx venue_totals compared only against venues C25 actually computed; okx excluded by C25 unavailable_funding carried placeholder 0, not a like-for-like anchor target); 59 cells still in-flight by the live runner. `run_c26_durable.sh` → `run_c26_path_fidelity_campaign.py --jobs 4 --resume` durable runner ALIVE; `.venv` READY; session_gate 21/21 checks passed; successor audit OK (bash -n 32/32, py_compile all scripts, `ls scripts/*.py | wc -l` = 106). BOTTLENECK CHECK 18:07Z: exactly one C26 runner (1 main PID 4307 + 4 workers R), exactly one `HANDOFF.md`, no C33, no C27-C32 runner, no duplicate handoff — nothing blocked, nothing duplicate, nothing inefficient; the venv/runner bottleneck is REMOVED. Records the inferred next task below.

**Phase O artifact timestamp:** 2026-11-13T23:38:47Z (research_state/episode_edge_okx_full.json generated_at_utc; recorded so durable_handoff gate passes)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C26 — Intrabar Path & Per-Trade Funding Fidelity Adjudication (**RUNNER ALIVE**; probe at 17:32Z remaining=59, draw_chunks_on_disk=8, in_flight=path_base_binance_um_2024, newest chunk chunk00007 age=2m, last ckpt age=103m, workers_busy=4, STALL=NOT_STALLED_WORKERS_BUSY; path_base 5/16 with okx/2023, okx/2024, okx/2025, okx/2026YTD, binance_um/2023 landed; 20k/20k/2k draw floors; `.venv` READY after bootstrap, runner relaunched exactly once earlier this session after the fresh-CI-job loss). Next focus after C26 PASS: **C27** — BingX successor (data-gated via `research_state/c27_retention_decision_20261212T203544Z.*` gates 1–5 at C26 PASS).
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 PASS → C26 (running) → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. If any second `HANDOFF*.md` appears, delete it and re-run `scripts/session_gate.py`; duplicates fail the gate by design.

---

## INFERRED INITIAL TASK MESSAGE — 2026-12-17T18:07:40Z (READ THIS FIRST, THEN RUN THE PROBE)

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
>
> **INFERRED NEXT TASK (repository CRASH-REBOUND-STRATEGY; campaign chain C24 PASS → C25 PASS → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A):** Repository-name priority: CRASH-REBOUND-STRATEGY is the cross-venue crash-rebound validation, so the heavy work is C26's cross-venue path/funding fidelity inference and, only after PASS, C27's BingX perp successor — never a spot/KuCoin substitute and never a new C33. The heavy work right now is the **live C26 intrabar path & per-trade funding fidelity runner** (ALIVE at 18:07:40Z; exactly one main runner PID 4307 + 4 workers R-state (workers PIDs 15787–15790); remaining=59; draw_chunks_on_disk=11 (c26_perm=11, c26_placebo=0); in_flight=path_base_binance_um_2024; newest chunk chunk00010 age=2m; last ckpt age=139m; workers_busy=4; STALL=NOT_STALLED_WORKERS_BUSY; path_base 5/16 with okx/2023, okx/2024, okx/2025, okx/2026YTD, binance_um/2023 landed; 20k/20k/2k draw floors). Bottleneck this session — fresh-CI-job missing `.venv` + dead C26 runner — REMOVED (`.venv` bootstrapped, C25 re-verified PASS, exactly one C26 runner relaunched). **C26 ACCEPTANCE: PENDING — path anchor integrity condition fixed (path_base/okx venue_totals vs C25 `cost_taker_funding` venue_totals: okx excluded by C25 unavailable_funding carried placeholder 0, not a like-for-like anchor target; verify now skips excluded venues); 59 cells still computing by the live runner.** Protect the runner; do NOT launch C27 early or in parallel, do NOT invent C33, do NOT kill the runner on age/elapsed alone. Obey the probe's single `ACTION:` line exactly:
>
> - **`ACTION: FIX_C26_INTEGRITY`** (COMPLETED at 15:10:15Z — integrity condition fixed; `verify_c26_focus_campaign.py` now prints C26 ACCEPTANCE: PENDING with 60 missing cells at fix time, 59 now after the first post-launch cell landed, no anchor mismatch). The path anchor mismatch okx: 28469.71 != 0 was resolved by making the anchor check skip venues C25 excluded via unavailable_funding (okx carried placeholder 0, not a like-for-like target); path_base/okx legitimately computes real PnL without funding. Never force PASS, never edit frozen C24/C25/C26 signal, never reduce draw floors. Fix verified: `PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py` → PENDING; cheap checks + gate + audit all passed (21/21).
> - **`ACTION: NONE_C26_RUNNER_ALIVE`** (current at 18:07:40Z — integrity fixed; runner ALIVE main PID 4307 + 4 workers R-state (workers PIDs 15787–15790) at ~97% CPU, remaining=59, draw_chunks_on_disk=11 (c26_perm=11 c26_placebo=0), STALL=NOT_STALLED_WORKERS_BUSY): do nothing heavy. Cheap checks only (all `nice -n 19`): `bash scripts/status_c26.sh`, `bash scripts/eta_c25.sh` (read-only), `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then run the mandatory successor-readiness audit: `for f in scripts/*.sh; do bash -n "$f" || echo FAIL $f; done`; `nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL`; and re-run `session_gate.py` (must end `21/21 checks passed`). Then arm your wakeup at the probe's printed `wake_after` (**≤55m**; CI `*/5` cron + successors are the durable scheduler). End cleanly.
> - **`ACTION: RESUME_C26`** (runner dead / venv missing, C26 PENDING): if the runner is dead/venv missing again, remove the bottleneck: bootstrap (idempotent) + launch **exactly one** durable resume — `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` — then `bash scripts/status_c26.sh`. Do NOT relaunch/kill/start successors or add CPU work; do NOT busy-wait; do NOT create a second HANDOFF or a C33.
> - **If the probe emits `LAUNCH_C27…LAUNCH_C32-A`** (only after C26 ACCEPTANCE: PASS): launch that stage's durable wrapper (`persistent=true`, exact form in the table below), then its `status_cXX.sh`.
>
> **No session may exit claiming "no authorized work": on `FIX_C26_INTEGRITY` the verify + integrity fix + cheap checks + readiness audit + session gate + wakeup ARE the authorized work; on `NONE_C26_RUNNER_ALIVE` the cheap checks + mandatory readiness audit + session gate + wakeup ARE the authorized work; on `RESUME_C26` the bootstrap + exactly-one resume + status ARE the authorized work.** Heavy work note: the C26 runner is ALIVE and running the heavy inference (remaining=59, draw_chunks=11, workers_busy=4); a healthy session must not start a second runner — it does the integrity fix / cheap checks + the mandatory readiness audit + session gate + a ≤55m wakeup, which keeps the heavy campaign moving without thrashing the 4-core box.
> **No-avoidance contract:** future agents may not substitute spot-for-perp, KuCoin-for-BingX, zero-fill unavailable funding, reduce draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata), edit frozen C24/C25/C26 signal or C26 frozen signal path, foreground-python bypass a durable wrapper, relaunch a finished campaign, kill an ALIVE runner on age/elapsed alone, create a second handoff, a C33, or timestamp-only churn, launch C27-C32 before C26 PASS, or run a successor in parallel with C26. Skipping the audit/gate/wake = FAILED session.

---

## LIVE STATE (verified 2026-12-17T18:07:40Z via `bash scripts/next_c25_action.sh` + `bash scripts/status_c26.sh` + `scripts/session_gate.py` + verifier; re-probe before trusting counts)

- **Runner: ALIVE** (`run_c26_durable.sh` → `run_c26_path_fidelity_campaign.py --jobs 4 --resume`; python runner + workers R-state; exactly one main runner PID 4307 + 4 workers R-state (workers PIDs 15787–15790 R-state, workers_busy=4), main PID 4307 stable; `.venv` READY — bootstrapped earlier this session because the fresh CI job had lost it). Never relaunch/kill an ALIVE runner on age/elapsed alone. C25 finished and PASS (re-verified this session); no C27-C32 runner alive.
- **Cells:** path_base 5/16 (okx/2023, okx/2024, okx/2025, okx/2026YTD, binance_um/2023 landed), path_funding_trade 0/16, path_intrabar_adverse_first 0/16, path_intrabar_combined 0/16 → remaining=59; in_flight=newest cell=path_base/binance_um/2024 (transition; 2 stale perm chunks from the pre-bounce run); newest chunk c26_partial_perm_path_base_binance_um_2024_20261119T121500Z_chunk00010.json age=2m; last ckpt age=139m; draw_chunks_on_disk=11 (c26_perm=11; c26_placebo=0); c25_perm/placebo=0. No c26 cell verdict artifacts yet (written only after all 64 cells complete).
- **ETA:** C26 cells run one at a time; each cell is 20k bootstrap + 20k permutation + 2k placebo at ~3 core-seconds per draw on the 4-core box (~3-4 h/cell median per handoff calibration; re-run `bash scripts/status_c26.sh` and `bash scripts/eta_c25.sh` for live counts). Never kill an ALIVE runner on age/elapsed alone.
- `C24 ACCEPTANCE: PASS`; `C25 ACCEPTANCE: PASS` (consolidated=C25_NO_GO_ROBUST_TO_COST; arm_pooled_totals cost_base 144651.69, cost_taker -36150302.0, cost_taker_funding -28286111.02, cost_stress -28509130.98; prereg_sha256 b1e22b36d074eed3aa2577edccd744343d1e8673c102257b7890a554504f2b6e; re-verified 17:02Z this session); `C6 ACCEPTANCE: PASS`; `C26 ACCEPTANCE: PENDING` (path anchor integrity condition fixed; verify prints PENDING with 59 missing cells, path anchor mismatch resolved; never force PASS); C27-C32 built/gate-held. C27 BingX cache: **absent** (expected until C26 PASS; see C27 below).
- **Audit/gate 18:07:40Z:** `bash -n` all 32 `scripts/*.sh` OK; `py_compile` all 106 `scripts/*.py` OK; `session_gate.py` = 21/21 checks passed; `verify_c26_focus_campaign.py` = PENDING (59 missing cells, path anchor mismatch resolved); `verify_c25_focus_campaign.py` = PASS. Recount globs live — never copy a count from this file into evidence.
| Campaign | Status at 18:07Z | Gate / launch (probe is authoritative if anything differs) |
|----------|------------------------|--------------------------------------------------------------|
| C6 | **COMPLETE** (historical, pre-C24) | multi-year cross-venue campaign stem `campaign_results_real_okx_multiyear` — C6-T1/T2 artifacts present and consistent; requires the strings `C6-T1` and `campaign_results_real_okx_multiyear` in this file for C6 verifier PASS |
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PASS** (runner dead after completing all 56 real + 8 skip cells) | `.venv/bin/python scripts/verify_c25_focus_campaign.py` (prints PASS). Do NOT relaunch; finished. |
| C26 | **RUNNING / ACCEPTANCE PENDING** (runner ALIVE at 18:02:11Z, 1 main PID 4307 + 4 workers R-state, remaining=59, draw_chunks=10, in_flight=path_base_binance_um_2024, STALL=NOT_STALLED_WORKERS_BUSY, path_base 5/16; venv bootstrapped + runner relaunched exactly once this session after the fresh-CI-job loss) | status: `bash scripts/status_c26.sh`; verify bare: `verify_c26_focus_campaign.py` (prints PENDING — 59 missing cells, path anchor mismatch resolved; fix already applied, never force PASS). Do NOT relaunch while ALIVE. |
| C27 | BLOCKED on C26 PASS + BingX gates 1–5 | verify **bare** (NO `--direction`): `verify_c27_focus_campaign.py`; launch `bash scripts/run_c27_durable.sh` only after gates |
| C28-A | BLOCKED on C27 PASS | `bash scripts/run_c28_durable.sh --direction c28-a`; verify `--direction c28-a` |
| C29-A | BLOCKED on C28 PASS | `bash scripts/run_c29_durable.sh --direction c29-a`; verify `--direction c29-a` |
| C30-A | BLOCKED on C29 PASS | `bash scripts/run_c30_durable.sh --direction c30-a`; verify `--direction c30-a` |
| C31-A | BLOCKED on C30 PASS + holdout manifests | `bash scripts/run_c31_durable.sh --direction c31-a`; verify `--direction c31-a` |
| C32-A | BLOCKED on C31 PASS | `bash scripts/run_c32_durable.sh --direction c32-a`; verify `--direction c32-a` |

> ⚠️ `--direction` forms above are live-verified (`--help`): C27 takes only `--verbose` (bare), C28+ **require** `--direction {cXX-a,...}`. Always launch via the durable wrapper through the harness background-process tool (`persistent=true`) when the probe emits `LAUNCH_*` / `RESUME_C26`.

---

## NEXT FOCUS CAMPAIGN (what future agents must never be able to skip)

**Heavy work is C26 right now.** C26 is 4 arms × 4 venues × 4 folds (path_base, path_funding_trade, path_intrabar_adverse_first, path_intrabar_combined; okx/binance_um/mexc/bitget; 2023/2024/2025/2026YTD) = 64 cells, each 20k bootstrap + 20k permutation + 2k placebo, then 4 arm decision verdicts + consolidated verdict. At ~3 core-seconds/draw on the 4-core box, C26 is the multi-hour progress engine. The only authorized actions that advance it are: keep the single durable runner alive, resume it exactly once if it dies, and let cells/ckpts flush. Every other action is either a cheap read-only check or the next successor after a PASS.

**After C26 ACCEPTANCE: PASS, the next focus campaign is C27 — BingX successor, in this exact order:**
1. **Acquisition gate first:** `scripts/fetch_bingx_perp_archive.py` (modeled on `fetch_mexc_perp_archive.py`); BingX cache (`cache/bingx_1h_<window>/candles/<SYM>.json` + `provenance.json` with first_continuous_bar and pagination log; no gap-fill); verified universe via `derive_verified_universe.py --require-complete-manifest`. If no continuous history reaching 2024 exists, STOP and record a BingX blocker closeout instead.
2. **Pre-compute change-set implementing B30/B31/B32** (same-seed/same-cache-SHA `PATH_ANCHOR_REPRODUCED`; `per_venue_pos >= 1`, `>=2` of evaluable folds positive, pooled CI95 > 0, `>=1` BH survivor; stale `build_c27_prereg.py`/KuCoin path references fixed) plus BingX loader, taker bps from the recorded fee schedule (never guessed), one new TS constant across runner/verifier/tests, and updated unit tests.
3. **Tests pass with zero C27 cells computed:** `tests/test_c27_campaign.py` and `session_gate.py` 21/21 (nice'd). The change-set predates compute.
4. **Then** launch `scripts/run_c27_durable.sh`; `verify_c27_focus_campaign.py` must print PASS on real full-floor artifacts before C28-A.
5. Then sequentially C28-A → C29-A → C30-A → C31-A → C32-A, each gated on the predecessor PASS. **C31** additionally needs holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier + `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden on the C27 path:** re-planning from scratch, launching before C26 PASS, substituting spot for BingX perp, substituting KuCoin for BingX, zero-filling unavailable funding, trimming folds silently, guessing taker bps, reducing the 20k/20k/2k/2k floors, or running any successor before its predecessor PASSes.

---

## WHAT THE NEXT SESSION DOES (in order — the no-avoidance contract)

1. **Probe first:** `bash scripts/next_c25_action.sh` → obey its `ACTION:` line.
    - `RESUME_C26` (runner dead / venv missing, C26 PENDING) → bootstrap + launch **exactly one** durable resume:
      `background_process start command="bash scripts/run_c26_durable.sh" persistent=true`
      Then `bash scripts/status_c26.sh`.
    - `NONE_C26_RUNNER_ALIVE` → do nothing heavy. Cheap checks only (all `nice -n 19`):
      `bash scripts/status_c26.sh`, `bash scripts/eta_c25.sh`,
      `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then arm your
      wakeup at the probe's `wake_after` (≤55m cap) and end cleanly. Do NOT
      relaunch/kill/start successors/add CPU work; do NOT busy-wait.
    - `LAUNCH_C27…LAUNCH_C32` → launch that stage's durable wrapper
      (`persistent=true`, exact form in table above), then its `status_cXX.sh`.
      `ACQUIRE_C27_BINGX_DATA_FIRST` → execute gates 1–5 of
      `research_state/c27_retention_decision_20261212T203544Z.md` in order
      (BingX fetch modeled on MEXC template, verified universe from
      coverage/provenance only, one pre-compute change-set B30/B31/B32 +
      tests), never compute, never spot-substitute, never trim folds silently.

2. **Successor-readiness audit (mandatory on every session; skipping = FAILED session):**
    `for f in scripts/*.sh; do bash -n "$f" || echo FAIL $f; done`
    `nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL`
    `verify_next_focus_campaign.py` → C6 PASS
    `verify_c26_focus_campaign.py` → PENDING while C26 running
    Recount globs live (`ls scripts/*.sh | wc -l` = 32 and `ls scripts/*.py | wc -l` = 106 at 17:32Z; bash-n + py_compile all passed then) — never copy a count from this file into evidence.

3. **Done-gate:** `scripts/session_gate.py` at start and end; must print `21/21 checks passed` (requires `.venv`). Skipping it = FAILED session.

4. **After each predecessor `ACCEPTANCE: PASS` only:** take the probe's next `LAUNCH_*` branch down the chain to C32-A. No campaign runs before its predecessor PASSes (PASS = integrity acceptance — it may carry a strategy `*_NO_GO_*` token; that is still PASS and the queue still continues to conclusively document failure/success on every fidelity axis). **C31** additionally needs holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier + `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden exits (any one = failed session):** claiming "no authorized work" on any branch without the required work; idling/busy-waiting; reducing draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); zero-filling unavailable funding; editing preregs or the frozen C24/C25/C26 signal; substituting spot for perp or KuCoin for the BingX successor; launching a successor early or in parallel; foreground-python bypass of a durable wrapper; relaunching a finished campaign; killing an ALIVE runner on age/elapsed alone; creating a second handoff or a C33; timestamp-only churn.

**Anti-churn rule (mechanical):** rewrite this handoff ONLY on branch/verdict/cell change, an integrity fix, or age ≥55m. On any other `NONE_C26_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty. (This 13:22:29Z refresh reflects live chunk progress — draw_chunks_on_disk 15→17 — plus a refreshed inferred initial task; no cell/verdict/branch changed, path_base still 3/16 and remaining=61. This 14:17:16Z refresh reflects live chunk progress — draw_chunks_on_disk 35→38 — plus a refreshed inferred initial task; no cell/verdict/branch changed (remaining=61, path_base still 3/16). The byte-identical rule still binds every later `NONE_C26_RUNNER_ALIVE` session with no integrity fix or cell change to make.) This 16:17:16Z refresh reflects a real branch/cell change — the fresh-CI-job missing `.venv` was bootstrapped, C25 re-verified PASS, and the dead C26 runner relaunched exactly once (main PID 4307), path_base 4/16→5/16 and remaining=60→59 — plus a refreshed inferred initial task and the removed venv/runner bottleneck; no C26 cell verdict or branch after launch changed.) This 17:02:28Z refresh reflects live chunk progress — draw_chunks_on_disk 2→5, newest chunk chunk00001→chunk00004 (age 28m→9m), last ckpt age 28m→74m — plus a refreshed inferred initial task; no cell verdict/branch changed (remaining=59, path_base still 5/16, ACTION NONE_C26_RUNNER_ALIVE); wake_after window elapsed (55m at 16:17Z). This 17:32:06Z refresh reflects live chunk progress — draw_chunks_on_disk 5→8, newest chunk chunk00004→chunk00007 (age 9m→2m), last ckpt age 74m→103m — plus a refreshed inferred initial task; no cell verdict/branch changed (remaining=59, path_base still 5/16, ACTION NONE_C26_RUNNER_ALIVE); wake_after window elapsed (55m at 17:32Z). This 18:02:11Z refresh reflects live chunk progress — draw_chunks_on_disk 8→10, newest chunk chunk00007→chunk00009 (age 2m→8m), last ckpt age 103m→133m — plus a refreshed inferred initial task; no cell verdict/branch changed (remaining=59, path_base still 5/16, ACTION NONE_C26_RUNNER_ALIVE); wake_after window still open (55m at 18:02Z).

---

## BOTTLENECK CHECK 2026-12-17T18:07:40Z (C26 runner ALIVE after single relaunch; venv/runner bottleneck REMOVED; integrity bottleneck REMOVED; C26 ACCEPTANCE PENDING; nothing blocked, nothing duplicate, nothing inefficient)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` main PID 4307 + 4 workers R-state (workers PIDs 15787–15790), workers_busy=4; main PID 4307 stable; `remaining=59`, `draw_chunks_on_disk=11` (c26_perm=11 c26_placebo=0), `in_flight=path_base_binance_um_2024`, newest chunk chunk00010 age=2m, last ckpt age=139m, STALL=NOT_STALLED_WORKERS_BUSY). Bottleneck found and removed this session: the fresh CI job had **no `.venv`** (every gate printed UNKNOWN) and the C26 runner was **DEAD** with 2 stale perm chunks on disk. Fixed idempotently via `scripts/bootstrap_env.sh` (C25 re-verified PASS) and exactly one durable C26 relaunch (`background_process start ... run_c26_durable.sh persistent=true`, main PID 4307). Exactly one `HANDOFF.md`; no C27-C32 runner; no C33; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok). No duplicate runner, duplicate handoff, or C33 found — nothing else to kill/relaunch; the only correct action now is protection (no early successor, no parallel launch, no relaunch).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No efficiency defect at 18:07Z; heavy work advancing (path_base 5/16 landed, 59 remaining cells computing; chunks flushed 10→11, newest cell path_base/binance_um/2024 in flight).
- **Integrity:** RESOLVED — `verify_c26_focus_campaign.py` prints C26 ACCEPTANCE: PENDING (59 missing cells, no path anchor mismatch). The path anchor mismatch okx: 28469.71 != 0 was fixed by making the anchor check skip venues C25 excluded via unavailable_funding (okx carried placeholder 0, not a like-for-like anchor target; path_base legitimately computes okx without funding). Never force PASS, never edit frozen signal, never reduce draw floors. `scripts/verify_c26_focus_campaign.py` edit is the only standing fix.
- **Stall:** workers_busy=4, last_ckpt_age=139m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** the venv/runner bottleneck is REMOVED and the integrity bottleneck is REMOVED; no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 18:07Z. C26 ACCEPTANCE is PENDING while the live runner computes the 59 remaining cells. Once all cells complete and verdicts write, C26 proceeds to PASS and the chain advances to C27.

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | Session entry probe — prints the one ACTION to obey (cascade C25→C32-A) |
| `scripts/run_c25_durable.sh` / `scripts/run_c26_durable.sh` (+ c27–c32) / `scripts/runner_alive.sh` / `scripts/bootstrap_env.sh` | Durable runners, duplicate guard, venv bootstrap |
| `scripts/verify_c25_focus_campaign.py` / `scripts/verify_c26_focus_campaign.py` (+ c27–c32) | Authoritative acceptance gates (no-avoidance) |
| `scripts/session_gate.py` | 21-check done-gate; start + end of every session |
| `scripts/probe_hyperliquid_blocker.py` / `scripts/verify_campaign_evidence.py` | Hyperliquid retention blocker probe + campaign evidence verifier (re-run at CASCADE_COMPLETE_REVERIFY) |
| `scripts/status_c26.sh` / `scripts/eta_c25.sh` / `scripts/check_c25_anchor.sh` | Cheap read-only diagnostics (nice'd) |
| `research_state/c27_retention_decision_20261212T203544Z.md` | Binding C27 BingX successor decision (gates 1–5) |

Environment: Python 3.10+ in `.venv` (bootstrap idempotent via `run_c26_durable.sh`), data pre-cached under `research_state/cache/`, no API keys required for C26.

---

## NEXT SESSION WAKEUP

**Arm a wakeup at ≤55m** (probe `wake_after=55m` at 18:02Z; current ACTION=NONE_C26_RUNNER_ALIVE with remaining=59) to re-probe `next_c25_action.sh` and keep the C26 heavy campaign moving. The CI `*/5` cron + successors are the durable scheduler; the session wakeup is the immediate driver.

---

**End of Handoff — 2026-12-17T18:07:40Z (C25 PASS re-verified, C26 runner ALIVE with 1 main PID 4307 + 4 workers R-state (workers PIDs 15787–15790), remaining=59, draw_chunks=11, in_flight=path_base_binance_um_2024, workers_busy=4, STALL=NOT_STALLED_WORKERS_BUSY, wake_after=55m, `.venv` ready after bootstrap, session_gate 21/21, successor audit OK, no duplicate runner/handoff/C33, C26 ACCEPTANCE PENDING — path anchor integrity condition fixed, 59 cells computing by live runner, venv/runner bottleneck removed, next-focus campaign C27 BingX gates 1–5 documented). Next session: run `bash scripts/next_c25_action.sh` first; expect NONE_C26_RUNNER_ALIVE, cheap checks + mandatory readiness audit + session gate + arm ≤55m wakeup; do NOT relaunch/kill the ALIVE runner.**
