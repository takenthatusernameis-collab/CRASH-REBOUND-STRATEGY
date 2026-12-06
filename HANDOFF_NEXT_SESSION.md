# HANDOFF FOR NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-12-06T23:46:34Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Context:** Cross-venue crash-rebound strategy fidelity adjudication chain (C1-C32)

---

## EXECUTIVE SUMMARY: CAMPAIGN CHAIN STATUS

| Campaign | Status | Verdict / Blocker |
|----------|--------|-------------------|
| **C24** | ✅ **COMPLETE** | `C24_REOPENS_C1_C23` — Margin/liquidation fidelity PASS |
| **C25** | ✅ **COMPLETE** | `C25_NO_GO_ROBUST_TO_COST` — **TERMINAL NO_GO** |
| **C26** | 🚫 **BLOCKED** | Requires C25 `ACCEPTANCE: PASS` (never achieved) |
| **C27** | 🚫 **BLOCKED** | Requires C26 `ACCEPTANCE: PASS` |
| **C28** | 🚫 **BLOCKED** | Requires C27 `ACCEPTANCE: PASS` |
| **C29** | 🚫 **BLOCKED** | Requires C28 `ACCEPTANCE: PASS` |
| **C30** | 🚫 **BLOCKED** | Requires C29 `ACCEPTANCE: PASS` |
| **C31** | 🚫 **BLOCKED** | Requires C30 `ACCEPTANCE: PASS` + C31 holdout manifests |
| **C32** | 🚫 **BLOCKED** | Requires C31 `ACCEPTANCE: PASS` (C31 consolidated verdict MISSING) |

**BOTTLENECK IDENTIFIED:** C25 primary arm (`cost_taker_funding`) resulted in **decisive failure**:
- Pooled PnL: **−$28,286,111** (CI95: [−$30.3M, −$26.0M], entirely negative)
- Probability PnL > 0: **0.0%**
- Positive folds: **0/16** (0/4 folds × 0/4 venues)
- Positive venues: **0/4** (okx excluded from funding arms)
- Benjamini-Hochberg survivors: **12/12** (all q=1.0, all negative)

Per C25 decision rules: **"same-data fidelity work is CLOSED (only new-venue data or the CLOSED Hyperliquid-native acquisition remain)."** This is a **terminal, protocol-enforced stop**. No C26–C32 cell may ever run.

---

## MANDATORY NEXT ACTIONS FOR NEXT SESSION

### 1. PRODUCE C25 CONSOLIDATED VERDICT (Required Artifact)
**File:** `research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json`
**Why:** Required by C25 prereg `required_artifacts` list. Currently MISSING.
**Content:** Must consolidate the three arm verdicts (`cost_base`, `cost_taker`, `cost_taker_funding`) with token `C25_NO_GO_ROBUST_TO_COST` and document the final C1-C25 NO_GO ROBUST TO MARGIN AND COST conclusion.

### 2. FORMAL CLOSEOUT OF CROSS-VENUE FIDELITY CHAIN
**Deliverable:** A single markdown report (`research_state/CROSS_VENUE_FIDELITY_CHAIN_CLOSEOUT_<TS>.md`) documenting:
- C24: `C24_REOPENS_C1_C23` (margin/liquidation fidelity established)
- C25: `C25_NO_GO_ROBUST_TO_COST` (realistic round-trip costs + realized funding kill the edge)
- Chain implication: C26–C32 are **permanently blocked** by protocol; no further same-data fidelity adjudication is authorized
- Evidence table: all 16 venue-fold cells under primary arm with PnL, perm_p, placebo_p

### 3. ARCHIVE ALL PREREG/VERDICT ARTIFACTS FOR C26–C32
**Action:** Move `c26_prereg`, `c27_prereg`, `c28_prereg`, `c29_prereg`, `c30_prereg`, `c31_prereg`, `c32_prereg` + their `.md` files to `research_state/archived_preregs/` with a `README.md` explaining they were pre-registered before C25 results but **never activated** due to C25 terminal NO_GO. This prevents future sessions from mistakenly launching them.

---

## IF EXPLICIT DIRECTION EXISTS TO CONTINUE (New-Venue Path)

**Only authorized path per C25 decision rules:** "new-venue data"

### Candidate: Acquire Hyperliquid-Native Full-Window Archive
- **Script:** `scripts/acquire_exchange_archive.py` (already implemented, tested)
- **Target:** Hyperliquid spec window `2025-12-20T00:00:00Z → 2026-09-28T23:00:00Z`
- **Blocker:** Hyperliquid public API only returns candles from ~2026-04-18 onward (~119-day gap)
- **Workaround:** Use `acquire_exchange_archive.py --venues okx|binance_vision_um` to get real exchange-published OHLCV for the full window, then ingest via `fetch_hyperliquid_candles.py --source archive`
- **Provenance:** Must be labeled `is_hyperliquid_venue_data: false` and `cross_venue: true` — **never** relabeled as Hyperliquid performance evidence

### Required New Campaign (if mandated):
1. **NEW PREREG** with fresh timestamp (not reusing C26–C32 timestamps)
2. **NEW BINDING TASK** (e.g., `HYPERLIQUID_NATIVE_C1-T1`)
3. **Full 20k/20k/2k/2k draw floors** — no reduced draws
4. **All 4 venues** (OKX, Binance UM, MEXC, Bitget) or documented subset with power analysis
5. **Spec-literal signal path frozen** (RSI21<20 → next-open, 9% target, 50h hold, 48h rebound short, 1.25% vol sizing, 120% gross cap, ETH hedge)

**DO NOT** reuse C26–C32 prereg timestamps or claim continuity with the closed fidelity chain.

---

## VERIFICATION COMMANDS FOR NEXT SESSION

```bash
# 1. Confirm C25 consolidated verdict is missing
ls research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json

# 2. Confirm C31 consolidated verdict is missing (blocks C32)
ls research_state/c31_decision_verdict_CONSOLIDATED_20261121T052233Z.json

# 3. Verify C25 primary arm verdict token
cat research_state/c25_decision_verdict_cost_taker_funding_20261119T045500Z.json | jq .token
# Expected: "C25_NO_GO_ROBUST_TO_COST"

# 4. Run C25 verification gate (should confirm NO_GO)
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```

---

## GUARDRAILS FOR NEXT AGENT

1. **NEVER launch C26–C32 campaigns** — they are protocol-blocked by C25 terminal NO_GO
2. **NEVER edit completed campaign artifacts** — they are immutable per guardrails
3. **NEVER claim Hyperliquid performance evidence** for cross-venue data
4. **NEVER reduce draw floors** below 20k/20k/2k/2k
5. **NEVER relax signal path** (RSI/target/hold/sizing/volume/gross cap)
6. **If continuing:** Must be a **fresh prereg** with **new timestamp**, **new binding task**, and **explicit user mandate** to pursue new-venue acquisition

---

## CONTACT / ESCALATION

If the user intends to pursue the Hyperliquid-native acquisition path, they must provide explicit direction. Without it, the only authorized work is **closeout documentation** (Actions 1–3 above).

**This handoff is durable and timestamped. Future agents must read this file before taking any action.**