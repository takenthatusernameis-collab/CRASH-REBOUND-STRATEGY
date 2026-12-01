# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-01T19:49:40Z
**Session ID:** (auto)
**Repo:** CRASH-REBOUND-STRATEGY
**Branch:** main

---

## 🎯 CURRENT CAMPAIGN STATE (SEQUENTIAL ADJUDICATION CHAIN)

```
C24: LIQUIDATION FIDELITY          ✅ ACCEPTANCE: PASS  (2026-11-19)
C25: COST FIDELITY                 🔄 IN FLIGHT        (running since 2026-11-19, latest log 2026-12-01T19:45Z)
C26: PATH FIDELITY (C26-T1)        ⏳ BLOCKED on C25
C27: VENUE ACQUISITION (MEXC/BITGET) ⏳ BLOCKED on C26
C28: MULTI-YEAR CROSS-VENUE POWER  ⏳ BLOCKED on C27
C29: HOLDOUT PRIMARY (never-scored window) ⏳ BLOCKED on C28
C30: EXECUTION REALISM STRESS      ⏳ BLOCKED on C29
C31: STRICT TEMPORAL OOS HOLDOUT   ⏳ BLOCKED on C30
C32: (next frontier)               ⏳ BLOCKED on C31
```

**RULE:** No campaign may launch until its predecessor prints `ACCEPTANCE: PASS`.
**NO-AVOIDANCE RULE:** No session may idle, declare "no authorized work", substitute a frozen-signal parameter search, retry closed data acquisitions, zero-fill funding, reduce draw counts (20k/20k/2k/2k floors), or relaunch a finished campaign.

---

## 🚨 IMMEDIATE TASK FOR NEXT AGENT

### **CONTINUE C25 TO COMPLETION — NO EXCEPTIONS**

**Status:** C25 cost fidelity campaign is mid-execution (multiple arms: `cost_base`, `cost_taker`, `cost_taker_funding`, `cost_stress`). The latest run log (`c25_run_20261201T194517Z.log`) shows active work.

**Required actions (in order):**
1. **Wait for C25 runner to finish** — check `research_state/c25_run_*.log` for completion. Do NOT interrupt.
   - Runner: `scripts/run_c25_cost_fidelity_campaign.py` (arms: cost_base, cost_taker, cost_taker_funding, cost_stress)
2. **Run C25 acceptance gate:**
   ```bash
   PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
   ```
   Must print `C25 ACCEPTANCE: PASS` (not PENDING, not FAIL).
3. **Only after C25 PASS:** Launch C26.

---

## 🔒 FROZEN SIGNAL PATH (ALL CAMPAIGNS C24+)

The signal path is **frozen to the C24/C25/C26/C30 sentinel** and drift-checked at every verification gate:

| Parameter | Value | Source |
|-----------|-------|--------|
| `use_rsi_trigger` | `True` | PDF primary: RSI(21)<20 |
| `rsi_period` | `21` | Spec |
| `rsi_threshold` | `20.0` | Spec |
| `target_pct` | `9.0` | Spec |
| `rebound_short_target_pct` | `9.0` | Spec |
| `rebound_short_time_exit_bars` | `48` | Spec |
| `rebound_short_stop_pct` | `40.0` | Spec |
| `enable_rebound_short` | `True` | Spec |
| `enable_eth_hedge` | `True` | Spec (mandatory) |
| `enable_volume_based_sizing` | `True` | Spec (1.25% of 24h vol) |
| `position_size_pct_of_daily_volume` | `1.25` | Spec (NOT a free parameter) |
| `min_daily_volume_usd` | `5_000_000.0` | Spec floor (≥$5M) |
| `gross_cap_pct` | `120.0` | Spec |
| `entry_spec_literal_next_open` | `True` | Spec literal: buy at next hourly open |
| `seed` | `20261201` | Fixed |
| `time_exit_max_bars` | `50` | Spec |
| `liquidation_maint_margin_pct` | `14.0` | C24 primary d15 |
| `liquidation_buffer_pct` | `1.0` | C24 primary d15 |
| `liquidation_distance_pct` | `15.0` | Fixed for all C24+ |

**Any drift = FAIL at verification gate.**

---

## 📋 CAMPAIGN-BY-CAMPAIGN EXECUTION PLAN

### C26 — PATH FIDELITY (C26-T1 only)
- **Prereg:** `research_state/c26_prereg_20261119T121500Z.json` ✅ exists
- **Direction:** `c26-a` (intrabar_adverse_first + per_trade_funding fidelity flags)
- **Arms:** `path_base` (FIDELITY_ANCHOR) / `path_fidelity` (PRIMARY)
- **Launch only after C25 PASS:**
  ```bash
  PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --direction c26-a --jobs 4 --resume
  PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a
  ```

### C27 — VENUE ACQUISITION (MEXC/BITGET)
- **Prereg:** `research_state/c27_prereg_20261119T215721Z.json` ✅ exists
- **Direction:** `c27-a`
- **Launch only after C26 PASS.**

### C28 — MULTI-YEAR CROSS-VENUE POWER
- **Prereg:** `research_state/c28_prereg_20261121T013400Z.json` ✅ exists
- **Direction:** `c28-a`
- **Launch only after C27 PASS.**

### C29 — HOLDOUT PRIMARY (never-scored 2026-09-29 → 2026-11-21)
- **Prereg:** `research_state/c29_prereg_20261121T031907Z.json` ✅ exists
- **Direction:** `c29-a`
- **Hard gate:** Requires per-venue archive manifests for holdout window BEFORE inference.
- **Launch only after C28 PASS.**

### C30 — EXECUTION REALISM STRESS (3× slippage + taker commission)
- **Prereg:** `research_state/c30_prereg_20261121T051754Z.json` ✅ exists
- **Direction:** `c30-a`
- **Arms:** `exec_base` (FIDELITY_ANCHOR) / `exec_stress` (PRIMARY)
- **Launch only after C29 PASS.**

### C31 — STRICT TEMPORAL OOS HOLDOUT (newest never-scored window)
- **Prereg:** `research_state/c31_prereg_20261121T052233Z.json` ✅ exists
- **Direction:** `c31-a`
- **Arms:** `holdout_base` (FIDELITY_ANCHOR) / `holdout_primary` (PRIMARY)
- **Hard gate:** Requires per-venue archive manifests for 2026-09-29 → 2026-11-21 BEFORE inference.
- **Launch only after C30 PASS.**

### C32 — (next frontier)
- **Prereg:** `research_state/c32_prereg_20261121T061508Z.json` ✅ exists
- **Launch only after C31 PASS.**

---

## ⚡ DRAW FLOORS (NON-NEGOTIABLE)

Every campaign cell must meet these floors or verification FAILs:
- `episode_block_bootstrap`: **20,000** draws
- `permutation`: **20,000** draws
- `placebo_portfolio_runs`: **2,000** runs
- `strata_permutation`: **2,000** draws

**No reduced draws. No smoke artifacts in final evidence.**

---

## 🔍 VERIFICATION COMMANDS (RUN IN ORDER)

```bash
# 1. Check C25 status (should be IN FLIGHT → wait for completion)
ls -lt research_state/c25_run_*.log | head -5

# 2. When C25 runner stops, verify
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py

# 3. Only if PASS, launch C26
PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --direction c26-a --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a

# ... continue sequentially through C32
```

---

## 🚫 FORBIDDEN ACTIONS (HANDOFF ENFORCEMENT)

- ❌ Do NOT run any campaign before its predecessor prints `ACCEPTANCE: PASS`
- ❌ Do NOT modify frozen signal path parameters
- ❌ Do NOT reduce draw floors below 20k/20k/2k/2k
- ❌ Do NOT use synthetic data for holdout windows (C29, C31)
- ❌ Do NOT zero-fill funding — acquire real funding CSVs or mark `unavailable_funding`
- ❌ Do NOT declare "no authorized work" — the chain C25→C32 is authorized heavy work
- ❌ Do NOT skip anchor verification (fidelity arm must reproduce prior primary within ±$1.00/venue)
- ❌ Do NOT rerun same data with different parameters — each campaign is a distinct axis

---

## 📂 KEY PATHS

| Artifact | Location |
|----------|----------|
| Campaign runners | `scripts/run_c*_campaign.py` |
| Verification gates | `scripts/verify_c*_focus_campaign.py` |
| Preregistrations | `research_state/c*_prereg_*.json` |
| Checkpoints | `research_state/c*_ckpt_*.json` |
| Decision verdicts | `research_state/c*_decision_verdict_*.json` |
| Consolidated verdicts | `research_state/c*_decision_verdict_CONSOLIDATED_*.json` |
| Archive manifests | `research_state/cache/<venue>_1h_multiyear_*/` |
| Funding CSVs | `research_state/cache/<venue>_funding_*/funding_history.csv` |

---

## 🎯 SUCCESS CRITERIA FOR THIS HANDOFF

The next session **must** achieve:
1. **C25 ACCEPTANCE: PASS** (completes the cost fidelity axis)
2. **C26 launched and running** (path fidelity axis)

Any session that ends without advancing the chain (C25→C26→...→C32) has violated the no-avoidance rule.

---

**END OF HANDOFF — NEXT AGENT: EXECUTE C25→C32 SEQUENTIAL CHAIN WITHOUT DEVIATION**