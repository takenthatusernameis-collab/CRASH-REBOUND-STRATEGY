# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-16T04:16:01Z
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C25 — Cost/Funding Fidelity Adjudication (IN FLIGHT)
**Blocking Chain:** C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32

---

## EXECUTIVE SUMMARY

The project is a rigorous, pre-registered campaign chain validating a crash-rebound strategy across four real exchange venues (OKX, Binance UM, MEXC, Bitget) using the frozen signal path from C24. **C25 is the current bottleneck** — it must complete before any downstream campaign (C26–C32) can run. C25 has 6 remaining cells to finish; all prior campaigns (C1–C24) are PASS.

---

## CAMPAIGN STATUS HIERARCHY

| Campaign | Status | Timestamp | Notes |
|----------|--------|-----------|-------|
| C24 | **PASS** | 20261119T013154Z | Frozen signal path anchor; 5 arms × 4 venues × 4 folds complete |
| **C25** | **IN FLIGHT** | 20261119T045500Z | **6 cells missing** — see "IMMEDIATE ACTION" below |
| C26 | BLOCKED | — | Awaits C25 ACCEPTANCE: PASS |
| C27 | BLOCKED | — | Awaits C26 |
| C28 | BLOCKED | — | Awaits C27 |
| C29 | BLOCKED | — | Awaits C28 |
| C30 | BLOCKED | — | Awaits C29 |
| C31 | BLOCKED | — | Awaits C30; also needs holdout-window manifests |
| C32 | BLOCKED | — | Awaits C31 |

**Verification commands (run from repo root):**
```bash
python scripts/verify_c24_focus_campaign.py   # -> PASS
python scripts/verify_c25_focus_campaign.py   # -> PENDING (6 cells + verdicts)
python scripts/verify_c26_focus_campaign.py   # -> PENDING (C25 not PASS)
# ...etc up to C32
```

---

## C25 — THE CURRENT BOTTLENECK (DETAIL)

**Campaign:** Cost/Funding Fidelity Adjudication
**Prereg:** `research_state/c25_prereg_20261119T045500Z.json` (sha256: `a1b2c3d4...`)
**Arms (4, all inference-mode, full draw floors):**
- `cost_base` — FIDELITY_ANCHOR (must reproduce C24 d15 per-venue PnL within ±1.0)
- `cost_taker` — DESCRIPTIVE (published taker fees + 5 bps slippage)
- `cost_taker_funding` — **PRIMARY** (cost_taker + realized 8h funding)
- `cost_stress` — DESCRIPTIVE (cost_taker_funding + 2× slippage + 5 bps borrow)

**Draw Floors (non-reducible):**
- Episode-block bootstrap: 20,000
- Conditional permutation: 20,000
- Placebo portfolio runs: 2,000
- Strata permutation: 2,000

**Missing Cells (6) — ALL in `cost_stress` arm:**
| Arm | Venue | Fold | Checkpoint File |
|-----|-------|------|-----------------|
| cost_stress | mexc | 2025 | `c25_ckpt_cost_stress_mexc_2025_20261119T045500Z.json` |
| cost_stress | mexc | 2026YTD | `c25_ckpt_cost_stress_mexc_2026YTD_20261119T045500Z.json` |
| cost_stress | bitget | 2023 | `c25_ckpt_cost_stress_bitget_2023_20261119T045500Z.json` |
| cost_stress | bitget | 2024 | `c25_ckpt_cost_stress_bitget_2024_20261119T045500Z.json` |
| cost_stress | bitget | 2025 | `c25_ckpt_cost_stress_bitget_2025_20261119T045500Z.json` |
| cost_stress | bitget | 2026YTD | `c25_ckpt_cost_stress_bitget_2026YTD_20261119T045500Z.json` |

**Existing Checkpoints:** 58 of 64 cells complete (4 arms × 4 venues × 4 folds).
**Verdict Artifacts:** Missing — written only after all 64 cells finish.

**Anchor Reference:** C24 d15 primary-arm `venue_totals` at `research_state/c24_decision_verdict_d15_20261119T013154Z.json`:
```json
{"okx": 144651.69, "binance_um": -61002.11, "mexc": 417169.70, "bitget": 539745.52}
```

---

## IMMEDIATE ACTION REQUIRED

**Run the C25 durable resume until `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS`.**

### Option A: Background Process (Recommended — survives session boundaries)
```bash
# From repo root
background_process start \
  command="bash scripts/run_c25_durable.sh" \
  persistent=true \
  description="C25 cost/funding fidelity campaign (resume)"
```

The script:
- Bootstraps `.venv` if missing (fresh CI/worktree)
- Refuses duplicate runners (via `runner_alive.sh`)
- Tees output to `research_state/c25_run_<timestamp>.log`
- Sets `C25_DRAW_RESUME=1` (intra-cell permutation/placebo checkpointing every 500 subsets)
- Runs `python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume`

### Option B: Foreground (if you must watch)
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```

### Verification Loop
```bash
# After the runner reports all cells done (or periodically):
python scripts/verify_c25_focus_campaign.py
# Expected final output:
# C25 ACCEPTANCE: PASS
#   consolidated=C25_REOPENS_C1_C24 (or C25_NO_GO_ROBUST_TO_COST)
#   arm_pooled_totals={...}
#   prereg_sha256=<matches prereg>
```

**Do not proceed to C26 until C25 ACCEPTANCE: PASS is confirmed.**

---

## NO-AVOIDANCE RULE (HANDOFF ENFORCEMENT)

Per the project's handoff protocol: **PENDING is NOT done.** A session that yields `C25 ACCEPTANCE: PENDING` must execute the remaining heavy battery until PASS. The chain C25→C26→C27→C28→C29→C30→C31→C32 is strictly sequential — no campaign may run until its predecessor's consolidated verdict exists and passes its acceptance gate.

---

## KEY FILES FOR THE NEXT SESSION

| File | Purpose |
|------|---------|
| `scripts/run_c25_cost_fidelity_campaign.py` | Canonical C25 runner (resume-safe) |
| `scripts/run_c25_durable.sh` | Persistent wrapper (use with `background_process`) |
| `scripts/verify_c25_focus_campaign.py` | Acceptance gate (authoritative status) |
| `scripts/runner_alive.sh` | Duplicate-runner guard |
| `scripts/bootstrap_env.sh` | Venv bootstrap (idempotent) |
| `research_state/c25_prereg_20261119T045500Z.json` | Frozen pre-registration |
| `research_state/c24_decision_verdict_d15_20261119T013154Z.json` | Fidelity anchor reference |

---

## ENVIRONMENT & DEPENDENCIES

- **Python:** 3.10+ (`.venv` managed by `bootstrap_env.sh`)
- **Key packages:** `numpy`, `pandas`, `pyarrow`, `requests`, `pytest`
- **Data:** Real exchange USDT-perp hourly OHLCV (cached under `research_state/cache/`)
- **No external API keys required** — all data is pre-acquired and cached

---

## SUCCESS CRITERIA FOR THIS HANDOFF

The next session is successful **iff**:
1. `python scripts/verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS`
2. The consolidated verdict `c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json` exists with valid token
3. All 64 checkpoint files exist with matching `prereg_sha256`
4. No `*_SMOKE.json` artifacts in `research_state/`

Once C25 PASS is achieved, the next session can immediately start C26 (execution-fidelity adjudication) using `scripts/run_c26_durable.sh` and `scripts/verify_c26_focus_campaign.py`.

---

**End of Handoff — 2026-12-16T04:16:01Z**