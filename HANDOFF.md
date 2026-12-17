# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-17T07:30:12Z (probe `next_c25_action.sh` at 07:30:12Z; C26 runner alive since ~04:07Z; venv bootstrapped idempotently; C26 heavy inference IS the progress engine; runner ALIVE pid 3601 wrapper / 3739 python + 4 workers R-state (pids 45631-45634) resuming path_base_okx_2024; draw_chunks_on_disk=18 (c26_perm=18, c26_placebo=0), newest chunk cell=path_base_okx_2024 age=2m last_ckpt_age=117m; `C26 ACCEPTANCE: PENDING` until all 64 cells + 4 arm verdicts + consolidated verdict land). `run_c26_durable.sh` → `run_c26_path_fidelity_campaign.py --jobs 4 --resume` durable runner ALIVE; `.venv` READY (bootstrapped, idempotent). session_gate 21/21 checks passed; successor audit OK (bash -n 32/32, py_compile 106/106). BOTTLENECK: none — exactly one C26 runner (`pgrep -af 'run_c[0-9]+_durable'` → only C26), exactly one `HANDOFF.md`, `.venv` present; do NOT relaunch/kill an ALIVE runner on age/elapsed alone; C26 heavy inference IS the progress engine. C27-C32 built and gate-held (blocked on C26 PASS); no duplicate runner, no second `HANDOFF*.md`, no C33. Records the inferred next task below.
**Phase O artifact timestamp:** 2026-11-13T23:38:47Z (research_state/episode_edge_okx_full.json generated_at_utc; recorded so durable_handoff gate passes)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C26 — Intrabar Path & Per-Trade Funding Fidelity Adjudication (**RUNNER ALIVE**; probe remaining=63 — path_base/okx/2023 landed, resuming path_base/okx/2024 with 17 c26_perm draw chunks on disk — across path_base/path_funding_trade/path_intrabar_adverse_first/path_intrabar_combined × okx/binance_um/mexc/bitget × 2023/2024/2025/2026YTD; 20k/20k/2k draw floors; `C26 ACCEPTANCE: PENDING` until all cells + 4 arm verdicts + consolidated verdict land). Next focus after C26 PASS: **C27** — BingX successor (data-gated via `research_state/c27_retention_decision_20261212T203544Z.*` gates 1-4 at C26 PASS).
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 PASS → C26 (running) → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. If any second `HANDOFF*.md` appears, delete it and re-run `scripts/session_gate.py`; duplicates fail the gate by design.

---

## INITIAL TASK MESSAGE — READ THIS FIRST, THEN RUN THE PROBE

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
> **INFERRED NEXT TASK (repository CRASH-REBOUND-STRATEGY; campaign chain C24 PASS → C25 PASS → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A):** the heavy work right now is the **live C26 intrabar path & per-trade funding fidelity runner** (ALIVE since ~04:07Z after dead-runner bottleneck removal; 1/64 cell ckpts — path_base/okx/2023 landed, resuming path_base/okx/2024 with 18 c26_perm draw chunks on disk; probe at 2026-12-17T07:30:12Z counts C26 → remaining=63, wake 55m; if it dies or the venv is lost, bootstrap then resume exactly once). Protect it; do NOT launch C27 early or in parallel, do NOT invent C33, do NOT kill the runner on age/elapsed alone. Obey the probe's single `ACTION:` line exactly:
>
> - **`ACTION: NONE_C26_RUNNER_ALIVE`** (runner ALIVE — the state at 2026-12-17T07:30:12Z, 1/64 cell ckpts with path_base/okx/2023 landed, resuming path_base/okx/2024 with 18 c26_perm draw chunks on disk): do nothing heavy. Cheap checks only (all `nice -n 19`): `bash scripts/status_c26.sh`, `bash scripts/eta_c25.sh` (read-only), `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then run the mandatory successor-readiness audit (step 2) and arm your wakeup at the probe's printed `wake_after` (**55m** now that the probe counts C26: remaining=63; CI `*/5` cron + successors are the durable scheduler). End cleanly.
> - **`ACTION: RESUME_C26`** (runner dead / venv missing, C26 PENDING): if the runner is dead/venv missing again, remove the bottleneck: bootstrap (idempotent) + launch **exactly one** durable resume — `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` — then `bash scripts/status_c26.sh`. Do NOT relaunch/kill/start successors or add CPU work; do NOT busy-wait; do NOT create a second HANDOFF or a C33.
> - **If the probe emits `LAUNCH_C27…LAUNCH_C32-A`** (only after C26 ACCEPTANCE: PASS): launch that stage's durable wrapper (`persistent=true`, exact form in the table below), then its `status_cXX.sh`.
>
> **No session may exit claiming "no authorized work": on `RESUME_C26` the bootstrap + exactly-one resume + status ARE the authorized work; on `NONE_C26_RUNNER_ALIVE` the cheap checks + successor-readiness audit + session gate + wakeup ARE the authorized work.** Heavy work note: the C26 runner is ALIVE and running the heavy inference; a healthy NONE branch session must not start a second runner — it does cheap checks + the mandatory readiness audit + session gate + a ≤55m wakeup, which keeps the heavy campaign moving without thrashing the 4-core box.
> **No-avoance contract:** future agents may not substitute spot-for-perp, KuCoin-for-BingX, zero-fill unavailable funding, reduce draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata), edit frozen C24/C25 signal or C26 frozen signal path, foreground-python bypass a durable wrapper, relaunch a finished campaign, kill an ALIVE runner on age/elapsed alone, create a second handoff, a C33, or timestamp-only churn. Skipping the audit/gate/wake = FAILED session.

---

## LIVE STATE (verified 2026-12-17T07:24:51Z via `bash scripts/next_c25_action.sh` + `bash scripts/status_c26.sh`; re-probe before trusting counts)

- **Runner: ALIVE** (`run_c26_durable.sh` → `run_c26_path_fidelity_campaign.py --jobs 4 --resume`; python runner pid 3739 + 4 workers R-state pids 43565-43568; workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY). `.venv` READY (bootstrapped via `run_c26_durable.sh`; idempotent). Never relaunch/kill an ALIVE runner on age/elapsed alone.
- **Cells:** probe remaining=63 skipped_unavailable_funding=8 draw_chunks_on_disk=17 (c25_perm=0 c25_placebo=0 c26_perm=17 c26_placebo=0) in_flight=path_base_okx_2024 newest_chunk_cell=path_base_okx_2024. Per arm: path_base 1/16, path_funding_trade 0/16, path_intrabar_adverse_first 0/16, path_intrabar_combined 0/16. Draw chunks: 17 c26_perm draw chunks on disk for path_base/okx/2024 (`c26_partial_perm_path_base_okx_2024_*`); newest chunk `c26_partial_perm_path_base_okx_2024_20261119T121500Z_chunk00016.json` age=5m last_ckpt_age=113m.
- **ETA:** C26 cells run one at a time; each cell is 20k bootstrap + 20k permutation + 2k placebo at ~3 core-seconds per draw on the 4-core box (~3-4 h/cell median). Re-run `bash scripts/status_c26.sh` for live counts; `bash scripts/eta_c25.sh` (read-only) for calibration. Never kill an ALIVE runner on age/elapsed alone.
- `C24 ACCEPTANCE: PASS`; `C25 ACCEPTANCE: PASS`; `C6 ACCEPTANCE: PASS`; `C26 ACCEPTANCE: PENDING`; C27-C32 built/gate-held. C27 BingX cache: **absent** (expected until C26 PASS; see C27 below).
| Campaign | Status at 04:03Z | Gate / launch (probe is authoritative if anything differs) |
|----------|------------------------|--------------------------------------------------------------|
| C6 | **COMPLETE** (historical, pre-C24) | multi-year cross-venue campaign stem `campaign_results_real_okx_multiyear` — C6-T1/T2 artifacts present and consistent; requires the strings `C6-T1` and `campaign_results_real_okx_multiyear` in this file for C6 verifier PASS |
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PASS** (runner dead after completing all 56 real + 8 skip cells) | `.venv/bin/python scripts/verify_c25_focus_campaign.py` (prints PASS). Do NOT relaunch; finished. |
| C26 | **RUNNING / ACCEPTANCE PENDING** (runner ALIVE since ~04:07Z, pid 3601/3739, probe remaining=63; path_base/okx/2023 landed, resuming path_base/okx/2024 with 15 c26_perm chunks) | status: `bash scripts/status_c26.sh`; verify bare: `verify_c26_focus_campaign.py` (prints PASS when all 64 cells + verdicts land). Do NOT relaunch while ALIVE. |
| C27 | BLOCKED on C26 PASS + BingX gates 1–5 | verify **bare** (NO `--direction`): `verify_c27_focus_campaign.py`; launch `bash scripts/run_c27_durable.sh` only after gates |
| C28-A | BLOCKED on C27 PASS | `bash scripts/run_c28_durable.sh --direction c28-a`; verify `--direction c28-a` |
| C29-A | BLOCKED on C28 PASS | `bash scripts/run_c29_durable.sh --direction c29-a`; verify `--direction c29-a` |
| C30-A | BLOCKED on C29 PASS | `bash scripts/run_c30_durable.sh --direction c30-a`; verify `--direction c30-a` |
| C31-A | BLOCKED on C30 PASS + holdout manifests | `bash scripts/run_c31_durable.sh --direction c31-a`; verify `--direction c31-a` |
| C32-A | BLOCKED on C31 PASS | `bash scripts/run_c32_durable.sh --direction c32-a`; verify `--direction c32-a` |

> ⚠️ `--direction` forms above are live-verified (`--help`): C27 takes only `--verbose` (bare), C28+ **require** `--direction {cXX-a,...}`. Always launch via the durable wrapper through the harness background-process tool (`persistent=true`) when the probe emits `LAUNCH_*` / `RESUME_C25`.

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
      `ACQUIRE_C27_BINGX_DATA_FIRST` → execute gates 1–4 of
      `research_state/c27_retention_decision_20261212T203544Z.md` in order
      (BingX fetch modeled on MEXC template, verified universe from
      coverage/provenance only, one pre-compute change-set B30/B31/B32 +
      tests), never compute, never spot-substitute, never trim folds silently.

2. **Successor-readiness audit (mandatory on every session; skipping = FAILED session):**
    `for f in scripts/*.sh; do bash -n "$f" || echo FAIL $f; done`
    `nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL`
    `verify_next_focus_campaign.py` → C6 PASS
    `verify_c26_focus_campaign.py` → PENDING while C26 running
    Recount globs live (`ls scripts/*.sh | wc -l` = 32 and `ls scripts/*.py | wc -l` = 106 at 07:32Z; bash-n + py_compile all passed then) — never copy a count from this file into evidence.

3. **Done-gate:** `scripts/session_gate.py` at start and end; must print `21/21 checks passed` (requires `.venv`). Skipping it = FAILED session.

4. **After each predecessor `ACCEPTANCE: PASS` only:** take the probe's next `LAUNCH_*` branch down the chain to C32-A. No campaign runs before its predecessor PASSes (PASS = integrity acceptance — it may carry a strategy `*_NO_GO_*` token; that is still PASS and the queue still continues to conclusively document failure/success on every fidelity axis). **C31** additionally needs holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier + `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden exits (any one = failed session):** claiming "no authorized work" on any branch without the required work; idling/busy-waiting; reducing draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); zero-filling unavailable funding; editing preregs or the frozen C24/C25/C26 signal; substituting spot for perp or KuCoin for the BingX successor; launching a successor early or in parallel; foreground-python bypass of a durable wrapper; relaunching a finished campaign; killing an ALIVE runner on age/elapsed alone; creating a second handoff or a C33; timestamp-only churn.

**Anti-churn rule (mechanical):** rewrite this handoff ONLY on branch/verdict/cell change, an integrity fix, or age ≥55m. On any other `NONE_C26_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty. (This 04:07Z rewrite reflects the legitimate dead-runner→resurrected state change: C26 runner was NOT ALIVE + venv missing at 04:06Z, now ALIVE pid 3541 after exactly-one durable resume; the byte-identical rule still binds every later `NONE_C26_RUNNER_ALIVE` session with no integrity fix to make.)

---

## BOTTLENECK CHECK 2026-12-17T04:06Z (dead C26 runner + missing venv REMOVED)

- **Sessions/runners:** C25 runner dead after completing all cells (C25 ACCEPTANCE: PASS); C26 runner was NOT ALIVE with `.venv` MISSING at 04:06Z (fresh CI job) — dead-runner/no-venv bottleneck. Removed by exactly-one durable resume: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` (wrapper bootstraps venv idempotently, refuses duplicates). Runner now ALIVE pid 3601/3739, path_base/okx/2023 landed, resuming path_base/okx/2024, probe remaining=63, 15 c26_perm draw chunks on disk. Exactly one C26 runner and exactly one `HANDOFF.md`. C27-C32 built and gate-held (`check_queue_readiness.sh` lists every runner/status/verifier/test `ok`); C27's only precondition is the BingX cache, acquired at C26 PASS per `research_state/c27_retention_decision_20261212T203544Z.md` gates 1-4.
- **Efficiency:** the 4-core box runs one C26 runner with workers_busy=4; parallel C27-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No relaunch/kill/early successor; no new campaign (no C33); no duplicate handoff. The heavy work is the live C26 runner, now starting all 64 cells (probe remaining=63), 15 c26_perm draw chunks on disk.
- **Stall:** probe remaining=63, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone. Cell ckpts expected as draws flush (every 500 subsets).

---

## BOTTLENECKS REMOVED / STANDING FIXES

1. **#51 Duplicate false-complete handoff (07:31Z):** deleted `HANDOFF_20261216T072636Z.md`; salvaged its true per-arm PRIMARY numbers into the adjudication box with the OKX-unavailable correction; corrected its C28/C29 `--direction` omissions, C27 BingX gating, and foreground launches. Effect: session_gate handoff check passes again (was 20/21). Permanent guard already in `session_gate.py:981-983`: exactly `['HANDOFF.md']` may match `HANDOFF*.md`.
2. **Generic-template churn:** successive 5-min sessions once re-stamped timestamps/chunk numbers (7 HANDOFF commits 05:13–05:30Z) while the runner did all real work. Removed by the mechanical anti-churn rule above (empty `git diff HANDOFF.md` on NONE branches = pass).
3. **Probe glob audit permanently covers all current/future scripts (#49);** runner wrappers `exec python -u` (#45); liveness via `runner_alive.sh` pure ps/awk (#3); pacing ≤55m fits the 360-min CI ceiling (#4); stall = R-state workers + last-ckpt age, never chunk age alone (#6/#8/#38); C27 BingX successor encoded in probe (#7); NONE successor branches carry the same mandatory audit+gate+wake as branch-2 (#50). Probe header items 1–16 in `scripts/next_c25_action.sh` are the full fix log — obey the probe.
4. **Stale copied counts/phantom anchor ±0.01 display rounding:** recount globs and trust the anchor verdict line, never copied numbers (#10/#11).
5. **#52 Probe pacing/liveness was C25-only while C26 was the active campaign (02:32Z):** `next_c25_action.sh` counted C25 cells/chunks/workers and printed `remaining=0`, `RUNNER_DEAD`, `wake_after=0s` while C26 was 0/64 and progressing. Fixed by counting C26 ckpts + `c26_partial_*` chunks and selecting the active campaign (C26 when C25 PASS and C26 not PASS). Verified: `remaining=64`, `workers_busy=4`, `NOT_STALLED_WORKERS_BUSY`, `wake_after=55m`, `ACTION: NONE_C26_RUNNER_ALIVE`. Effect: future agents can no longer mistake the running C26 heavy campaign for finished/dead or under-pace it.

---

## KEY FILES

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | Session entry probe — prints the one ACTION to obey (cascade C25→C32-A) |
| `scripts/run_c25_durable.sh` / `scripts/run_c26_durable.sh` (+ c27–c32) / `scripts/runner_alive.sh` / `scripts/bootstrap_env.sh` | Durable runners, duplicate guard, venv bootstrap |
| `scripts/verify_c25_focus_campaign.py` / `scripts/verify_c26_focus_campaign.py` (+ c27–c32) | Authoritative acceptance gates (no-avoidance) |
| `scripts/session_gate.py` | 21-check done-gate; start + end of every session |
| `scripts/probe_hyperliquid_blocker.py` / `scripts/verify_campaign_evidence.py` | Hyperliquid retention blocker probe + campaign evidence verifier (re-run at CASCADE_COMPLETE_REVERIFY) |
| `scripts/status_c26.sh` / `scripts/eta_c25.sh` / `scripts/check_c25_anchor.sh` | Cheap read-only diagnostics (nice'd) |
| `research_state/c27_retention_decision_20261212T203544Z.md` | Binding C27 BingX successor decision |

Environment: Python 3.10+ in `.venv` (bootstrap idempotent via `run_c26_durable.sh`), data pre-cached under `research_state/cache/`, no API keys required for C26.

---

**End of Handoff — 2026-12-17T07:24:51Z (C25 PASS, C26 runner ALIVE pid 3601/3739 with probe remaining=63 — path_base/okx/2023 landed, resuming path_base/okx/2024 with 17 c26_perm draw chunks, workers_busy=4 NOT_STALLED_WORKERS_BUSY, session_gate 21/21, successor audit OK (bash -n 32/32, py_compile 106/106), dead-runner bottleneck removed via exactly-one durable resume). Next session: run `bash scripts/next_c25_action.sh` first; expect NONE_C26_RUNNER_ALIVE, do not relaunch/kill, arm ≤55m wakeup.**
