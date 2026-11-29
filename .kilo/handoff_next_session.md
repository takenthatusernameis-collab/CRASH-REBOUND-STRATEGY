# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-11-29T21:40:44Z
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

## CURRENT STATE (as of 2026-11-29T21:40:44Z)

### ✅ TEST SUITE: 1140 PASS / 4 FAIL / 12 SKIP
**Failures (4):** `test_archive_intake_validator_20261114.py` — **Missing `pandas` dependency** (not logic errors)
- `test_placeholder_is_always_rejected` — ModuleNotFoundError pandas
- `test_flat_fixture_is_plumbing_only` — ModuleNotFoundError pandas
- `test_truncated_fixture_is_rejected_even_with_optin` — ModuleNotFoundError pandas
- `test_selftest_expectations_hold` — ModuleNotFoundError pandas

### ✅ CORE PIPELINE: VERIFIED WORKING
- `src/strategy/crash_rebound.py` — Signal generation, universe filter, ETH hedge sizing, rebound confirmation
- `src/backtest/engine.py` — Full execution engine with both legs (crash long + rebound short) + dual hedges
- `src/strategy/risk.py` — DailyRiskState with gross cap, max positions, daily loss halt
- `scripts/run_portfolio.py` — Bar-by-bar portfolio scanner (deepest crash first, same-bar reservations)
- `scripts/run_real_campaign.py` — **Real-money gate**: requires verified provenance manifest, refuses synthetic/incomplete data
- `src/metrics/campaign_metrics.py` — Full metrics suite (per-leg breakdown, equity-curve Sharpe/Calmar, vault fees)
- `src/data/provenance.py` — Fail-closed validation (coverage, synthetic_check, SHA256, temp-path rejection)

### ⚠️ BLOCKER: NO VERIFIED HYPERLIQUID DATA AVAILABLE
- `run_real_campaign.py` exits with concrete blocker: *"Verified 283-day Hyperliquid dataset unavailable for 2025-12-20→2026-09-28"*
- Must acquire via: `scripts/fetch_hyperliquid_candles.py --source archive --input-archive <path>`
- Without this, **only partial-not-evidence runs** (`--allow-partial-not-evidence`) or fixture tests are possible

---

## PRIORITIZED NEXT TASKS (Heavy Work — No Avoidance)

### 1. IMMEDIATE: Fix 4 Failing Tests — Install `pandas`
```bash
pip install pandas
python -m pytest tests/test_archive_intake_validator_20261114.py -v
```
**Expected:** All 4 tests pass. This unblocks archive intake validation (used by C22/C23 campaigns).

---

### 2. HIGH: Acquire / Verify Hyperliquid 283-Day Archive (The Real Blocker)
**No real campaign can run without this.** Two paths:
- **Option A (Archive):** Obtain verified Hyperliquid hourly candles for 26+ symbols covering 2025-12-20 → 2026-09-28 with provenance manifest (SHA256, synthetic_check, coverage complete). Place in `research_state/cache/hyperliquid/` and run:
  ```bash
  python scripts/run_real_campaign.py --cache-dir research_state/cache/hyperliquid --manifest research_state/cache/hyperliquid/provenance.json
  ```
- **Option B (Live Fetch — NOT for evidence):** `scripts/fetch_hyperliquid_candles.py` exists but live fetch lacks provenance for real-evidence runs. Only for pipeline debugging with `--allow-partial-not-evidence`.

**If data unavailable:** Document the gap explicitly in handoff; do NOT fabricate.

---

### 3. HIGH: Run C22 & C23 Campaigns (MEXC / Bitget Cross-Venue Validation)
These campaigns **do not require Hyperliquid data** — they use MEXC/Bitget archives.
- **C22 (MEXC):** `scripts/fetch_mexc_perp_archive.py`, `scripts/build_c22_prereg.py`, `scripts/verify_c22_focus_campaign.py`
- **C23 (Bitget):** `scripts/fetch_bitget_perp_archive.py`, `scripts/build_c23_prereg.py`, `scripts/verify_c23_focus_campaign.py`
- **Action:** Acquire MEXC/Bitget multi-year perp archives → run prereg → run battery → run gate. Tests in `test_c22_campaign_20261118.py` / `test_c23_campaign_20261118.py` verify the gate logic.

---

### 4. MEDIUM: Execute C24–C32 Campaigns (Signal-Path Ablation / Cost / Funding / Execution Realism)
These are **pre-registered, frozen-config campaigns** testing specific hypotheses:
- C24: Liquidation distance arms
- C25: Taker cost (bps) sweep
- C26: Per-trade funding (realized rate)
- C27–C32: Signal-path ablations (RSI period, threshold, target%, rebound params)
- **Each has:** `build_cXX_prereg.py`, `run_cXX_campaign.py`, `verify_cXX_campaign.py`
- **Action:** Run prereg → run campaign cells → run gate. Tests confirm gate transitions (PENDING→PASS/FAIL).

---

### 5. MEDIUM: Vault Fee Reconciliation Integration (Opt-In)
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
# 1. Fix the 4 failing tests
pip install pandas
python -m pytest tests/test_archive_intake_validator_20261114.py -v

# 2. Verify full suite passes
python -m pytest tests/ -x --tb=short 2>&1 | tail -30

# 3. Check if Hyperliquid archive exists (real campaign blocker)
ls -la research_state/cache/hyperliquid/ 2>/dev/null || echo "NO HYPERLIQUID CACHE FOUND"

# 4. If no Hyperliquid data, run partial-not-evidence for pipeline sanity
python scripts/run_real_campaign.py --allow-partial-not-evidence --min-symbols 1 --output-prefix debug_partial

# 5. Explore C22/C23 campaigns (cross-venue, no Hyperliquid needed)
ls scripts/*c22* scripts/*c23*
```

---

## BOTTOM LINE

**The strategy implementation is complete and tested (1140/1156 tests pass).** The only hard blockers are:
1. **Missing `pandas`** (trivial fix — 4 tests)
2. **No verified Hyperliquid 283-day archive** (external data dependency — blocks real-evidence runs)

**Next session MUST:** Install pandas → verify full green suite → either acquire Hyperliquid archive OR execute C22/C23 cross-venue campaigns (which have their own data acquisition scripts). Do not spin on fixtures; the provenance gates exist to prevent exactly that.

**Handoff complete.** Next agent: execute the commands above and drive toward a real-evidence campaign result or documented data gap.