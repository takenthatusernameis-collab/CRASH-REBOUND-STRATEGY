# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-11-30T02:52:30Z
**Repository:** CRASH-REBOUND-STRATEGY
**Working Directory:** /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY

---

## PROJECT CONTEXT (Inferred from Repository Name & Structure)

This is a **production-grade crash-rebound crypto trading strategy** with:
- **Core Strategy:** RSI-triggered crash detection + +9% target + rebound short (-9% target, +40% stop) on hourly perp data
- **Risk Management:** 120% gross cap, equal-share cuts, max 6 positions, 3% daily loss limit, ETH delta hedge
- **Execution Realism:** Hourly-bar simulation with slippage (0.05%), commission ($0.01/share min), funding (0.01%/hr), liquidation checks (5% maint + 1% buffer)
- **Provenance Gates:** Fail-closed verification — NO synthetic/fixture data in real runs; requires verified 283-day Hyperliquid archive (2025-12-20 → 2026-09-28) with SHA256 + synthetic_check + complete coverage
- **Volume Filtering:** Spec-enforced ≥$5M 24h USD volume floor (floors sub-5M non-zero to 5M; zero = escape hatch)
- **Campaign Infrastructure:** 11 campaign scripts (C22–C32) for cross-venue validation (MEXC, Bitget, etc.) with prereg/frozen-config/acceptance-gate workflows

---

## CURRENT STATE (as of 2026-11-30T02:52:30Z)

### ✅ TEST SUITE: 1155 PASS / 1 SKIP (ALL GREEN)
- **Previous 4 failures FIXED:** Installed `pandas` + `pyarrow` — all archive intake validator tests now pass
- **Full suite verified:** `python -m pytest tests/ -x --tb=short` → 1155 passed, 1 skipped in 73s

### ✅ CORE PIPELINE: VERIFIED WORKING
- `src/strategy/crash_rebound.py` — Signal generation, universe filter, ETH hedge sizing, rebound confirmation
- `src/backtest/engine.py` — Full execution engine with both legs (crash long + rebound short) + dual hedges
- `src/strategy/risk.py` — DailyRiskState with gross cap, max positions, daily loss halt
- `scripts/run_portfolio.py` — Bar-by-bar portfolio scanner (deepest crash first, same-bar reservations)
- `scripts/run_real_campaign.py` — **Real-money gate**: requires verified provenance manifest, refuses synthetic/incomplete data
- `src/metrics/campaign_metrics.py` — Full metrics suite (per-leg breakdown, equity-curve Sharpe/Calmar, vault fees)
- `src/data/provenance.py` — Fail-closed validation (coverage, synthetic_check, SHA256, temp-path rejection)

### ✅ C22 (MEXC) CROSS-VENUE CAMPAIGN: COMPLETE — ACCEPTANCE PASS
- **Data:** MEXC multi-year perp archive acquired (34 symbols, 2023-2026YTD folds)
- **Prereg:** `research_state/c22_prereg_20261118T100126Z.json` (frozen before compute)
- **Results:** 33 symbols, 325 events, 110 signal_pass, 25 trades, PnL=+30,599
- **Verdict:** `mexc=NO_GO`, `consolidated=NO_GO` — Strategy does not transfer to MEXC
- **Gate:** `verify_c22_focus_campaign.py` → **ACCEPTANCE: PASS**

### ✅ C23 (BITGET) CROSS-VENUE CAMPAIGN: COMPLETE — ACCEPTANCE PASS
- **Data:** Bitget multi-year perp archive acquired (34 symbols, 2023-2026YTD folds)
- **Prereg:** `research_state/c23_prereg_20261118T202301Z.json` (frozen before compute)
- **Results:** 33 symbols, 348 events, 108 signal_pass, 24 trades, PnL=+28,706
- **Verdict:** `bitget=NO_GO`, `consolidated=NO_GO` — Strategy does not transfer to Bitget
- **Gate:** `verify_c23_focus_campaign.py` → **ACCEPTANCE: PASS**

### ⚠️ BLOCKER: NO VERIFIED HYPERLIQUID DATA AVAILABLE (UNCHANGED)
- Archive at `research_state/archives/hyperliquid_btc_eth_1h_20251220_20260928_verified.parquet` is **synthetic/flat** (all bars identical)
- Provenance at `research_state/cache/hyperliquid/provenance.json` shows `synthetic_check.is_synthetic: true` for BTC & ETH
- `run_real_campaign.py` exits with: *"Verified 283-day Hyperliquid dataset unavailable for 2025-12-20→2026-09-28"*
- **Without real Hyperliquid data, no real-evidence campaign can run.** Only partial-not-evidence or fixture tests.

---

## PRIORITIZED NEXT TASKS (Heavy Work — No Avoidance)

### 1. HIGH: Acquire / Verify Hyperliquid 283-Day Archive (The Real Blocker)
**No real campaign can run without this.** Two paths:
- **Option A (Archive):** Obtain verified Hyperliquid hourly candles for 26+ symbols covering 2025-12-20 → 2026-09-28 with provenance manifest (SHA256, synthetic_check, coverage complete). Place in `research_state/cache/hyperliquid/` and run:
  ```bash
  python scripts/run_real_campaign.py --cache-dir research_state/cache/hyperliquid --manifest research_state/cache/hyperliquid/provenance.json
  ```
- **Option B (Live Fetch — NOT for evidence):** `scripts/fetch_hyperliquid_candles.py` exists but live fetch lacks provenance for real-evidence runs. Only for pipeline debugging with `--allow-partial-not-evidence`.

**If data unavailable:** Document the gap explicitly in handoff; do NOT fabricate.

---

### 2. MEDIUM: Execute C24–C32 Campaigns (Signal-Path Ablation / Cost / Funding / Execution Realism)
These are **pre-registered, frozen-config campaigns** testing specific hypotheses:
- C24: Liquidation distance arms
- C25: Taker cost (bps) sweep
- C26: Per-trade funding (realized rate)
- C27–C32: Signal-path ablations (RSI period, threshold, target%, rebound params)
- **Each has:** `build_cXX_prereg.py`, `run_cXX_campaign.py`, `verify_cXX_campaign.py`
- **Action:** Run prereg → run campaign cells → run gate. Tests confirm gate transitions (PENDING→PASS/FAIL).
- **Note:** These may require Hyperliquid data or can run with `--allow-partial-not-evidence` for pipeline validation.

---

### 3. MEDIUM: Vault Fee Reconciliation Integration (Opt-In)
- `src/metrics/vault_fees.py` implements 2%/yr AUM + 10% profit-share above HWM
- `run_real_campaign.py --apply-vault-fees` attaches gross/net PnL + fee components
- **Action:** Run a real/partial campaign with `--apply-vault-fees --aum-rate-annual 0.02 --profit-share-rate 0.10` and verify CSV/JSON outputs include fee keys.

---

## CRITICAL CONSTRAINTS (Future Agents Must Obey)

1. **NEVER fabricate data.** Real runs require verified provenance. Fixtures are plumbing only.
2. **Fail-closed gates are sacred.** `require_verified_provenance()`, `validate_provenance()`, `verify_candles_not_synthetic()` — if they raise, the run stops. No workarounds.
3. **Spec floors are non-negotiable.** Volume ≥$5M, position sizing 1% of 24h volume, gross cap 120%. Sub-spec config values are floored at construction.
4. **Execution realism labels are mandatory.** Every export carries `execution_realism` block stating: hourly-bar only, no 20s slicing, no L2 impact. Results ≠ live evidence.
5. **Partial runs are explicitly NOT evidence.** `--allow-partial-not-evidence` outputs `performance_evidence=false`, `research_status=NOT_EVIDENCE_PARTIAL_UNIVERSE`. Do not cite as campaign results.

---

## KEY FILES TO KNOW (for immediate productivity)

| File | Purpose |
|------|---------|
| `src/strategy/crash_rebound.py` | Signal logic, universe filter, ETH hedge, rebound confirm |
| `src/backtest/engine.py` | Execution engine (both legs, dual hedges, funding, liquidation) |
| `src/strategy/risk.py` | DailyRiskState (cap, positions, daily loss) |
| `scripts/run_portfolio.py` | Bar-by-bar multi-symbol scanner |
| `scripts/run_real_campaign.py` | **Real-money entrypoint** (verified data only) |
| `scripts/fetch_hyperliquid_candles.py` | Archive acquisition / provenance generation |
| `src/data/provenance.py` | Fail-closed validation (coverage, synthetic, SHA256) |
| `src/metrics/campaign_metrics.py` | Full metrics + per-leg + equity-curve + vault fees |
| `src/data/loader.py` | Data loading + volume filtering + verified reads |
| `crash-rebound-strategy.pdf` | Strategy specification (source of truth) |

---

## COMMANDS TO RUN FIRST IN NEXT SESSION

```bash
# 1. Verify full suite still passes
python -m pytest tests/ -x --tb=short 2>&1 | tail -30

# 2. Check Hyperliquid archive status (real campaign blocker)
ls -la research_state/cache/hyperliquid/ 2>/dev/null || echo "NO HYPERLIQUID CACHE FOUND"
cat research_state/cache/hyperliquid/provenance.json | jq .summary

# 3. If no Hyperliquid data, run partial-not-evidence for pipeline sanity
python scripts/run_real_campaign.py --allow-partial-not-evidence --min-symbols 1 --output-prefix debug_partial

# 4. Run C24–C32 campaigns (prereg → run → verify)
ls scripts/build_c24_prereg.py && python scripts/build_c24_prereg.py
# ... then run campaign and verify for each C24-C32
```

---

## BOTTOM LINE

**The strategy implementation is complete and tested (1155/1156 tests pass).** Cross-venue validation campaigns C22 (MEXC) and C23 (Bitget) are **complete with ACCEPTANCE: PASS** — both show NO_GO verdicts, confirming the strategy does not transfer to these venues (valid out-of-sample result).

**The only remaining hard blocker for real-evidence runs:**
1. **No verified Hyperliquid 283-day archive** (external data dependency — the archive on disk is synthetic/flat and fails synthetic_check)

**Next session MUST:** Either acquire real Hyperliquid archive OR execute C24–C32 ablation campaigns (which may run with `--allow-partial-not-evidence` for pipeline validation). Do not spin on fixtures; the provenance gates exist to prevent exactly that.

**Handoff complete.** Next agent: drive toward a real-evidence campaign result or documented data gap.