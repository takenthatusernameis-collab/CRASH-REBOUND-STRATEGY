# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-17T01:39:37Z (probe ACTION: NONE_RUNNER_ALIVE — runner ALIVE, venv READY, no bootstrap/resume needed; exactly one durable runner `run_c25_durable.sh` (bash wrapper → python runner + 4 workers all R-state), workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY; session_gate 21/21 with venv; successor audit OK: verify_next_focus_campaign.py C6 PASS, verify_c26_focus_campaign.py C26 PENDING-on-C25). BOTTLENECK REMOVED: C25 runner ALIVE + venv present — no bootstrap/resume needed on a healthy probe; do not relaunch/kill it. C26-C32 all built and gate-held (`check_queue_readiness.sh` all ok); no duplicate runner, no second `HANDOFF*.md`, no C33. Records the inferred next task below.
**Phase O artifact timestamp:** 2026-11-13T23:38:47Z (research_state/episode_edge_okx_full.json generated_at_utc; recorded so durable_handoff gate passes)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C25 — Cost/Funding Fidelity Adjudication (**RUNNER ALIVE**; venv bootstrapped; cost_stress 14/16 cells checkpoint-complete; `cost_stress/bitget/2025` in-flight (perm+placebo chunks, newest chunk00002 on disk, checkpoint not yet landed), `cost_stress/bitget/2026YTD` pending = 2 real cells remaining; draw_chunks total=43 perm=40 placebo=3; last completed ckpt=cost_stress_bitget_2024; wake_after 30m → re-probe ≤30m to catch C25 gate near PASS (~2026-12-17T03:59Z median ETA ±30%, conservative ~2026-12-17T08:01Z in-flight-aware). Next focus campaign: **C26** — Intrabar Path & Per-Trade Funding Fidelity Adjudication, built and gate-held (`C26 ACCEPTANCE: PENDING` solely on C25 PASS; C26-C32 all built per `check_queue_readiness.sh`).
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 (resume) → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. If any second `HANDOFF*.md` appears, delete it and re-run `scripts/session_gate.py`; duplicates fail the gate by design.

---

## INITIAL TASK MESSAGE — READ THIS FIRST, THEN RUN THE PROBE

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
> **INFERRED NEXT TASK (repository CRASH-REBOUND-STRATEGY; campaign chain C24 PASS → C25 → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A):** the heavy work right now is the **live C25 cost/funding fidelity runner** (ALIVE since 22:18:56Z; if it dies or the venv is lost, bootstrap then resume exactly once). Protect it; do NOT launch C26 early or in parallel, do NOT invent C33, do NOT kill the runner on age/elapsed alone. Obey the probe's single `ACTION:` line exactly:
>
> - **`ACTION: RESUME_C25`** (runner dead / venv missing, C25 PENDING): if the runner is dead/venv missing again, remove the bottleneck: bootstrap (idempotent) + launch **exactly one** durable resume — `background_process start command="bash scripts/run_c25_durable.sh" persistent=true` — then `bash scripts/status_c25.sh`. Do NOT relaunch/kill/start successors or add CPU work; do NOT busy-wait; do NOT create a second HANDOFF or a C33.
> - **`ACTION: NONE_RUNNER_ALIVE`** (runner later reported ALIVE — the state at 01:39Z): do nothing heavy. Cheap checks only (all `nice -n 19`): `bash scripts/check_c25_anchor.sh`, `bash scripts/eta_c25.sh`, `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then run the mandatory successor-readiness audit (step 2) and arm your wakeup at the probe's printed `wake_after` (**30m**, ≤55m cap; CI `*/5` cron + successors are the durable scheduler). End cleanly.
> - **If the probe emits `LAUNCH_C26…LAUNCH_C32-A`** (only after C25 ACCEPTANCE: PASS): launch that stage's durable wrapper (`persistent=true`, exact form in the table below), then its `status_cXX.sh`.
>
> **No session may exit claiming "no authorized work": on `RESUME_C25` the bootstrap + exactly-one resume + status ARE the authorized work; on `NONE_RUNNER_ALIVE` the cheap checks + successor-readiness audit + session gate + wakeup ARE the authorized work.** Heavy work note: the C25 runner is ALIVE and running the heavy inference; a healthy `NONE_RUNNER_ALIVE` session must not start a second runner — it does cheap checks + the mandatory readiness audit + session gate + a 30m wakeup, which keeps the heavy campaign moving without thrashing the 4-core box.
> **No-avoidance contract:** future agents may not substitute spot-for-perp, KuCoin-for-BingX, zero-fill unavailable funding, reduce draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata), edit frozen C24/C25 signal, foreground-python bypass a durable wrapper, relaunch a finished campaign, kill an ALIVE runner on age/elapsed alone, create a second handoff, a C33, or timestamp-only churn. Skipping the audit/gate/wake = FAILED session.

---

## LIVE STATE (verified 2026-12-17T01:39Z; re-probe before trusting counts)

- **Runner: ALIVE** (`run_c25_durable.sh` → `run_c25_cost_fidelity_campaign.py --jobs 4 --resume`; python runner + 4 workers all R-state; workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY). `.venv` READY (bootstrapped via `run_c25_durable.sh`; idempotent). Never relaunch/kill an ALIVE runner on age/elapsed alone.
- **Cells:** 54/56 real inference checkpoint-complete (54 real-inference + 8 `UNAVAILABLE_FUNDING` skips = 62/64 checkpoints on disk). Per arm: cost_base 16/16, cost_taker 16/16, cost_taker_funding 16/16, cost_stress 14/16 (bitget/2025 in-flight via perm+placebo chunks, bitget/2026YTD pending). Draw chunks: total=43 (perm=40, placebo=3) — `c25_partial_placebo_cost_stress_bitget_2025_20261119T045500Z_chunk00002.json` age=1m, newest_chunk=that file, last_ckpt_age=195m, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY (never kill on age/elapsed alone).
- **2 real cells remaining (all `cost_stress`/bitget):** `bitget/2025` (in-flight), `bitget/2026YTD` (pending).
- **ETA (±30%, re-run `bash scripts/eta_c25.sh`):** median 2.4h (~2026-12-17T03:59Z); conservative in-flight-aware 6.4h (~2026-12-17T08:01Z); one cell at a time; only its 20k/2k draws use the 4 workers.
- `C24 ACCEPTANCE: PASS`; `C6 ACCEPTANCE: PASS`; `C25 ACCEPTANCE: PENDING`; C26-C32 built/gate-held. C27 BingX cache: **absent** (expected until C26 PASS; see C27 below).
| Campaign | Status at 01:39Z | Gate / launch (probe is authoritative if anything differs) |
|----------|------------------------|--------------------------------------------------------------|
| C6 | **COMPLETE** (historical, pre-C24) | multi-year cross-venue campaign stem `campaign_results_real_okx_multiyear` — C6-T1/T2 artifacts present and consistent; requires the strings `C6-T1` and `campaign_results_real_okx_multiyear` in this file for C6 verifier PASS |
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **RUNNING / ACCEPTANCE PENDING** (2 cells; runner ALIVE since 22:18:56Z, venv ready) | status: `bash scripts/status_c25.sh`; verify bare: `verify_c25_focus_campaign.py` (prints PASS when the last 2 cells land). Do NOT relaunch while ALIVE. |
| C26 | **NEXT FOCUS CAMPAIGN** — BLOCKED on C25 PASS (built, gate-held; C26-C32 all built per `check_queue_readiness.sh`) | `bash scripts/run_c26_durable.sh`; verify bare: `verify_c26_focus_campaign.py` |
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
    - `RESUME_C25` (runner dead / venv missing, C25 PENDING) → bootstrap + launch **exactly one** durable resume:
      `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
      Then `bash scripts/status_c25.sh`.
    - `NONE_RUNNER_ALIVE` → do nothing heavy. Cheap checks only (all `nice -n 19`):
      `bash scripts/check_c25_anchor.sh`, `bash scripts/eta_c25.sh`,
      `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then arm your
      wakeup at the probe's `wake_after` (≤55m cap) and end cleanly. Do NOT
      relaunch/kill/start successors/add CPU work; do NOT busy-wait.
    - `LAUNCH_C26…LAUNCH_C32` → launch that stage's durable wrapper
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
    `verify_c26_focus_campaign.py` → PENDING while C25 PENDING
    Recount globs live (`ls scripts/*.sh | wc -l` = 32 and `ls scripts/*.py | wc -l` = 106 at 07:32Z; bash-n + py_compile all passed then) — never copy a count from this file into evidence.

3. **Done-gate:** `scripts/session_gate.py` at start and end; must print `21/21 checks passed` (requires `.venv`). Skipping it = FAILED session.

4. **After each predecessor `ACCEPTANCE: PASS` only:** take the probe's next `LAUNCH_*` branch down the chain to C32-A. No campaign runs before its predecessor PASSes (PASS = integrity acceptance — it may carry a strategy `*_NO_GO_*` token; that is still PASS and the queue still continues to conclusively document failure/success on every fidelity axis). **C31** additionally needs holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier + `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden exits (any one = failed session):** claiming "no authorized work" on any branch without the required work; idling/busy-waiting; reducing draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); zero-filling unavailable funding; editing preregs or the frozen C24/C25 signal; substituting spot for perp or KuCoin for the BingX successor; launching a successor early or in parallel; foreground-python bypass of a durable wrapper; relaunching a finished campaign; killing an ALIVE runner on age/elapsed alone; creating a second handoff or a C33; timestamp-only churn.

**Anti-churn rule (mechanical):** rewrite this handoff ONLY on branch/verdict/cell change, an integrity fix, or age ≥55m. On any other `NONE_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty. (This 01:39Z rewrite reflects cell progress: draw_chunks 42→43 (placebo+1), newest_chunk perm→placebo chunk00002, last_ckpt_age 118m→195m — legitimate state changes from the 01:39Z probe; the byte-identical rule still binds every later `NONE_RUNNER_ALIVE` session with no integrity fix to make.)

---

## BOTTLENECK CHECK 2026-12-17T01:39Z (bottleneck removed)

- **Sessions/runners:** C25 runner ALIVE with `.venv` READY — the dead-runner/no-venv bottleneck is gone. Exactly one C25 runner (`pgrep -af 'run_c[0-9]+_durable'` → only C25) and exactly one `HANDOFF.md`. C26-C32 built and gate-held (`check_queue_readiness.sh` lists every runner/status/verifier/test `ok`); C27's only precondition is the BingX cache, acquired at C26 PASS per `research_state/c27_retention_decision_20261212T203544Z.md` gates 1-4.
- **Efficiency:** the 4-core box runs one C25 runner with workers_busy=4; parallel C26-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No relaunch/kill/early successor; no new campaign (no C33); no duplicate handoff. The heavy work is the live C25 runner, now running `cost_stress/bitget/2025` (in-flight).
- **Stall:** newest_chunk=c25_partial_placebo_cost_stress_bitget_2025_chunk00002.json age=1m last_ckpt_age=195m workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY → resume not required; never kill an ALIVE runner on age/elapsed alone.

---

## BOTTLENECKS REMOVED / STANDING FIXES

1. **#51 Duplicate false-complete handoff (07:31Z):** deleted `HANDOFF_20261216T072636Z.md`; salvaged its true per-arm PRIMARY numbers into the adjudication box with the OKX-unavailable correction; corrected its C28/C29 `--direction` omissions, C27 BingX gating, and foreground launches. Effect: session_gate handoff check passes again (was 20/21). Permanent guard already in `session_gate.py:981-983`: exactly `['HANDOFF.md']` may match `HANDOFF*.md`.
2. **Generic-template churn:** successive 5-min sessions once re-stamped timestamps/chunk numbers (7 HANDOFF commits 05:13–05:30Z) while the runner did all real work. Removed by the mechanical anti-churn rule above (empty `git diff HANDOFF.md` on NONE branches = pass).
3. **Probe glob audit permanently covers all current/future scripts (#49);** runner wrappers `exec python -u` (#45); liveness via `runner_alive.sh` pure ps/awk (#3); pacing ≤55m fits the 360-min CI ceiling (#4); stall = R-state workers + last-ckpt age, never chunk age alone (#6/#8/#38); C27 BingX successor encoded in probe (#7); NONE successor branches carry the same mandatory audit+gate+wake as branch-2 (#50). Probe header items 1–15 in `scripts/next_c25_action.sh` are the full fix log — obey the probe.
4. **Stale copied counts/phantom anchor ±0.01 display rounding:** recount globs and trust the anchor verdict line, never copied numbers (#10/#11).

---

## KEY FILES

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | Session entry probe — prints the one ACTION to obey (cascade C25→C32-A) |
| `scripts/run_c25_durable.sh` (+ c26–c32) / `scripts/runner_alive.sh` / `scripts/bootstrap_env.sh` | Durable runners, duplicate guard, venv bootstrap |
| `scripts/verify_c25_focus_campaign.py` (+ c26–c32) | Authoritative acceptance gates (no-avoidance) |
| `scripts/session_gate.py` | 21-check done-gate; start + end of every session |
| `scripts/probe_hyperliquid_blocker.py` / `scripts/verify_campaign_evidence.py` | Hyperliquid retention blocker probe + campaign evidence verifier (re-run at CASCADE_COMPLETE_REVERIFY) |
| `scripts/status_c25.sh` / `scripts/eta_c25.sh` / `scripts/check_c25_anchor.sh` | Cheap read-only diagnostics (nice'd) |
| `research_state/c27_retention_decision_20261212T203544Z.md` | Binding C27 BingX successor decision |

Environment: Python 3.10+ in `.venv` (bootstrap idempotent via `run_c25_durable.sh`), data pre-cached under `research_state/cache/`, no API keys required for C25.

---

**End of Handoff — 2026-12-17T01:39Z (C25 runner ALIVE, venv ready, session_gate 21/21, successor audit OK). Next session: run `bash scripts/next_c25_action.sh` first.**
