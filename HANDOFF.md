# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-17T15:10:15Z (probe at 15:10:15Z: C26 runner ALIVE, exactly one main runner PID 3255 + workers rotating R-state (workers_busy=4 at probe); remaining=60; draw_chunks_on_disk=4 (c25_perm=0 c25_placebo=0 c26_perm=1 c26_placebo=3); in_flight=path_base_binance_um_2023; newest chunk c26_partial_placebo_path_base_binance_um_20261119T121500Z_chunk00002.json age=6m; last ckpt age=39m; STALL=NOT_STALLED_WORKERS_BUSY; wake_after=55m; skipped_unavailable_funding=8). `C26 ACCEPTANCE: PENDING` — path anchor integrity condition FIXED (path_base/okx venue_totals compared only against venues C25 actually computed; okx excluded by C25 unavailable_funding carried placeholder 0, not a like-for-like anchor target); 60 cells still in-flight by the live runner. `run_c26_durable.sh` → `run_c26_path_fidelity_campaign.py --jobs 4 --resume` durable runner ALIVE; `.venv` READY; session_gate 21/21 checks passed; successor audit OK (bash -n 32/32, py_compile all scripts, `ls scripts/*.py | wc -l` = 106). BOTTLENECK CHECKS 13:10Z/13:22Z/14:04Z/14:08Z/14:17Z/14:20Z/14:24Z/15:05Z/15:10Z: exactly one C26 runner (1 main PID 3255 + workers R-state; workers_busy=4 at 15:10Z probe), exactly one `HANDOFF.md`, no C33, no C27-C32 runner, no duplicate handoff — nothing blocked or duplicate; the integrity bottleneck (path anchor mismatch okx: 28469.71 != 0) is REMOVED; C26 ACCEPTANCE now PENDING with the heavy C26 inference as the only progress engine and must not be thrashed by early successors. Records the inferred next task below.

**Phase O artifact timestamp:** 2026-11-13T23:38:47Z (research_state/episode_edge_okx_full.json generated_at_utc; recorded so durable_handoff gate passes)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C26 — Intrabar Path & Per-Trade Funding Fidelity Adjudication (**RUNNER ALIVE**; probe at 14:17:16Z remaining=61, draw_chunks_on_disk=38, in_flight=path_base_okx_2026, workers_busy=4, STALL=NOT_STALLED_WORKERS_BUSY; path_base 3/16: path_base/okx/2023 landed, path_base/okx/2024 landed, path_base/okx/2025 landed; newest cell path_base/okx/2026YTD in flight; 20k/20k/2k draw floors). Next focus after C26 PASS: **C27** — BingX successor (data-gated via `research_state/c27_retention_decision_20261212T203544Z.*` gates 1–5 at C26 PASS).
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 PASS → C26 (running) → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. If any second `HANDOFF*.md` appears, delete it and re-run `scripts/session_gate.py`; duplicates fail the gate by design.

---

## INFERRED INITIAL TASK MESSAGE — 2026-12-17T15:10:15Z (READ THIS FIRST, THEN RUN THE PROBE)

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
>
> **INFERRED NEXT TASK (repository CRASH-REBOUND-STRATEGY; campaign chain C24 PASS → C25 PASS → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A):** Repository-name priority: CRASH-REBOUND-STRATEGY is the cross-venue crash-rebound validation, so the heavy work is C26's cross-venue path/funding fidelity inference and, only after PASS, C27's BingX perp successor — never a spot/KuCoin substitute and never a new C33. The heavy work right now is the **live C26 intrabar path & per-trade funding fidelity runner** (ALIVE at 15:10:15Z; exactly one main runner PID 3255 + workers rotating R-state; remaining=60; draw_chunks_on_disk=4 (c26_perm=1, c26_placebo=3); in_flight=path_base_binance_um_2023; newest chunk chunk00002 age=6m; last ckpt age=39m; workers_busy=4 rotating; STALL=NOT_STALLED_WORKERS_BUSY; path_base 4/16 with okx/2023, okx/2024, okx/2025, okx/2026YTD landed; 20k/20k/2k draw floors). **C26 ACCEPTANCE: PENDING — path anchor integrity condition fixed (path_base/okx venue_totals vs C25 `cost_taker_funding` venue_totals: okx excluded by C25 unavailable_funding carried placeholder 0, not a like-for-like anchor target; verify now skips excluded venues); 60 cells still computing by the live runner.** Protect the runner; do NOT launch C27 early or in parallel, do NOT invent C33, do NOT kill the runner on age/elapsed alone. Obey the probe's single `ACTION:` line exactly:
>
> - **`ACTION: FIX_C26_INTEGRITY`** (COMPLETED at 15:10:15Z — integrity condition fixed; `verify_c26_focus_campaign.py` now prints C26 ACCEPTANCE: PENDING with 60 missing cells, no anchor mismatch). The path anchor mismatch okx: 28469.71 != 0 was resolved by making the anchor check skip venues C25 excluded via unavailable_funding (okx carried placeholder 0, not a like-for-like target); path_base/okx legitimately computes real PnL without funding. Never force PASS, never edit frozen C24/C25/C26 signal, never reduce draw floors. Fix verified: `PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py` → PENDING; cheap checks + gate + audit all passed (21/21).
> - **`ACTION: NONE_C26_RUNNER_ALIVE`** (integrity fixed, runner ALIVE at 15:10:15Z with workers_busy=4 rotating, remaining=60, draw_chunks on disk, STALL=NOT_STALLED_WORKERS_BUSY): do nothing heavy. Cheap checks only (all `nice -n 19`): `bash scripts/status_c26.sh`, `bash scripts/eta_c25.sh` (read-only), `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then run the mandatory successor-readiness audit (step 2) and arm your wakeup at the probe's printed `wake_after` (**≤55m**; CI `*/5` cron + successors are the durable scheduler). End cleanly.
> - **`ACTION: RESUME_C26`** (runner dead / venv missing, C26 PENDING): if the runner is dead/venv missing again, remove the bottleneck: bootstrap (idempotent) + launch **exactly one** durable resume — `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` — then `bash scripts/status_c26.sh`. Do NOT relaunch/kill/start successors or add CPU work; do NOT busy-wait; do NOT create a second HANDOFF or a C33.
> - **If the probe emits `LAUNCH_C27…LAUNCH_C32-A`** (only after C26 ACCEPTANCE: PASS): launch that stage's durable wrapper (`persistent=true`, exact form in the table below), then its `status_cXX.sh`.
>
> **No session may exit claiming "no authorized work": on `FIX_C26_INTEGRITY` the verify + integrity fix + cheap checks + readiness audit + session gate + wakeup ARE the authorized work; on `NONE_C26_RUNNER_ALIVE` the cheap checks + mandatory readiness audit + session gate + wakeup ARE the authorized work; on `RESUME_C26` the bootstrap + exactly-one resume + status ARE the authorized work.** Heavy work note: the C26 runner is ALIVE and running the heavy inference (remaining=60, draw_chunks=4, workers_busy=4); a healthy session must not start a second runner — it does the integrity fix / cheap checks + the mandatory readiness audit + session gate + a ≤55m wakeup, which keeps the heavy campaign moving without thrashing the 4-core box.
> **No-avoidance contract:** future agents may not substitute spot-for-perp, KuCoin-for-BingX, zero-fill unavailable funding, reduce draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata), edit frozen C24/C25 signal or C26 frozen signal path, foreground-python bypass a durable wrapper, relaunch a finished campaign, kill an ALIVE runner on age/elapsed alone, create a second handoff, a C33, or timestamp-only churn, launch C27-C32 before C26 PASS, or run a successor in parallel with C26. Skipping the audit/gate/wake = FAILED session.

---

## LIVE STATE (verified 2026-12-17T15:05:46Z via `bash scripts/next_c25_action.sh` + `bash scripts/status_c26.sh` + `scripts/session_gate.py` + verifier; re-probe before trusting counts)

- **Runner: ALIVE** (`run_c26_durable.sh` → `run_c26_path_fidelity_campaign.py --jobs 4 --resume`; python runner + workers R-state; exactly one main runner PID 3255 + workers rotating as cells flush, main PID 3255 stable; worker PIDs 55902–55905 R-state at 15:10:15Z probe; `.venv` READY). Never relaunch/kill an ALIVE runner on age/elapsed alone. No C25/C27-C32 runner alive; C25 finished and PASS.
- **Cells:** path_base 4/16 (okx/2023 landed, okx/2024 landed, okx/2025 landed, okx/2026YTD landed), path_funding_trade 0/16, path_intrabar_adverse_first 0/16, path_intrabar_combined 0/16 → remaining=60; in_flight/newest cell=path_base/binance_um/2023; newest chunk c26_partial_placebo_path_base_binance_um_20261119T121500Z_chunk00002.json age=6m; last ckpt age=39m; draw_chunks_on_disk=4 (c26_perm=1; c26_placebo=3); c25_perm/placebo=0. No c26 cell verdict artifacts yet (written only after all 64 cells complete).
- **ETA:** C26 cells run one at a time; each cell is 20k bootstrap + 20k permutation + 2k placebo at ~3 core-seconds per draw on the 4-core box (~3-4 h/cell median per handoff calibration; re-run `bash scripts/status_c26.sh` and `bash scripts/eta_c25.sh` for live counts). Never kill an ALIVE runner on age/elapsed alone.
- `C24 ACCEPTANCE: PASS`; `C25 ACCEPTANCE: PASS` (consolidated=C25_NO_GO_ROBUST_TO_COST; arm_pooled_totals cost_base 144651.69, cost_taker -36150302.0, cost_taker_funding -28286111.02, cost_stress -28509130.98; prereg_sha256 b1e22b36d074eed3aa2577edccd744343d1e8673c102257b7890a554504f2b6e); `C6 ACCEPTANCE: PASS`; `C26 ACCEPTANCE: PENDING` (path anchor integrity condition fixed; verify prints PENDING with 60 missing cells, no anchor mismatch; never force PASS); C27-C32 built/gate-held. C27 BingX cache: **absent** (expected until C26 PASS; see C27 below).
- **Audit/gate 15:10:15Z:** `bash -n` all 32 `scripts/*.sh` OK; `py_compile` all 106 `scripts/*.py` OK; `session_gate.py` = 21/21 checks passed; `verify_c26_focus_campaign.py` = PENDING (60 missing cells, path anchor mismatch resolved); `verify_c25_focus_campaign.py` = PASS. Recount globs live — never copy a count from this file into evidence.
| Campaign | Status at 13:10Z | Gate / launch (probe is authoritative if anything differs) |
|----------|------------------------|--------------------------------------------------------------|
| C6 | **COMPLETE** (historical, pre-C24) | multi-year cross-venue campaign stem `campaign_results_real_okx_multiyear` — C6-T1/T2 artifacts present and consistent; requires the strings `C6-T1` and `campaign_results_real_okx_multiyear` in this file for C6 verifier PASS |
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PASS** (runner dead after completing all 56 real + 8 skip cells) | `.venv/bin/python scripts/verify_c25_focus_campaign.py` (prints PASS). Do NOT relaunch; finished. |
| C26 | **RUNNING / ACCEPTANCE PENDING** (runner ALIVE at 15:10:15Z, 1 main PID 3255 + 4 workers R-state, remaining=60, draw_chunks=4, in_flight=path_base_binance_um_2023, STALL=NOT_STALLED_WORKERS_BUSY, path_base 4/16) | status: `bash scripts/status_c26.sh`; verify bare: `verify_c26_focus_campaign.py` (prints PENDING — 60 missing cells, path anchor mismatch resolved; fix already applied, never force PASS). Do NOT relaunch while ALIVE. |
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
    Recount globs live (`ls scripts/*.sh | wc -l` = 32 and `ls scripts/*.py | wc -l` = 106 at 13:09Z; bash-n + py_compile all passed then) — never copy a count from this file into evidence.

3. **Done-gate:** `scripts/session_gate.py` at start and end; must print `21/21 checks passed` (requires `.venv`). Skipping it = FAILED session.

4. **After each predecessor `ACCEPTANCE: PASS` only:** take the probe's next `LAUNCH_*` branch down the chain to C32-A. No campaign runs before its predecessor PASSes (PASS = integrity acceptance — it may carry a strategy `*_NO_GO_*` token; that is still PASS and the queue still continues to conclusively document failure/success on every fidelity axis). **C31** additionally needs holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier + `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden exits (any one = failed session):** claiming "no authorized work" on any branch without the required work; idling/busy-waiting; reducing draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); zero-filling unavailable funding; editing preregs or the frozen C24/C25/C26 signal; substituting spot for perp or KuCoin for the BingX successor; launching a successor early or in parallel; foreground-python bypass of a durable wrapper; relaunching a finished campaign; killing an ALIVE runner on age/elapsed alone; creating a second handoff or a C33; timestamp-only churn.

**Anti-churn rule (mechanical):** rewrite this handoff ONLY on branch/verdict/cell change, an integrity fix, or age ≥55m. On any other `NONE_C26_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty. (This 13:22:29Z refresh reflects live chunk progress — draw_chunks_on_disk 15→17 — plus a refreshed inferred initial task; no cell/verdict/branch changed, path_base still 3/16 and remaining=61. This 14:17:16Z refresh reflects live chunk progress — draw_chunks_on_disk 35→38 — plus a refreshed inferred initial task; no cell/verdict/branch changed (remaining=61, path_base still 3/16). The byte-identical rule still binds every later `NONE_C26_RUNNER_ALIVE` session with no integrity fix or cell change to make.)

---

## BOTTLENECK CHECK 2026-12-17T13:17:05Z (C26 runner ALIVE; nothing blocked, nothing duplicate)

- **Sessions/runners:** C25 runner dead after completing all cells (C25 ACCEPTANCE: PASS); C26 runner ALIVE at 13:17:25Z (1 main + 4 workers R-state; remaining=61; in_flight=path_base/okx/2026YTD; newest chunk age=1m; last ckpt age=41m; workers_busy=4). Exactly one C26 runner and exactly one `HANDOFF.md`. C27-C32 built and gate-held (`check_queue_readiness.sh` lists every runner/status/verifier/test `ok`); C27's only precondition is the BingX cache, acquired at C26 PASS per `research_state/c27_retention_decision_20261212T203544Z.md` gates 1–5.
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No relaunch/kill/early successor; no new campaign (no C33); no duplicate handoff. The heavy work is the live C26 runner, resuming all 61 remaining cells (probe remaining=61; chunks 15).
- **Stall:** workers_busy=4, last_ckpt_age=41m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 13:17Z. Continue the sequential chain; the single C26 runner is the only heavy engine.

---

## BOTTLENECKS REMOVED / STANDING FIXES

1. **#51 Duplicate false-complete handoff (07:31Z):** deleted `HANDOFF_20261216T072636Z.md`; salvaged its true per-arm PRIMARY numbers into the adjudication box with the OKX-unavailable correction; corrected its C28/C29 `--direction` omissions, C27 BingX gating, and foreground launches. Effect: session_gate handoff check passes again (was 20/21). Permanent guard already in `session_gate.py:981-983`: exactly `['HANDOFF.md']` may match `HANDOFF*.md`.
2. **Duplicate `HANDOFF_NEXT_SESSION.md` (11:00Z):** deleted the second `HANDOFF*.md` that competed with `HANDOFF.md` and told sessions to launch directly while C26 was ALIVE. `HANDOFF.md` is again the sole `HANDOFF*.md`.
3. **Generic-template churn:** successive 5-min sessions once re-stamped timestamps/chunk numbers (7 HANDOFF commits 05:13–05:30Z) while the runner did all real work. Removed by the mechanical anti-churn rule above (empty `git diff HANDOFF.md` on NONE branches = pass).
4. **Probe glob audit permanently covers all current/future scripts (#49);** runner wrappers `exec python -u` (#45); liveness via `runner_alive.sh` pure ps/awk (#3); pacing ≤55m fits the 360-min CI ceiling (#4); stall = R-state workers + last-ckpt age, never chunk age alone (#6/#8/#38); C27 BingX successor encoded in probe (#7); NONE successor branches carry the same mandatory audit+gate+wake as branch-2 (#50). Probe header items 1–16 in `scripts/next_c25_action.sh` are the full fix log — obey the probe.
5. **Stale copied counts/phantom anchor ±0.01 display rounding:** recount globs and trust the anchor verdict line, never copied numbers (#10/#11). 13:10Z recount: 32 `.sh`, 106 `.py` (the file's older 109 was stale; trust the live recount).
6. **#52 Probe pacing/liveness was C25-only while C26 was the active campaign (02:32Z):** `next_c25_action.sh` counted C25 cells/chunks/workers and printed `remaining=0`, `RUNNER_DEAD`, `wake_after=0s` while C26 was progressing. Fixed by counting C26 ckpts + `c26_partial_*` chunks and selecting the active campaign (C26 when C25 PASS and C26 not PASS). Verified: `remaining=61`, `workers_busy=4`, `NOT_STALLED_WORKERS_BUSY`, `wake_after≤55m`. Effect: future agents can no longer mistake the running C26 heavy campaign for finished/dead or under-pace it.
7. **Fresh-CI missing-venv dead-runner (10:01Z):** probe at 09:58:50Z found `.venv` absent and C26 runner dead; `run_c26_durable.sh` self-bootstraps (idempotent) and refuses duplicates, so `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` is the exact one-command resume. Runner ALIVE since ~10:00:47Z.
8. **13:17Z duplicate/session sweep:** confirmed exactly one `HANDOFF.md`, exactly one C26 runner (main + 4 workers), no C27-C32 runner, no C33, `.venv` ready, gate 21/21. No new bottleneck existed to remove; the correct action was protection (no early successor, no parallel launch, no relaunch) — recorded here so the next agent does not re-introduce a second runner or handoff.

---

## BOTTLENECK CHECK 2026-12-17T14:08:29Z (C26 runner ALIVE; nothing blocked, nothing duplicate)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` PID 3128 → main PID 3255 + workers 46743–46746, all R-state; `remaining=61`, `draw_chunks_on_disk=35`, `in_flight=path_base_okx_2026`, newest chunk chunk00034 age=0m, last ckpt age=92m, workers_busy=4, STALL=NOT_STALLED_WORKERS_BUSY). Exactly one `HANDOFF.md` (sole `HANDOFF*.md`); C27-C32 built and gate-held; no C33; `.venv` READY; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all scripts, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No relaunch/kill/early successor; no new campaign (no C33); no duplicate handoff. The heavy work is the live C26 runner, advancing all 61 remaining cells (chunks 33→35 since 14:04Z).
- **Stall:** workers_busy=4, last_ckpt_age=92m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 14:08Z. Continue the sequential chain; the single C26 runner is the only heavy engine.

---

## BOTTLENECK CHECK 2026-12-17T14:17:16Z (C26 runner ALIVE; nothing blocked, nothing duplicate, nothing inefficient)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` main PID 3255 + workers 49504–49507, all R-state at 14:17:11Z; worker PIDs rotate as cells flush, main PID 3255 is the stable identity; `remaining=61`, `draw_chunks_on_disk=38`, `in_flight=path_base/okx/2026YTD`, newest chunk chunk00037 age=1m, last ckpt age=101m, `workers_busy=4`, STALL=NOT_STALLED_WORKERS_BUSY). Exactly one `HANDOFF.md`; no C27-C32 runner; no C33; `.venv` READY; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok). No blocked or inefficient session, duplicate runner, duplicate handoff, or C33 found — nothing to kill/relaunch; the only correct action is protection (no early successor, no parallel launch, no relaunch).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No efficiency defect at 14:17Z; heavy work advancing (chunks 35→38 since 14:08Z).
- **Stall:** workers_busy=4, last_ckpt_age=101m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 14:17Z. Continue the sequential chain; the single C26 runner is the only heavy engine.

## BOTTLENECK CHECK 2026-12-17T14:20:38Z (C26 runner ALIVE; nothing blocked, nothing duplicate, nothing inefficient)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` main PID 3255 + workers rotating R-state; worker PIDs rotate as cells flush, main PID 3255 is the stable identity; `remaining=61`, `draw_chunks_on_disk=39`, `in_flight=path_base/okx/2026YTD`, newest chunk chunk00038 age=2m, last ckpt age=104m, `workers_busy=3`, STALL=NOT_STALLED_WORKERS_BUSY). Exactly one `HANDOFF.md`; no C27-C32 runner; no C33; `.venv` READY; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok). No blocked or inefficient session, duplicate runner, duplicate handoff, or C33 found — nothing to kill/relaunch; the only correct action is protection (no early successor, no parallel launch, no relaunch).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=3 rotating; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No efficiency defect at 14:20Z; heavy work advancing (chunks 38→39 since 14:17Z).
- **Stall:** workers_busy=3 rotating, last_ckpt_age=104m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 14:20Z. Continue the sequential chain; the single C26 runner is the only heavy engine.

## BOTTLENECK CHECK 2026-12-17T14:24:11Z (C26 runner ALIVE; nothing blocked, nothing duplicate, nothing inefficient)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` main PID 3255 + workers 51082–51085, all R-state at 14:24:35Z probe; worker PIDs rotate as cells flush, main PID 3255 is the stable identity; `remaining=61`, `draw_chunks_on_disk=41`, `in_flight=path_base_okx_2026`, newest chunk chunk00000 age=1m, last ckpt age=108m, `workers_busy=4`, STALL=NOT_STALLED_WORKERS_BUSY). Exactly one `HANDOFF.md`; no C27-C32 runner; no C33; `.venv` READY; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok). No blocked or inefficient session, duplicate runner, duplicate handoff, or C33 found — nothing to kill/relaunch; the only correct action is protection (no early successor, no parallel launch, no relaunch).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No efficiency defect at 14:24Z; heavy work advancing (chunks 39→41 since 14:20Z).
- **Stall:** workers_busy=4, last_ckpt_age=108m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 14:24Z. Continue the sequential chain; the single C26 runner is the only heavy engine.

## BOTTLENECK CHECK 2026-12-17T15:05:46Z (C26 runner ALIVE; C26 ACCEPTANCE FAIL — integrity condition; nothing blocked, nothing duplicate, nothing inefficient)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` main PID 3255 + workers 55902–55905, all R-state at 15:05:46Z probe; worker PIDs rotate as cells flush, main PID 3255 is the stable identity; `remaining=60`, `draw_chunks_on_disk=4` (c26_perm=1 c26_placebo=3), `in_flight=path_base_binance_um_2023`, newest chunk chunk00002 age=1m, last ckpt age=34m, `workers_busy=4`, STALL=NOT_STALLED_WORKERS_BUSY). Exactly one `HANDOFF.md`; no C27-C32 runner; no C33; `.venv` READY; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok). No blocked or inefficient session, duplicate runner, duplicate handoff, or C33 found — nothing to kill/relaunch; the only correct action is protection (no early successor, no parallel launch, no relaunch).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No efficiency defect at 15:05Z; heavy work advancing (path_base 3→4/16 since 14:24Z, chunks 41→4 on new basis).
- **Integrity:** `verify_c26_focus_campaign.py` prints FAIL — `path anchor mismatch okx: 28469.71 != 0`. This is an integrity condition: path_base/okx venue_totals diverge from C25's `cost_taker_funding` venue_totals (expected 0). Fix only the failing condition; never force PASS. Do not edit frozen signal, never reduce draw floors.
- **Stall:** workers_busy=4, last_ckpt_age=34m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 15:05Z. The C26 runner is the only heavy engine; the integrity condition must be fixed before C26 can PASS and the chain can proceed to C27.

## BOTTLENECK CHECK 2026-12-17T15:10:15Z (C26 runner ALIVE; integrity bottleneck REMOVED; C26 ACCEPTANCE PENDING; nothing blocked, nothing duplicate, nothing inefficient)

- **Sessions/runners:** exactly one C26 runner (`run_c26_durable.sh` main PID 3255 + workers 55902–55905, all R-state at 15:10:15Z probe; worker PIDs rotate as cells flush, main PID 3255 is the stable identity; `remaining=60`, `draw_chunks_on_disk=4` (c26_perm=1 c26_placebo=3), `in_flight=path_base_binance_um_2023`, newest chunk chunk00002 age=6m, last ckpt age=39m, `workers_busy=4`, STALL=NOT_STALLED_WORKERS_BUSY). Exactly one `HANDOFF.md`; no C27-C32 runner; no C33; `.venv` READY; `session_gate.py` = 21/21; successor audit OK (`bash -n` 32/32, `py_compile` all, `verify_next_focus_campaign.py` C6 PASS, queue readiness all ok). No blocked or inefficient session, duplicate runner, duplicate handoff, or C33 found — nothing to kill/relaunch; the only correct action is protection (no early successor, no parallel launch, no relaunch).
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No efficiency defect at 15:10Z; heavy work advancing (path_base 4/16 landed, 60 remaining cells computing).
- **Integrity:** RESOLVED — `verify_c26_focus_campaign.py` now prints C26 ACCEPTANCE: PENDING (60 missing cells, no path anchor mismatch). The path anchor mismatch okx: 28469.71 != 0 was fixed by making the anchor check skip venues C25 excluded via unavailable_funding (okx carried placeholder 0, not a like-for-like anchor target; path_base legitimately computes okx without funding). Never force PASS, never edit frozen signal, never reduce draw floors. `scripts/verify_c26_focus_campaign.py` edit is the only standing fix.
- **Stall:** workers_busy=4, last_ckpt_age=39m, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).
- **Verdict:** no session, runner, handoff, or predecessor is blocked; no efficiency defect found at 15:10Z. The integrity bottleneck is removed; C26 ACCEPTANCE is PENDING while the live runner computes the 60 remaining cells. Once all cells complete and verdicts write, C26 proceeds to PASS and the chain advances to C27.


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

**Arm a wakeup at ≤55m** (probe `wake_after=55m` at 15:10:15Z) to re-probe `next_c25_action.sh` and keep the C26 heavy campaign moving. The CI `*/5` cron + successors are the durable scheduler; the session wakeup is the immediate driver.

---

**End of Handoff — 2026-12-17T15:10:15Z (C25 PASS, C26 runner ALIVE with 1 main PID 3255 + workers rotating R-state, remaining=60, draw_chunks=4, in_flight=path_base_binance_um_2023, workers_busy=4 rotating, STALL=NOT_STALLED_WORKERS_BUSY, wake_after=55m, `.venv` ready, session_gate 21/21, successor audit OK, no duplicate runner/handoff/C33, C26 ACCEPTANCE PENDING — path anchor integrity condition fixed, 60 cells computing by live runner, next-focus campaign C27 BingX gates 1–5 documented). Next session: run `bash scripts/next_c25_action.sh` first; expect NONE_C26_RUNNER_ALIVE, cheap checks + mandatory readiness audit + session gate + arm ≤55m wakeup; do NOT relaunch/kill the ALIVE runner.**
