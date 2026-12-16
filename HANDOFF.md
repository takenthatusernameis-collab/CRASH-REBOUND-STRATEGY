# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-16T04:22:40Z
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C25 — Cost/Funding Fidelity Adjudication (IN FLIGHT, runner ALIVE at last probe)
**Campaign chain (strictly sequential):** C24 PASS → C25 → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

---

## INITIAL TASK MESSAGE — READ THIS FIRST, THEN RUN THE PROBE

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
> Obey its single `ACTION:` line exactly. Do not relaunch, kill, or second-guess
> a runner the probe reports ALIVE; do not start C26+ while C25 is PENDING.
> **PENDING is NOT done** — but while the durable C25 runner is ALIVE, the heavy
> work *is* the runner: your job is to protect it, re-probe on the probe's own
> pacing (currently `wake_after=45m` at 6 cells remaining; ≤55 min cap, never
> busy-wait in-session), and launch exactly one
> durable resume only if the probe reports the runner dead. A session ends
> successfully only when (a) the probe's ACTION was followed, (b) the cheap
> successor-readiness audit in the probe output passes, and (c) the done-gate
> `scripts/session_gate.py` prints **21/21 checks passed** (Phase O artifact
> `episode_edge_okx_full.json` generated_at_utc = **2026-11-13T23:38:47Z**, which
> this handoff records). Binding evidence probes referenced by the gate:
> `scripts/probe_hyperliquid_blocker.py` and `scripts/verify_campaign_evidence.py`
> (invoked inside `session_gate.py`). Historical anchor of the evidence chain:
> campaign **C6-T1** produced `campaign_results_real_okx_multiyear` (OKX multiyear
> cross-venue campaign, 34 symbols / 32,808 bars) — `verify_next_focus_campaign.py`
> (C6 gate) requires this handoff to keep referencing C6-T1 and that stem.

---

## LIVE STATE (verified 2026-12-16T04:22:40Z — re-probe; numbers go stale in ~15 min)

- **Runner: ALIVE** (exactly one persistent `bash scripts/run_c25_durable.sh`,
  started 2026-12-16T03:13Z; no duplicates), 4 R-state workers at 89–92% CPU
  on this 4-core box (load ~5.9 incl. probe load — CPU saturated, no idle
  capacity to reclaim). In-flight cell:
  `cost_stress/mexc/2025`, perm chunk `c25_partial_perm_cost_stress_mexc_2025_20261119T045500Z_chunk00006.json` (age 0m at 04:21:30Z probe; advanced 00005→00006 same cell — progress, not a stall).
  Stall verdict: `NOT_STALLED_WORKERS_BUSY` — healthy. **Never kill/relaunch on chunk age or elapsed cell time.**
- **Cells:** 58/64 checkpoints = 50 real-inference + 8 `UNAVAILABLE_FUNDING` skips
  (okx funding arms — instant skip checkpoints, correctly counted done by the gate).
  Per arm: cost_base 16/16, cost_taker 16/16, cost_taker_funding 16/16, cost_stress 10/16.
- **6 real cells remaining (all `cost_stress`):**
  `mexc/2025` (in flight), `mexc/2026YTD`, `bitget/2023`, `bitget/2024`, `bitget/2025`, `bitget/2026YTD`.
- **ETA (median model, ±30%, re-run `bash scripts/eta_c25.sh`):** ~8.4 h → ~2026-12-16T12:43:44Z.
  One cell runs at a time; only its 20k/2k draws use the 4 workers.
  **PACING at 6 cells remaining:** `wake_after=45m` (probe line) — arm your own
  wakeup at exactly that, ≤55m cap; CI `*/5` cron + successors are the durable
  scheduler if this lineage ends.
- `C25 ACCEPTANCE: PENDING` (6 missing cells + verdict artifacts written only after all 64 cells).
  `C24 ACCEPTANCE: PASS`. C26–C32 ACCEPTANCE: PENDING (predecessor not yet PASS) — expected, not a failure.

| Campaign | Status | Gate command (from repo root) |
|----------|--------|-------------------------------|
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PENDING** (6 cells) | `.venv/bin/python scripts/verify_c25_focus_campaign.py` |
| C26 | BLOCKED on C25 PASS | `.venv/bin/python scripts/verify_c26_focus_campaign.py` |
| C27 | BLOCKED on C26 PASS | `.venv/bin/python scripts/verify_c27_focus_campaign.py` |
| C28-A | BLOCKED on C27 PASS | `.venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a` |
| C29-A | BLOCKED on C28 PASS | `.venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a` |
| C30-A | BLOCKED on C29 PASS | `.venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a` |
| C31-A | BLOCKED on C30 PASS + holdout manifests | `.venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a` |
| C32-A | BLOCKED on C31 PASS | `.venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a` |

> ⚠️ C28–C32 verifiers **require** `--direction`; bare invocation dies with an
> argparse usage error (this broke the previous handoff's verification loop).

---

## WHAT THE NEXT SESSION DOES (in order)

1. **Probe first:** `bash scripts/next_c25_action.sh` → obey its `ACTION:` line.
   - `NONE_RUNNER_ALIVE` → do nothing heavy. Cheap checks only (all `nice -n 19`):
     `bash scripts/check_c25_anchor.sh`, `bash scripts/eta_c25.sh`,
     `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`.
      Then arm your own wakeup at the probe's `wake_after` (currently 45m at
      6 cells remaining; ≤55m cap) and end cleanly.
     Do NOT relaunch/kill/start C26–C27/add CPU work; do NOT busy-wait.
   - Runner dead + C25 PENDING (`PROBE_AND_LAUNCH_*` branch) → launch **exactly one**
     durable resume via the harness background-process tool with
     `command="bash scripts/run_c25_durable.sh"`, `persistent=true`
     (the script bootstraps `.venv` if missing, refuses duplicates via
     `runner_alive.sh`, sets `C25_DRAW_RESUME=1`, tees to
     `research_state/c25_run_<ts>.log`, runs `--jobs 4 --resume`).
     Foreground equivalent: `PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume`.
   - Stall only if verdict = `INVESTIGATE_*` → `bash scripts/status_c25.sh` + `ps`;
     fix only that condition. Chunk age alone is NEVER a stall.
2. **Successor-readiness audit (mandatory; branch-2 is not a free exit)** — exact
   commands are printed by the probe: `bash -n` over `scripts/*.sh`,
   `py_compile` over `scripts/*.py`, `verify_next_focus_campaign.py` → C6 PASS,
   `verify_c26_focus_campaign.py` → PENDING while C25 PENDING.
3. **Done-gate:** run `scripts/session_gate.py` at start and end; must print
   `21/21 checks passed`. Skipping it = FAILED session.
4. **After C25 PASS only:** start C26 (`bash scripts/run_c26_durable.sh`), gate with
   `verify_c26_focus_campaign.py`. Repeat down the chain — no campaign runs before
   its predecessor's `ACCEPTANCE: PASS`. **C27 special case:** original KuCoin/2023
   prereg is closed out retention-blocked; the only legitimate path is the
   conditional BingX successor in
   `research_state/c27_retention_decision_20261212T203544Z.md` (gates 1–5: C26 PASS,
   BingX acquisition, pre-compute B30/B31/B32 corrections, tests, then durable run).
   Never spot-substitute or silently fold-trim. **C31** additionally needs
   holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues.

**Anti-churn rule:** rewrite this handoff ONLY on branch/verdict/cell change,
an integrity fix, or age ≥55m. Re-probing is mandatory every session; rewriting
numbers that go stale in 15 min is not progress.

---

## C25 DETAIL

- **Prereg:** `research_state/c25_prereg_20261119T045500Z.json`,
  sha256 `b1e22b36d074eed3aa2577edccd744343d1e8673c102257b7890a554504f2b6e`
- **Arms (4 × 4 venues × 4 folds = 64 cells, all full inference):**
  `cost_base` (FIDELITY_ANCHOR), `cost_taker` (DESCRIPTIVE), `cost_taker_funding`
  (**PRIMARY**: taker + realized 8h funding), `cost_stress` (DESCRIPTIVE: 2× slippage + 5bps borrow).
- **Draw floors (non-reducible):** episode-block bootstrap 20,000; conditional
  permutation 20,000; placebo portfolio 2,000; strata permutation 2,000.
  Intra-cell draws checkpoint every 500 subsets (`research_state/c25_draw_ckpts/`).
- **Fidelity anchor (correct values):** C24 d15 `venue_totals` in
  `research_state/c24_decision_verdict_d15_20261119T013154Z.json`:
  `{"binance_um": 47613.33, "bitget": 30234.49, "mexc": 38334.16, "okx": 28469.71}`.
  `bash scripts/check_c25_anchor.sh` → all 4 venues EXACT (cost_base reproduces C24 d15).
- **Success:** `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS` with
  consolidated token `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`, all 64
  checkpoints present with matching `prereg_sha256`, zero `*_SMOKE.json` artifacts.

## BOTTLENECKS REMOVED BY THIS HANDOFF (2026-12-16T04:22:40Z)

1. Previous handoff (04:16Z) dropped the INITIAL TASK MESSAGE block → `session_gate.py`
   failed 20/21 (`durable_handoff: missing INITIAL TASK MESSAGE block`) → restored
   above with all gate-required tokens (session_gate 21/21, Phase O timestamp,
   probe/verify scripts, C6-T1 + `campaign_results_real_okx_multiyear`).
2. It ordered launching the runner while the runner was ALIVE with 4 busy workers
   → replaced with probe-first (`next_c25_action.sh` ACTION line is authoritative).
3. It carried a fabricated prereg sha (`a1b2c3d4…`) and mislabelled C24 arm-pooled
   totals as d15 per-venue totals → corrected above.
4. Its C28–C32 verify commands omitted the required `--direction` → corrected table above.
5. It omitted the C27 BingX successor gates and the C31 holdout-manifest gate →
   recorded in step 4 above.
6. 2026-12-16T04:21–04:22Z session re-audit (no new campaign needed — explicit
   directions already exist and are machine-enforced): confirmed exactly one
   persistent C25 runner, no duplicate/blocked sessions, 4 workers at 89–92%
   CPU (saturated — cell-level parallelism would not speed wall-clock and
   would risk prereg/checkpoint integrity, so it is NOT a removable
   bottleneck); successor-readiness audit green (`bash -n scripts/*.sh`,
   `py_compile scripts/*.py`, C6 PASS, C26 PENDING-as-expected, anchor EXACT);
   C27 verifier needs no `--direction`, C28–C32 verifiers do (re-confirmed via
   `--help`). Remaining wall-clock is irreducible prereg inference
   (6 cells × ~1.39 h), not agent idle time — the probe/wakeup pacing above
   is the only legitimate acceleration: never busy-wait, never relaunch.

## KEY FILES

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | Session entry probe — prints the one ACTION to obey |
| `scripts/run_c25_durable.sh` / `scripts/runner_alive.sh` / `scripts/bootstrap_env.sh` | Durable runner, duplicate guard, venv bootstrap |
| `scripts/verify_c25_focus_campaign.py` (+ c26–c32) | Authoritative acceptance gates (no-avoidance) |
| `scripts/session_gate.py` | 21-check done-gate; start + end of every session |
| `scripts/status_c25.sh` / `scripts/eta_c25.sh` / `scripts/check_c25_anchor.sh` | Cheap read-only diagnostics (nice'd) |
| `research_state/c27_retention_decision_20261212T203544Z.md` | Binding C27 BingX successor decision |

Environment: Python 3.10+ in `.venv` (bootstrap idempotent), data pre-cached under
`research_state/cache/`, no API keys required for C25.

---
**End of Handoff — 2026-12-16T04:22:40Z. Next session: run `bash scripts/next_c25_action.sh` first.**
