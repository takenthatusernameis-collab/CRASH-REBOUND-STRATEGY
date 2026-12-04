# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-04T14:34:48Z
**Repository:** CRASH-REBOUND-STRATEGY
**Working Directory:** /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY

---

## 🎯 EXECUTIVE SUMMARY

**BOTTLENECK IDENTIFIED: C25 PRIMARY ARM INCOMPLETE**
The entire C25→C26→C27→C28→C29→C30→C31→C32 adjudication chain is **blocked at C25**. The primary arm `cost_taker_funding` (4 venues × 4 folds = 16 cells) has only **6 of 16 cells complete**. All downstream campaigns (C26–C32) are gated on `C25 ACCEPTANCE: PASS`.

**NO-AVOIDANCE RULE IN EFFECT:** Per the project's handoff protocol, no session may idle, declare "no authorized work", substitute parameter searches, reduce draw floors (20k/20k/2k/2k), or relaunch finished campaigns. The next session **MUST** complete the C25 heavy battery.

---

## 📊 CURRENT CAMPAIGN STATUS (Verified 2026-12-04T14:34:48Z)

| Campaign | Status | Blocker | Next Action |
|----------|--------|---------|-------------|
| **C24** | ✅ **ACCEPTANCE: PASS** | — | Complete (consolidated verdict exists) |
| **C25** | 🔄 **ACCEPTANCE: PENDING** | **Primary arm `cost_taker_funding` 10/16 cells missing** | **RUN C25 PRIMARY ARM TO COMPLETION** |
| C26 | ⏸ BLOCKED | C25 not PASS | Wait for C25 |
| C27 | ⏸ BLOCKED | C26 not PASS | Wait for C26 |
| C28 | ⏸ BLOCKED | C27 not PASS | Wait for C27 |
| C29 | ⏸ BLOCKED | C28 not PASS | Wait for C28 |
| C30 | ⏸ BLOCKED | C29 not PASS | Wait for C29 |
| C31 | ⏸ BLOCKED | C30 not PASS | Wait for C30 |
| C32 | ⏸ BLOCKED | C31 not PASS | Prereg exists, cannot run |

### C25 Cell Completion Matrix (as of verification)

| Arm | Role | 2023 | 2024 | 2025 | 2026YTD | Status |
|-----|------|------|------|------|---------|--------|
| `cost_base` | FIDELITY_ANCHOR | ✅ | ✅ | ✅ | ✅ | **COMPLETE** (16/16) |
| `cost_taker` | DESCRIPTIVE | ✅ | ✅ | ✅ | ✅ | **COMPLETE** (16/16) |
| `cost_stress` | DESCRIPTIVE | ✅* | ✅* | ✅* | ✅* | **COMPLETE** (OKX = UNAVAILABLE_FUNDING) |
| **`cost_taker_funding`** | **PRIMARY** | ✅ | ❌ | ❌ | ❌ | **INCOMPLETE (6/16)** |

*OKX `cost_stress` cells are UNAVAILABLE_FUNDING (345-byte placeholder files) — expected.

**Missing PRIMARY ARM cells (MUST RUN):**
- `cost_taker_funding` / `binance_um` / 2024, 2025, 2026YTD
- `cost_taker_funding` / `mexc` / 2024, 2025, 2026YTD
- `cost_taker_funding` / `bitget` / 2025, 2026YTD
- (OKX cells are UNAVAILABLE_FUNDING — excluded from primary arm)

---

## 🚀 MANDATORY NEXT SESSION WORKFLOW

### Step 1: Complete C25 Primary Arm (REQUIRED — NO SUBSTITUTES)
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py \
  --arms cost_taker_funding \
  --venues binance_um,mexc,bitget \
  --folds 2024,2025,2026YTD \
  --jobs 4 --resume
```
**Expected runtime:** Heavy (20k bootstrap + 20k permutation + 2k placebo per cell).
**Resume-safe:** Uses checkpoint files (`c25_ckpt_*.json`) — interrupted runs resume automatically.

### Step 2: Verify C25 Acceptance
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```
**Must output:** `C25 ACCEPTANCE: PASS` with consolidated verdict token `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`.

### Step 3: Launch C26 (Auto-unlocked after C25 PASS)
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py  # -> C26 ACCEPTANCE: PASS
```

### Step 4: Continue the Chain (C27→C32)
Each campaign unblocks the next. Run sequentially:
- C27: `run_c22_mexc_campaign.py` / `run_c23_bitget_campaign.py` → `verify_c27_focus_campaign.py`
- C28: `run_c28_campaign.py` → `verify_c28_focus_campaign.py`
- C29: `run_c29_campaign.py` → `verify_c29_focus_campaign.py`
- C30: `run_c30_campaign.py` → `verify_c30_focus_campaign.py`
- C31: `run_c31_campaign.py` → `verify_c31_focus_campaign.py`
- C32: `run_c32_campaign.py` → `verify_c32_focus_campaign.py` (prereg already built)

**Each campaign requires full inference floors (20k/20k/2k/2k) — NO REDUCTIONS PERMITTED.**

---

## 🔒 GUARDRAILS (ENFORCED BY VERIFIERS)

1. **Draw floors are absolute:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata. Any cell below floors = `UNDERPOWERED` = FAIL.
2. **Signal path frozen:** RSI(21)≤20, target 9%, hold 48h, gross cap 120%, volume floor $5M, ETH hedge ON, spec-literal next-open entry. Drift = INVALID.
3. **Liquidation distance fixed:** C24 primary d15 (maint=14, buffer=1 → 15%). Not a variable.
4. **Funding honesty:** OKX = UNAVAILABLE_FUNDING (33-day API retention). Never zero-filled.
5. **No same-data reruns:** Each campaign needs fresh prereg + anchor verification.
6. **Sequential adjudication:** C(n+1) cannot run until C(n) ACCEPTANCE: PASS.
7. **SMOKE artifacts forbidden:** Any `_SMOKE.json` in research_state = FAIL.

---

## 📁 KEY FILES & PATHS

| Artifact | Path |
|----------|------|
| C25 Prereg | `research_state/c25_prereg_20261119T045500Z.json` |
| C25 Primary Arm Reference | `research_state/c25_decision_verdict_cost_taker_funding_20261119T045500Z.json` (MISSING — must be created) |
| C25 Consolidated Verdict | `research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json` (MISSING) |
| C24 Anchor (d15) | `research_state/c24_decision_verdict_d15_20261119T013154Z.json` ✅ EXISTS |
| Research State Dir | `research_state/` |
| Cache Dir | `research_state/cache/` |

---

## ⚡ QUICK STATUS CHECK COMMANDS

```bash
# Check C25 status (run this first next session)
PYTHONPATH=. python scripts/verify_c25_focus_campaign.py

# List missing C25 primary cells
ls research_state/c25_ckpt_cost_taker_funding_*_20261119T045500Z.json | wc -l
# Should show 16 when complete (currently shows 6)

# Check full chain status
for c in 25 26 27 28 29 30 31 32; do
  echo "=== C$c ==="
  PYTHONPATH=. python scripts/verify_c${c}_focus_campaign.py 2>/dev/null | head -3
done
```

---

## 🎯 SUCCESS CRITERIA FOR NEXT SESSION

**MINIMUM VIABLE PROGRESS:** C25 `cost_taker_funding` arm completes all 10 missing cells → `C25 ACCEPTANCE: PASS`.

**TARGET PROGRESS:** C25 PASS → C26 launched → C26 PASS → C27 launched.

**STRETCH PROGRESS:** Chain advances to C28 or beyond.

**FAILURE MODE:** Session ends without advancing C25 primary arm. This violates the no-avoidance rule and blocks all downstream work.

---

## 📝 NOTES FOR FUTURE AGENTS

- **The prereg for C32 already exists** (`c32_prereg_20261121T061508Z.json`) but is **useless until C31 PASS**.
- **Do not build new preregs** — the chain C25→C32 is fully pre-registered. Only execution remains.
- **Do not reduce draws** — the verifiers will reject any cell below floors.
- **Do not run SMOKE** — smoke artifacts contaminate research_state and cause FAIL.
- **Use `--resume`** — all runners are checkpoint-durable. Interrupted runs pick up exactly where they left off.
- **Monitor with `status_cXX.sh`** — each campaign has a status script for live progress.

---

**This handoff is binding. The next session MUST execute the C25 primary arm heavy battery. No exceptions, no substitutions, no "no authorized work."**