# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-12-01T06:40:31Z
**Repository:** CRASH-REBOUND-STRATEGY
**Pipeline:** C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32+

---

## 🎯 IMMEDIATE NEXT TASK: Complete C26 Campaign to ACCEPTANCE: PASS

### Why C26?
C25 is the last completed campaign (`C25_NO_GO_ROBUST_TO_COST` verdict exists). C26 is the **first incomplete campaign** in the mandatory sequential adjudication chain. Per the project's no-avoidance rule: **PENDING = must execute heavy battery until gate prints PASS**.

### C26 Campaign: "Intrabar Path & Per-Trade Funding Fidelity Adjudication"
- **Direction:** c26 (single direction)
- **Arms (4):** `path_base` (FIDELITY_ANCHOR), `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` (PRIMARY)
- **Venues (4):** okx, binance_um, mexc, bitget
- **Folds (4):** 2023, 2024, 2025, 2026YTD
- **Total cells:** 64 (4 arms × 4 venues × 4 folds)
- **Draw floors:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata
- **Signal path:** Frozen to C26 sentinel (drift-checked)

---

## 🔧 BLOCKER TO FIX FIRST: Run Script Bug

**File:** `scripts/run_c26_path_fidelity_campaign.py:242`

```python
# CURRENT (BUGGY) - uses C26's PRIMARY_ARM instead of C25's primary arm
p = STATE / f"c25_decision_verdict_{PRIMARY_ARM}_{_C25_PRIMARY_TS}.json"
# PRIMARY_ARM = "path_intrabar_combined" (C26's arm) → WRONG

# SHOULD BE - C25's primary arm is "cost_taker_funding"
p = STATE / f"c25_decision_verdict_cost_taker_funding_{_C25_PRIMARY_TS}.json"
```

The C25 primary-arm verdict (`c25_decision_verdict_cost_taker_funding_20261119T045500Z.json`) **exists and has `venue_totals`**. Fix this before running the campaign. The verify script (`verify_c26_focus_campaign.py:147`) already has the correct reference.

---

## 🚀 EXECUTION COMMANDS (Run in Order)

### 1. Fix the run script
```bash
# Edit scripts/run_c26_path_fidelity_campaign.py line 242
# Change PRIMARY_ARM to "cost_taker_funding" (C25's primary arm)
```

### 2. Bootstrap environment (if .venv missing)
```bash
bash scripts/bootstrap_env.sh
```

### 3. Launch C26 durable runner (persistent, survives session boundaries)
```bash
background_process start \
  command="PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume" \
  persistent=true \
  description="C26 path fidelity campaign"
```

### 4. Monitor progress
```bash
# Check runner status
background_process logs <id>  # or check logs in research_state/

# Verify acceptance gate
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
# Must print: C26 ACCEPTANCE: PASS
```

---

## ✅ SUCCESS CRITERIA (Non-Negotiable)

The session is **NOT DONE** until `verify_c26_focus_campaign.py` prints exactly:
```
C26 ACCEPTANCE: PASS
  consolidated=C26_REOPENS_C1_C25  (or C26_NO_GO_ROBUST_TO_PATH)
  arm_pooled_totals={...}
  prereg_sha256=...
```

**PENDING = continue heavy compute.** No idle, no parameter search, no reduced draws (20k/20k/2k/2k floors), no same-data rerun.

---

## 📦 AFTER C26 PASS: Automatic Chain Unlock

Once C26 ACCEPTANCE: PASS, the next agent **must immediately proceed to C27** (same process):
1. Fix any verify/run script bugs
2. Launch `run_c27_campaign.py --jobs 4 --resume` durably
3. Verify `C27 ACCEPTANCE: PASS`
4. Continue C28 → C29 → C30 → C31 → C32+

Each campaign is blocked on the previous; no parallel execution allowed.

---

## ⚠️ NO-AVOIDANCE RULES (Enforced by Gates)

| Forbidden | Required |
|-----------|----------|
| Idle / "no authorized work" | Execute heavy battery until PASS |
| Frozen-signal parameter search | Full 20k/20k/2k/2k draw floors |
| Retry closed data acquisitions | Real market data only |
| Zero-fill funding | Cross-venue, non-synthetic |
| Reduce draw counts | Anchor verification before inference |
| Relaunch finished campaign | BH correction per venue-fold family |

---

## 📂 Key Files Reference

| File | Purpose |
|------|---------|
| `scripts/run_c26_path_fidelity_campaign.py` | C26 heavy compute runner (FIX LINE 242 FIRST) |
| `scripts/verify_c26_focus_campaign.py` | C26 acceptance gate (already correct) |
| `scripts/bootstrap_env.sh` | Environment setup |
| `research_state/c26_prereg_20261119T121500Z.json` | C26 pre-registration |
| `research_state/c25_decision_verdict_cost_taker_funding_20261119T045500Z.json` | C25 anchor reference (has venue_totals) |

---

**This handoff is durable. The next agent must start at Step 1 and not stop until C26 ACCEPTANCE: PASS.**