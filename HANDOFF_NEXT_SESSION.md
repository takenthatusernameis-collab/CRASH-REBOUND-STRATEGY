# DURABLE HANDOFF — NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-12-18T06:45:00Z
**Repository:** CRASH-REBOUND-STRATEGY
**Current Bottleneck:** C26 IN PROGRESS (path fidelity adjudication)

---

## EXECUTIVE SUMMARY

The crash-rebound strategy project operates on a **strict sequential adjudication chain** where each campaign must complete before the next can launch. No session may idle, declare "no authorized work", substitute parameter searches, or reduce draw floors.

**Current State (as of 2026-12-18T06:45:00Z):**

| Campaign | Status | Verdict | Blocking |
|----------|--------|---------|----------|
| C24 | ✅ COMPLETE | `C24_REOPENS_C1_C23` | — |
| C25 | ✅ COMPLETE | `C25_NO_GO_ROBUST_TO_COST` | — |
| **C26** | 🔄 **IN PROGRESS** | — | **CURRENT BOTTLENECK** |
| C27 | ⏸ BLOCKED | — | C26 |
| C28 | ⏸ BLOCKED | — | C27 |
| C29 | ⏸ BLOCKED | — | C28 |
| C30 | ⏸ BLOCKED | — | C29 |
| C31 | ⏸ BLOCKED | — | C30 |
| C32 | ⏸ BLOCKED | — | C31 |

**C26 Progress:** The runner log (`research_state/c26_run_20261218T033137Z.log`) shows:
- `path_base` arm: All 4 venues × 4 folds **RESUMED** (checkpoints exist)
- `path_base` arm: MEXC 2023 fold **COMPLETED** (pnl=34300.42)
- **Currently running:** MEXC 2024 fold for `path_base` arm
- Remaining arms: `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` (PRIMARY)

---

## IMMEDIATE NEXT ACTIONS (THIS SESSION)

### 1. Complete C26 Campaign
```bash
# Resume C26 from current position (MEXC 2024 fold, path_base arm)
PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
```

**Expected remaining work:**
- MEXC 2024, 2025, 2026YTD folds (path_base)
- Bitget 2023, 2024, 2025, 2026YTD folds (path_base)
- All 4 venues × 4 folds for 3 remaining arms (funding_trade, intrabar_adverse, intrabar_combined)
- Arm summaries + consolidated verdict

**Gate:** C26 completes when `c26_decision_verdict_CONSOLIDATED_20261119T121500Z.json` exists with terminal token:
- `C26_REOPENS_C1_C25` (edge survives path/funding fidelity) → **REOPENS**
- `C26_NO_GO_ROBUST_TO_PATH` (NO_GO survives) → **SAME-DATA FIDELITY WORK CLOSED**

### 2. If C26 Completes → Launch C27 Immediately
```bash
# C27 prereg already exists
PYTHONPATH=. .venv/bin/python scripts/run_c27_mexc_campaign.py --jobs 4
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py
```

### 3. Chain Continuation (No Gaps Permitted)
```
C26 → C27 → C28 → C29 → C30 → C31 → C32
```
Each campaign **must** produce its consolidated verdict before the next launches. The verify script for each campaign produces the ACCEPTANCE: PASS gate.

---

## CAMPAIGN CHAIN SPECIFICATIONS (FOR REFERENCE)

### C26 — Intrabar Path & Per-Trade Funding Fidelity (IN PROGRESS)
- **Prereg:** `research_state/c26_prereg_20261119T121500Z.json`
- **Arms:** `path_base` (FIDELITY_ANCHOR), `path_funding_trade` (DESCRIPTIVE), `path_intrabar_adverse_first` (DESCRIPTIVE), `path_intrabar_combined` (PRIMARY)
- **Venues:** OKX, Binance UM, MEXC, Bitget (4)
- **Folds:** 2023, 2024, 2025, 2026YTD (4)
- **Draws:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata (NON-REDUCIBLE)
- **Anchor:** Must reproduce C25 `cost_taker_funding` per-venue/per-fold PnL within ±1.0
- **Runner:** `scripts/run_c26_path_fidelity_campaign.py`
- **Verifier:** `scripts/verify_c26_focus_campaign.py`

### C27 — Next-Venue Replication (MEXC)
- **Prereg:** `research_state/c27_prereg_*.json` (check existence)
- **Direction:** Replicate on MEXC (new independent venue)
- **Runner:** `scripts/run_c27_mexc_campaign.py` (or similar)

### C28 — Portfolio-Level Capital Allocation
- **Prereg:** `research_state/c28_prereg_*.json`
- **Focus:** Multi-symbol portfolio sizing, gross cap enforcement, ETH hedge coordination

### C29 — Strict Temporal OOS Holdout (Archived Multiyear)
- **Prereg:** `research_state/c29_prereg_20261121T051754Z.json` (exists)
- **Holdout Window:** 2026-01-01 → 2026-09-28 (archived multiyear)

### C30 — Execution-Realism Stress
- **Prereg:** `research_state/c30_prereg_20261121T051754Z.json` (exists)
- **Focus:** Intrabar adverse sequencing + per-trade funding stress

### C31 — Strict Temporal OOS Holdout (Newest Never-Scored)
- **Prereg:** `research_state/c31_prereg_20261121T052233Z.json` (exists)
- **Holdout Window:** 2026-09-29 → 2026-11-21 (never scored by C1-C30)
- **Requires:** Fresh archive manifest per venue (`<venue>_1h_multiyear_20260929_20261121`)

### C32 — Next-Venue Replication (New Independent USDT-Perp Venue)
- **Prereg:** `research_state/c32_prereg_20261121T061508Z.json` (run `build_c32_prereg.py` first)
- **Direction:** `c32-a` (next_venue_replication)
- **Venues:** OKX, Binance UM, MEXC, Bitget (cross-venue, NOT Hyperliquid)

---

## HARD GUARDRAILS (NON-NEGOTIABLE)

1. **Sequential Adjudication:** No campaign launches until prior campaign's `CONSOLIDATED` verdict exists
2. **Draw Floors:** 20k/20k/2k/2k are minimums — **never reduced**
3. **No Parameter Search:** Signal path frozen at C24/C25/C26 sentinel — any drift = INVALID
4. **No Synthetic Data:** Real market data only; missing funding = `UNAVAILABLE_FUNDING` (never zero-filled)
5. **No Re-labeling:** `is_hyperliquid_venue_data=false`, `cross_venue=true` — never relabel as Hyperliquid-native
6. **Immutable Artifacts:** Never edit completed campaign outputs
7. **Anchor Verification:** Each fidelity anchor must reproduce prior primary-arm PnL within tolerance before inference
8. **No Idle Sessions:** If blocked, work on unblocking (data acquisition, infrastructure, verification) — never declare "no authorized work"

---

## VERIFICATION CHECKLIST (RUN AFTER EACH CAMPAIGN)

```bash
# After C26 completes:
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
# Must output: C26 ACCEPTANCE: PASS

# After C27 completes:
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py

# ... and so on for C28, C29, C30, C31, C32
```

---

## CURRENT WORKING DIRECTORY & KEY PATHS

```
Working Dir: /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
State Dir:   /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY/research_state
Scripts:     /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY/scripts/
Source:      /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY/src/
```

---

## IF C26 RUNNER CRASHES/STALLS

1. Check the latest log: `ls -lt research_state/c26_run_*.log | head -1`
2. Resume with `--resume` flag (checkpoints are durable)
3. If funding cache missing for a venue/arm: it will be recorded as `UNAVAILABLE_FUNDING` and excluded — **do not synthesize**
4. If anchor mismatch (`PATH_ANCHOR_MISMATCH`): C26 is `UNDERPOWERED` — investigate C25 primary-arm reference

---

## NEXT SESSION PRIORITY ORDER

1. **Complete C26** (resume from MEXC 2024 fold, path_base arm)
2. **Verify C26** → get `C26 ACCEPTANCE: PASS`
3. **Launch C27** immediately upon C26 PASS
4. **Chain through C28, C29, C30, C31, C32** without gaps

**The heavy-work queue does not terminate until C32 consolidated verdict is produced.**

---

## CONTACT / ESCALATION

If any campaign cannot proceed due to missing data, infrastructure, or configuration:
- Do NOT substitute reduced draws, parameter searches, or synthetic data
- Document the blocker in the campaign's `decision_verdict` as `UNDERPOWERED` with reason
- Escalate to acquire missing manifests (C31 holdout window) or funding caches (OKX = UNAVAILABLE_FUNDING by API retention)

---

**END OF HANDOFF — NEXT AGENT MUST EXECUTE FROM C26 RESUMPTION**