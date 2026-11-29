# NEXT AGENTIC SESSION TASK — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-11-29T08:38:59Z
**Repository:** CRASH-REBOUND-STRATEGY
**Campaign Chain:** C24 → C25 → C26 → C27 → C28 → C29 → C30

---

## CURRENT STATE (authoritative)

| Campaign | Status | Blocking |
|----------|--------|----------|
| **C24** (margin/liquidation fidelity) | **PASS** ✓ | — |
| **C25** (cost/funding fidelity) | **PENDING** ← **BOTTLENECK** | 18 missing cells (cost_taker_funding PRIMARY arm) |
| C26 (intrabar-path fidelity) | PENDING | Blocked on C25 anchor |
| C27 (next-venue replication) | — | Blocked on C26 |
| C28 (portfolio capital allocation) | — | Blocked on C27 |
| C29 (temporal OOS holdout) | — | Blocked on C28 |
| **C30** (execution-realism stress) | Prereg ready | Blocked on C29 PASS |

**C24 consolidated verdict:** `C24_REOPENS_C1_C23` (d15 primary arm pooled PnL = +144,652)

---

## MANDATORY NEXT ACTION (no avoidance permitted)

**Run the C25 cost/funding fidelity campaign to completion.**

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```

Then verify:

```bash
python scripts/verify_c25_focus_campaign.py --verbose
```

**Expected:** `C25 ACCEPTANCE: PASS` with consolidated verdict `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`.

---

## WHY THIS IS THE ONLY AUTHORIZED WORK

1. **Sequential adjudication chain** is hard-coded in every verify script: C25→C26→C27→C28→C29→C30. No campaign may skip its predecessor.
2. **Handoff no-avoidance rule:** "No session may idle, declare 'no authorized work', substitute a frozen-signal parameter search, retry closed data acquisitions, zero-fill funding, reduce draw counts (20k/20k/2k/2k floors), or relaunch a finished campaign."
3. **C25 is IN FLIGHT** — 46 of 64 cells already complete. Only the PRIMARY arm (`cost_taker_funding`) on `binance_um` and `mexc` venues (3 folds × 2 venues = 6 cells) plus their 3 remaining folds on other venues remain.
4. **Draw floors are non-reducible:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata. Any run below these is `UNDERPOWERED`, not evidence.
5. **C30 is the declared NEXT FOCUS CAMPAIGN** (per C30 prereg: "mandatory same-session successor on C29 ACCEPTANCE: PASS"). The heavy-work queue terminates at C30; completing C25 unblocks the entire chain to C30.

---

## WHAT FUTURE SESSIONS MUST DO (in order, no skipping)

Once C25 PASS is confirmed:

1. **C26** — `scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume` → `verify_c26_focus_campaign.py`
2. **C27** — `scripts/run_c27_campaign.py --jobs 4 --resume` → `verify_c27_focus_campaign.py`
3. **C28** — `scripts/run_c28_campaign.py --jobs 4 --resume` → `verify_c28_focus_campaign.py`
4. **C29** — `scripts/run_c29_campaign.py --jobs 4 --resume` → `verify_c29_focus_campaign.py`
5. **C30** — `scripts/run_c30_campaign.py --direction c30-a --jobs 4 --resume` → `verify_c30_focus_campaign.py` → `status_c30.sh`

Each campaign **must** print `ACCEPTANCE: PASS` before the next starts. The `verify_*.py` scripts are the authoritative gates.

---

## GUARDRAILS (enforced by verify scripts; do not circumvent)

- ✅ Prereg must be `PRE_REGISTERED_BEFORE_COMPUTE` (all C25–C30 prereg files exist and are immutable)
- ✅ Signal path frozen to C24/C25/C26 sentinel (drift-checked in every cell)
- ✅ Liquidation distance fixed at C24 primary d15 (maint=14, buffer=1 → 15%)
- ✅ Draw floors: 20k/20k/2k/2k (not reducible)
- ✅ Fidelity anchor must reproduce prior primary-arm venue_totals within ±1.0
- ✅ No SMOKE artifacts in `research_state/`
- ✅ Real market data only; `cross_venue=true`, `is_hyperliquid_venue_data=false`
- ✅ No parameter searches, no same-data reruns, no synthetic gap-fill

---

## CONTEXT FOR THE NEXT AGENT

- **Repo root:** `/home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY`
- **Python env:** `.venv/bin/python` (ensure `PYTHONPATH=.`)
- **State dir:** `research_state/` (immutable artifacts; append-only)
- **Key scripts:** `scripts/run_c25_cost_fidelity_campaign.py`, `scripts/verify_c25_focus_campaign.py`
- **Campaign config:** `src/strategy/config.py` (StrategyConfig with C26 flags: `intrabar_adverse_first`, `per_trade_funding`)
- **Execution engine:** `src/backtest/engine.py` (hourly simulation with fees, funding, liquidation)

**Do not** explore, research, or propose alternatives. The chain is defined; the bottleneck is identified; the command is given. Execute C25 to PASS, then proceed sequentially to C30.

---

**END OF HANDOFF — NEXT SESSION MUST START WITH C25 EXECUTION**