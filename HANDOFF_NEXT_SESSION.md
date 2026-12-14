# DURABLE HANDOFF — NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-12-14T10:09:03Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Goal:** Complete C25 ACCEPTANCE: PASS (unblock C26→C27→C28→C29→C30→C31→C32 chain)

---

## REPOSITORY CONTEXT
This is a **crash-rebound trading strategy** research pipeline with a strict sequential campaign chain:
```
C24 (COMPLETED) → C25 (NEXT) → C26 → C27 → C28 → C29 → C30 → C31 → C32
```
Each campaign is **blocked on the prior campaign's ACCEPTANCE: PASS**. No campaign may run until its predecessor's consolidated verdict exists.

**Current State (verified):**
| Campaign | Status | Evidence |
|----------|--------|----------|
| C24 | ✅ **PASS** | `c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` exists |
| C25 | ⏳ **PENDING** | Prereg exists (`c25_prereg_20261119T045500Z.json`); **no consolidated verdict** |
| C26 | 🔒 BLOCKED | Prereg exists; blocked on C25 |
| C27 | 🔒 BLOCKED | Prereg exists; blocked on C26 |
| C28 | 🔒 BLOCKED | Prereg exists; blocked on C27 |
| C29 | 🔒 BLOCKED | Prereg exists; blocked on C28 |
| C30 | 🔒 BLOCKED | Prereg exists; blocked on C29 |
| C31 | 🔒 BLOCKED | Prereg exists; blocked on C30 |
| C32 | 🔒 BLOCKED | Prereg exists; blocked on C31 |

**C25 is the immediate bottleneck.** The entire C26–C32 chain is idle until C25 reaches ACCEPTANCE: PASS.

---

## C25 CAMPAIGN SPECIFICATION
**Purpose:** Round-trip cost & realized-funding fidelity adjudication of the frozen crash-rebound signal path.
**Prereg:** `research_state/c25_prereg_20261119T045500Z.json` (PRE_REGISTERED_BEFORE_COMPUTE)
**Signal Path:** FROZEN (drift-checked) — RSI(21)≤20, target 9%, rebound short 9%/48bars, ETH hedge, volume sizing 1.25%/5M, liquidation 15% (maint=14, buffer=1), gross cap 120%, seed=20261201.
**Arms (4):**
- `cost_base` — **FIDELITY_ANCHOR**: exact current engine model (slip=5bps, comm=0.001, funding=0.01%/hr). **MUST** reproduce C24 d15 primary per-venue/per-fold PnL within ±1.0.
- `cost_taker` — **DESCRIPTIVE**: per-venue published taker fee + 5bps slip + $1 min comm.
- `cost_taker_funding` — **PRIMARY**: cost_taker + realized 8h funding (where available).
- `cost_stress` — **DESCRIPTIVE**: cost_taker_funding + 2×slip + 5bps borrow.

**Inference Floors (non-reducible):**
- Episode-block bootstrap: **20,000** draws
- Conditional temporal-edge permutation: **20,000** draws
- Full-portfolio placebo: **2,000** runs
- Strata permutation: **2,000** draws

**Venues (4):** okx, binance_um, mexc, bitget
**Folds (4):** 2023, 2024, 2025, 2026YTD
**Total Cells:** 4 arms × 4 venues × 4 folds = **64 cells** (funding arms skip okx → ~48 inferring cells)

---

## FUNDING AVAILABILITY (verified 2026-12-14)
| Venue | Funding Cache | Rate (%/hr) | Status |
|-------|---------------|-------------|--------|
| binance_um | ✅ `binance_um_funding_20230101_20260928` | 0.000572 | **AVAILABLE** |
| mexc | ✅ `mexc_funding_20230101_20260928` (8/33 symbols) | 0.000458 | **AVAILABLE** |
| bitget | ✅ `bitget_funding_20230101_20260928` | 0.000721 | **AVAILABLE** |
| okx | ❌ **No funding directory exists** | — | **UNAVAILABLE_FUNDING** |

**Implication:** `cost_taker_funding` and `cost_stress` arms will run on binance_um/mexc/bitget only; okx cells for these arms are recorded as `unavailable_funding=true` (never zero-filled). `cost_base` and `cost_taker` run on all 4 venues.

---

## REQUIRED EXECUTION SEQUENCE (no deviations permitted)

### 1. Verify C25 Gate Status (diagnostic)
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```
**Expected:** `C25 ACCEPTANCE: PENDING` — lists missing cells (all 64 initially).

### 2. Run C25 Campaign (HEAVY COMPUTE — resume-safe)
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```
- `--jobs 4`: parallelism per cell (permutation/placebo chunking)
- `--resume`: **mandatory** — skips completed checkpoints; survives session loss
- Runtime estimate: ~hours per cell × ~48 cells = **multi-session effort**
- **Do not reduce draws, skip arms, zero-fill funding, or rerun completed cells.** The verifier will reject any drift.

### 3. Verify Until PASS (loop until gate prints PASS)
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```
- **PENDING** → continue running step 2 (resume picks up where left off)
- **FAIL** → fix drift/smoke/contamination, then resume
- **PASS** → C25 consolidated verdict written; C26 unblocked

### 4. Confirm C26 Unblocked
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
```
Should no longer say "C25 ACCEPTANCE: not yet PASS".

---

## NO-AVOIDANCE GUARDRAILS (enforced by verifiers)
- ❌ **No idle/declare "no authorized work"** — PENDING means execute heavy battery
- ❌ **No parameter search** — signal path frozen, drift-checked
- ❌ **No reduced draw counts** — floors 20k/20k/2k/2k are hard minimums
- ❌ **No zero-fill funding** — unavailable venues excluded, not substituted
- ❌ **No same-data rerun** — `--resume` skips existing checkpoints
- ❌ **No SMOKE artifacts** — verifier fails on `_SMOKE` contamination
- ❌ **No launching C26+ until C25 PASS** — sequential adjudication chain

---

## KEY FILES FOR REFERENCE
| File | Purpose |
|------|---------|
| `scripts/run_c25_cost_fidelity_campaign.py` | Heavy campaign runner (resume-safe) |
| `scripts/verify_c25_focus_campaign.py` | Acceptance gate (authoritative PASS/PENDING/FAIL) |
| `scripts/probe_c25_funding_acquisition.py` | Funding availability probe (diagnostic) |
| `research_state/c25_prereg_20261119T045500Z.json` | Frozen pre-registration |
| `research_state/c24_decision_verdict_d15_20261119T013154Z.json` | C24 d15 anchor reference (cost_base fidelity) |

---

## HANDOFF INSTRUCTION
**The next session MUST start at Step 1 above and continue until `C25 ACCEPTANCE: PASS` prints.** No other work is authorized while C25 is PENDING. The C26→C32 chain is completely blocked on this single gate.

**Expected terminal output on success:**
```
C25 ACCEPTANCE: PASS
  consolidated=C25_REOPENS_C1_C24 (or C25_NO_GO_ROBUST_TO_COST)
  arm_pooled_totals={...}
  prereg_sha256=...
```

Once PASS is achieved, the session may optionally proceed to C26 (same pattern), but **C25 PASS is the minimum completion criterion for this handoff**.