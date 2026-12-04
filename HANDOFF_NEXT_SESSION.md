# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-04T11:26:19Z
**Session Context:** Project state audit for next agentic work session

---

## EXECUTIVE SUMMARY: THE BOTTLENECK IS C25

The sequential adjudication chain is **C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31+**.
**C24 ACCEPTANCE: PASS** (consolidated = `C24_REOPENS_C1_C23`).
**C25 ACCEPTANCE: PENDING** — 16 cells missing + no consolidated verdict.
**C26–C31:** Only pre-regs exist; **ALL BLOCKED** on C25 completion.

> **No-avoidance rule:** PENDING means this session MUST execute the missing C25 heavy battery until `C25 ACCEPTANCE: PASS`. No session may idle, declare "no authorized work", substitute a frozen-signal parameter search, reduce draw floors (20k/20k/2k/2k), or relaunch a finished campaign.

---

## C25 STATE — WHAT IS MISSING

| Arm | Role | Expected Cells (4 venues × 4 folds) | Present | Missing |
|-----|------|--------------------------------------|---------|---------|
| `cost_base` | FIDELITY_ANCHOR | 16 | 16 ✓ | 0 |
| `cost_taker` | DESCRIPTIVE | 16 | 16 ✓ | 0 |
| **`cost_taker_funding`** | **PRIMARY** | 16 | **8** | **8** ← BLOCKS CONSOLIDATED VERDICT |
| `cost_stress` | DESCRIPTIVE | 16 | 8 (binance_um, okx) | **8** (bitget, mexc) |

**Missing `cost_taker_funding` (PRIMARY) cells:**
- binance_um: 2024, 2025, 2026YTD (3)
- bitget: 2025, 2026YTD (2)
- mexc: 2024, 2025, 2026YTD (3)
- okx: 0 (all 4 folds done)

**Missing `cost_stress` cells:**
- bitget: 2023, 2024, 2025, 2026YTD (4)
- mexc: 2023, 2024, 2025, 2026YTD (4)

**Missing artifact:** `c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json` (written only after all 64 cells complete).

---

## IMMEDIATE ACTION REQUIRED

**Run the canonical C25 durable runner to completion:**

```bash
# From repo root (/home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY)
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

This wrapper:
- Refuses duplicate runners
- Bootstraps `.venv` if missing (first session of a job)
- Sets draw resumability (`C25_DRAW_RESUME=1`, `C25_DRAW_CHUNK=500`) so intra-cell permutation/placebo draws checkpoint every 500 subsets and resume bit-identically after environment loss (~5 min max loss vs ~3.2 h full cell restart)
- Tees output to `research_state/c25_run_<TS>.log`

**After the runner exits (all 16 missing cells + consolidated verdict written):**

```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
# MUST print: C25 ACCEPTANCE: PASS
```

Only then is the C25 gate cleared and C26 unblocked.

---

## SEQUENTIAL UNBLOCKING PLAN (NO SHORTCUTS)

Once `C25 ACCEPTANCE: PASS` lands, the chain proceeds **strictly in order**:

| Step | Campaign | Prereg Exists | Runner | Verifier | Gate Artifact |
|------|----------|---------------|--------|----------|---------------|
| 1 | **C25** | ✓ | `run_c25_cost_fidelity_campaign.py --jobs 4 --resume` | `verify_c25_focus_campaign.py` | `c25_decision_verdict_CONSOLIDATED_*.json` |
| 2 | C26 | ✓ | `run_c26_path_fidelity_campaign.py` | `verify_c26_focus_campaign.py` | `c26_decision_verdict_CONSOLIDATED_*.json` |
| 3 | C27 | ✓ | `run_c27_campaign.py` | `verify_c27_focus_campaign.py` | `c27_decision_verdict_CONSOLIDATED_*.json` |
| 4 | C28 | ✓ | `run_c28_campaign.py` | `verify_c28_focus_campaign.py` | `c28_decision_verdict_CONSOLIDATED_*.json` |
| 5 | C29 | ✓ | `run_c29_campaign.py` | `verify_c29_focus_campaign.py` | `c29_decision_verdict_CONSOLIDATED_*.json` |
| 6 | C30 | ✓ | `run_c30_campaign.py` | `verify_c30_focus_campaign.py` | `c30_decision_verdict_CONSOLIDATED_*.json` |
| 7 | C31 | ✓ | `run_c31_campaign.py --direction c31-a` | `verify_c31_focus_campaign.py --direction c31-a` | `c31_decision_verdict_CONSOLIDATED_*.json` |

**Each step is blocked on the prior step's ACCEPTANCE: PASS.** The verifier for step N+1 will refuse to run (exit with PENDING) until step N's consolidated verdict exists. This is enforced in code — see `verify_c31_focus_campaign.py:110-113`, `verify_c30_focus_campaign.py`, etc.

---

## C31 SPECIFICS — THE FORWARD-TIME HOLDOUT FRONTIER

C31-A (`strict_temporal_oos_holdout`) is the **mandatory same-session successor on C30 PASS**. It scores the **newest never-scored real data window (2026-09-29 → 2026-11-21)** — data no C1-C30 cell has ever touched.

**C31 additional gate (enforced in runner + verifier):**
- Per-venue archive manifest `research_state/cache/<venue>_1h_multiyear_20260929_20261121` **must exist** before any `holdout_primary` cell infers.
- Absent manifest → cell recorded `holdout_manifest_missing` (no synthetic data, no same-data rerun).
- Fidelity-anchor arm (`holdout_base`) must reproduce C30 primary-arm `venue_totals` within ±1.0 (`HOLDOUT_ANCHOR_REPRODUCED`).

Acquire the four manifests **before** launching C31:
```bash
# Example (run acquire_exchange_archive.py for each venue for the holdout window)
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue okx --start 2026-09-29 --end 2026-11-21
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue binance_um --start 2026-09-29 --end 2026-11-21
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue mexc --start 2026-09-29 --end 2026-11-21
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue bitget --start 2026-09-29 --end 2026-11-21
```

---

## GUARDRAILS — WHAT FUTURE AGENTS MUST NOT DO

| Forbidden | Why |
|-----------|-----|
| Idle / declare "no authorized work" | Handoff no-avoidance rule; heavy queue never terminates |
| Reduce draw floors (20k/20k/2k/2k) | Draw floors are evidence thresholds; below = UNDERPOWERED |
| Re-run a closed campaign (C24, C25 after PASS) | Artifacts are immutable; same-data rerun invalidates pre-reg |
| Change frozen signal path / liquidation distance / cost model | Drift-checked; any deviation = INVALID artifact |
| Zero-fill missing funding (OKX = UNAVAILABLE_FUNDING) | Honest funding model; record unavailability, never proxy |
| Relabel cross-venue results as Hyperliquid-native | `is_hyperliquid_venue_data=false` hard-coded in all artifacts |
| Launch C(N+1) before C(N) ACCEPTANCE: PASS | Sequential adjudication chain enforced in verifiers |

---

## QUICK STATUS CHECK COMMANDS

```bash
# C24 (should be PASS)
PYTHONPATH=. .venv/bin/python scripts/verify_c24_focus_campaign.py

# C25 (currently PENDING — run until PASS)
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py

# C26-C31 (will be PENDING until prior gate passes)
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a

# Check for background runners
background_process list
```

---

## IF SESSION BOUNDARIES INTERRUPT C25

The durable wrapper (`run_c25_durable.sh`) launched with `persistent=True` survives session/turn boundaries. If the runner is still alive when you resume:

```bash
background_process list
# If runner shows RUNNING, do NOT start another — it will resume --resume automatically
background_process logs <c25_runner_id>  # tail progress
```

If the runner died (OOM, preemption, etc.), relaunch the same durable command — `--resume` picks up from existing checkpoints.

---

## END STATE FOR THIS HANDOFF

**Next agent's first command must be:**

```bash
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

Then monitor until `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS`. Only then proceed to C26.

**No other work is authorized until C25 PASS.** This is the bottleneck. Clear it.