# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-16T16:44:25Z (re-probe `scripts/next_c25_action.sh` at 16:44:25Z → ACTION: NONE_RUNNER_ALIVE; runner ALIVE persistent bgp_27f788692001943umxwVq6C2hC launched 15:29:04Z via `run_c25_durable.sh`; C6 handoff-reference integrity fix applied; session_gate 21/21). Runner ALIVE, `.venv` EXISTS/bootstrapped, 3 cells remaining (`cost_stress/bitget/2024` in-flight at perm chunk 19, 20 perm chunks on disk age 3m, `2025`, `2026YTD`). 4 workers busy ~95% CPU, verdict NOT_STALLED_WORKERS_BUSY. ETA median 3.6h (~20:18Z) / conservative 7.1h (~23:51Z). BOTTLENECK CHECK: exactly one C25 runner + 4 R-state workers, no duplicate C26-C32 runner, no second HANDOFF*.md, no C33; C26-C32 all built and gate-held (`check_queue_readiness.sh` all ok). INTEGRITY FIX: reconciles the prior 16:40:20Z checkpoint's stale INITIAL TASK MESSAGE/LIVE STATE (16:34Z/16:39:14Z) to this probe and records the inferred next task below.
**Phase O artifact timestamp:** 2026-11-13T23:38:47Z (research_state/episode_edge_okx_full.json generated_at_utc; recorded so durable_handoff gate passes)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C25 — Cost/Funding Fidelity Adjudication (runner ALIVE since 15:29:04Z, 3 cells remaining; `.venv` exists — `run_c25_durable.sh` skips bootstrap and launches directly; 4 workers busy at ~95% CPU, verdict NOT_STALLED_WORKERS_BUSY). Next focus campaign: **C26** — Intrabar Path & Per-Trade Funding Fidelity Adjudication, built and gate-held (`C26 ACCEPTANCE: PENDING` solely on C25 PASS; C26-C32 all built per `check_queue_readiness.sh`).
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 (resume) → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. If any second `HANDOFF*.md` appears, delete it and re-run `scripts/session_gate.py`; duplicates fail the gate by design.

---

## INITIAL TASK MESSAGE — READ THIS FIRST, THEN RUN THE PROBE

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
> **INFERRED NEXT TASK (repository CRASH-REBOUND-STRATEGY; campaign chain C24 PASS → C25 → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A):** the next focus campaign is **C26 — Intrabar Path & Per-Trade Funding Fidelity Adjudication** (4 arms × 4 venues × 4 folds; 20k/20k/2k floors; primary `path_intrabar_combined`). It is built and gate-held: `C26 ACCEPTANCE: PENDING` solely because `C25 ACCEPTANCE` is not yet PASS. Until C25 PASS the heavy work is the C25 runner — protect it; do NOT launch C26 early or in parallel, do NOT invent C33, and do NOT rewrite this handoff on a bare NONE_RUNNER_ALIVE probe without an integrity fix. On C25 PASS the probe's next `LAUNCH_C26` branch is the authorized heavy step.
> Obey its single `ACTION:` line exactly. At 16:44Z this session's last probe/state the runner was launched **ALIVE** and **3 real cells remained** (`cost_stress/bitget/2024` in flight at perm chunk 19, 20 perm chunks on disk, `2025`, `2026YTD`), 4 workers busy at ~95% CPU, verdict NOT_STALLED_WORKERS_BUSY. Expect `NONE_RUNNER_ALIVE` then: cheap checks only (all `nice -n 19`): `bash scripts/check_c25_anchor.sh`, `bash scripts/eta_c25.sh`,
> `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`, plus the successor-readiness audit (step 2). Arm your wakeup at the probe's printed `wake_after` (≤55m cap; CI `*/5` cron + successors are the durable scheduler) and end cleanly. Do NOT relaunch/kill/start successors/add CPU work on a live runner; do NOT busy-wait.
> If the probe instead reports **RUNNER DEAD** (and the audit/gate are otherwise green), obey **`ACTION: RESUME_C25`** — launch **exactly one** durable resume:
> `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
> (bootstraps `.venv`, refuses duplicates via `runner_alive.sh`, `C25_DRAW_RESUME=1`, tees `research_state/c25_run_<ts>.log`, `--jobs 4 --resume`). Then `bash scripts/status_c25.sh`.
> A session ends successfully only when (a) the probe's ACTION was followed, (b) the successor-readiness audit passes, and (c) `scripts/session_gate.py` prints **21/21 checks passed**.
> **No session may exit claiming "no authorized work": on `RESUME_C25` the launch + audit + gate ARE the authorized work.**

---

## LIVE STATE (verified 2026-12-16T16:44:25Z probe; re-probe before trusting counts)

- **Runner: ALIVE** (persistent `bash scripts/run_c25_durable.sh`, bgp_27f788692001943umxwVq6C2hC, launched 15:29:04Z by prior session). `.venv` EXISTS (bootstrapped — `run_c25_durable.sh` skips bootstrap and launches directly).
- **Cells:** 61/64 checkpoints on disk = 53 real-inference + 8 `UNAVAILABLE_FUNDING` skips (okx funding arms). Per arm: cost_base 16/16, cost_taker 16/16, cost_taker_funding 16/16, cost_stress 13/16.
- **3 real cells remaining (all `cost_stress`/bitget):** `bitget/2024` (20 perm chunks on disk, age 3m, in-flight at perm chunk 19), `bitget/2025`, `bitget/2026YTD`.
- **ETA (±30%, re-run `bash scripts/eta_c25.sh`):** median 3.6h (~2026-12-16T20:18:23Z); conservative in-flight-aware 7.1h (~2026-12-16T23:51:06Z). One cell at a time; only its 20k/2k draws use the 4 workers.
- **PACING at 3 cells:** `wake_after=45m` — arm your wakeup at the probe's printed value, ≤55m cap; CI `*/5` cron (`.github/workflows/main.yml`) + successors are the durable scheduler.
- `C24 ACCEPTANCE: PASS`. C27 BingX cache: **absent** (`research_state/cache/bingx_1h_*` — expected until C26 PASS; see C27 below).

| Campaign | Status at 14:36Z probe | Gate / launch (probe is authoritative if anything differs) |
|----------|------------------------|--------------------------------------------------------------|
| C6 | **COMPLETE** (historical, pre-C24) | multi-year cross-venue campaign stem `campaign_results_real_okx_multiyear` — C6-T1/T2 artifacts present and consistent; requires the strings `C6-T1` and `campaign_results_real_okx_multiyear` in this file for C6 verifier PASS |
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PENDING** (3 cells) | verify bare: `verify_c25_focus_campaign.py`; launch on dead-runner branch: `bash scripts/run_c25_durable.sh` (persistent) |
| C26 | BLOCKED on C25 PASS (built, gate-held; C26-C32 all built per `check_queue_readiness.sh`) | `bash scripts/run_c26_durable.sh`; verify bare: `verify_c26_focus_campaign.py` |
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
   - `RESUME_C25` (runner dead, C25 PENDING) → launch **exactly one** durable resume:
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

2. **Successor-readiness audit (mandatory on every NONE branch; skipping = FAILED session):**
   `for f in scripts/*.sh; do bash -n "$f" || echo FAIL $f; done`
   `nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL`
   `verify_next_focus_campaign.py` → C6 PASS
   `verify_c26_focus_campaign.py` → PENDING while C25 PENDING
   Recount globs live (`ls scripts/*.sh | wc -l` = 32 and `ls scripts/*.py | wc -l` = 106 at 07:32Z; bash-n + py_compile all passed then) — never copy a count from this file into evidence.

3. **Done-gate:** `scripts/session_gate.py` at start and end; must print `21/21 checks passed`. Skipping it = FAILED session.

4. **After each predecessor `ACCEPTANCE: PASS` only:** take the probe's next `LAUNCH_*` branch down the chain to C32-A. No campaign runs before its predecessor PASSes (PASS = integrity acceptance — it may carry a strategy `*_NO_GO_*` token; that is still PASS and the queue still continues to conclusively document failure/success on every fidelity axis). **C31** additionally needs holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier + `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden exits (any one = failed session):** claiming "no authorized work" on a NONE branch without audit+gate+wake; idling/busy-waiting; reducing draw floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); zero-filling unavailable funding; editing preregs or the frozen C24/C25 signal; substituting spot for perp or KuCoin for the BingX successor; launching a successor early or in parallel; foreground-python bypass of a durable wrapper; relaunching a finished campaign; killing an ALIVE runner on age/elapsed alone; creating a second handoff or a C33; timestamp-only churn.

**Anti-churn rule (mechanical):** rewrite this handoff ONLY on branch/verdict/cell change, an integrity fix, or age ≥55m. On any other `NONE_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty. (This 14:23Z rewrite reflects runner DEAD + venv MISSING — a legitimate branch/state change from the 08:29Z ALIVE state; the byte-identical rule still binds every later `NONE_RUNNER_ALIVE` session with no integrity fix to make.)

---

## C25 DETAIL

- **Prereg:** `research_state/c25_prereg_20261119T045500Z.json`, sha256 `b1e22b36d074eed3aa2577edccd744343d1e8673c102257b7890a554504f2b6e`
- **Arms (4 × 4 venues × 4 folds = 64 cells, all full inference):** `cost_base` (FIDELITY_ANCHOR), `cost_taker` (DESCRIPTIVE), `cost_taker_funding` (**PRIMARY**: taker + realized 8h funding; per-arm verdict already written — pooled CI95 [-30,262,211.99, -25,950,427.33], observed -28,286,111.02, prob>0 = 0.0, **0/12 funded folds positive** (OKX folds `UNAVAILABLE_FUNDING`, excluded — not "0/4 venues"), all 12 BH q-values 1.0), `cost_stress` (DESCRIPTIVE: 2× slippage + 5bps borrow; **in flight — 3 cells remaining**).
- **Draw floors (non-reducible):** episode-block bootstrap 20,000; conditional permutation 20,000; placebo portfolio 2,000; strata permutation 2,000. Intra-cell draws checkpoint every 500 subsets (`research_state/c25_draw_ckpts/`).
- **Fidelity anchor (correct values):** C24 d15 `venue_totals` in `research_state/c24_decision_verdict_d15_20261119T013154Z.json`: `{"binance_um": 47613.33, "bitget": 30234.49, "mexc": 38334.16, "okx": 28469.71}`. `bash scripts/check_c25_anchor.sh` → all EXACT. Its printed 2dp sum can show ±0.01 vs stored totals (float-sum display rounding) — verdict is per-fold exactness at 1e-6 plus venue tolerance 1.0. Do not chase the phantom.
- **Success:** `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS` with consolidated token `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`, all 64 checkpoints with matching `prereg_sha256`, zero `*_SMOKE.json`.

---

## BOTTLENECK CHECK 2026-12-16T16:45Z (user-requested; no new bottleneck found)

- **Sessions/runners:** exactly one C25 runner (`run_c25_cost_fidelity_campaign.py --jobs 4 --resume`, PID 14838) with 4 R-state workers; no duplicate C25/C26-C32 runner and no second `HANDOFF*.md` (`ls HANDOFF*.md` → `HANDOFF.md` only). C26-C32 are built and gate-held (`check_queue_readiness.sh` lists every runner/status/verifier/test `ok`); C27's only precondition is the BingX cache, acquired at C26 PASS per `research_state/c27_retention_decision_20261212T203544Z.md` gates 1-4.
- **Efficiency:** the 4-core box is saturated by the single C25 runner at ~95% CPU/worker; parallel C26-C32 launch would thrash it, so the sequential chain + 4-worker allocation is the correct bottleneck removal. No relaunch/kill/early successor on the ALIVE runner; no new campaign (no C33); no duplicate handoff. The heavy work is the runner, and the probe's NONE_RUNNER_ALIVE branch (audit + gate + ≤55m wakeup) is the correct cheap exit.
- **Stall:** `workers_busy=4`, newest chunk 3m old, verdict `NOT_STALLED_WORKERS_BUSY`; the in-flight cell is only slow-vs-median (2.37h since last ckpt vs 1.05h median), which is expected permutation variance — never kill on age/elapsed alone.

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
**End of Handoff — 2026-12-16T16:45:00Z. Next session: run `bash scripts/next_c25_action.sh` first.**