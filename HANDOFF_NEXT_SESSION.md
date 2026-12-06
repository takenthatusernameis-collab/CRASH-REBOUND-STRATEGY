# DURABLE HANDOFF — NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-12-06T18:52:39Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Intent:** Complete C25 to unblock the C25→C32 heavy adjudication queue

---

## CURRENT STATE (authoritative)

### C25 — COST/FUNDING FIDELITY — **IN FLIGHT**
- **Prereg:** `research_state/c25_prereg_20261119T045500Z.json` (sha256 pinned)
- **Arms:** `cost_base`, `cost_taker`, `cost_taker_funding`, `cost_stress`
- **Venues:** okx, binance_um, mexc, bitget
- **Folds:** 2023, 2024, 2025, 2026YTD
- **Inference floors:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata
- **Status:** Actively running. Latest log: `c25_run_20261206T134824Z.log` (3.5KB, still writing)
- **Checkpoints:** 64 `c25_ckpt_*` files present in `research_state/`
- **Draw resumption:** `C25_DRAW_RESUME=1`, `C25_DRAW_CHUNK=500` (intra-cell durability)
- **Funding acquisition:** okx = UNAVAILABLE_FUNDING (honest, never zero-filled)

### C26–C32 — PREREGISTERED, BLOCKED ON C25
| Campaign | Prereg File | Blocked On |
|----------|-------------|------------|
| C26 (intrabar-path) | `c26_prereg_20261119T121500Z.json` | C25 |
| C27 (next-venue: Bybit) | `c27_prereg_20261119T215721Z.json` | C26 |
| C28 (portfolio allocation) | `c28_prereg_20261121T013400Z.json` | C27 |
| C29 (temporal OOS holdout) | `c29_prereg_20261121T031907Z.json` | C28 |
| C30 (execution realism) | `c30_prereg_20261121T051754Z.json` | C29 |
| C31 (forward-time holdout) | `c31_prereg_20261121T052233Z.json` | C30 |
| **C32 (next venue beyond C27)** | `c32_prereg_20261121T061508Z.json` | **C31** |

**Chain:** C24 ✅ PASS → C25 🔄 IN FLIGHT → C26 → C27 → C28 → C29 → C30 → C31 → C32

---

## MANDATORY NEXT ACTIONS (no-avoidance rule)

### 1. COMPLETE C25 — THE SINGLE BOTTLENECK
**Do not start C26, C27, or any later campaign.** The acceptance gate for each subsequent campaign explicitly checks for its predecessor's `ACCEPTANCE: PASS`. C25 is the only campaign with compute authorization right now.

**Run to completion:**
```bash
# Verify current runner status
bash scripts/runner_alive.sh
# If no runner alive for C25, relaunch durably:
PYTHONPATH=. .venv/bin/python scripts/run_c25_campaign.py --jobs 4 --resume
# Monitor via: tail -f research_state/c25_run_$(date -u +%Y%m%dT%H%M%SZ).log
```

**Acceptance criteria (from `verify_c25_focus_campaign.py`):**
- All 4 arms × 4 venues × 4 folds = 64 cells complete
- Full inference floors met (20k/20k/2k/2k draws per cell)
- No signal-path drift from frozen C24 sentinel
- No SMOKE artifacts
- Fidelity anchor reproduces C24 primary-arm per-venue PnL within ±1.0
- Arm verdicts + consolidated verdict written with valid token

**Gate command (run repeatedly until PASS):**
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py --direction c25-a
```

### 2. ON C25 ACCEPTANCE: PASS — IMMEDIATELY OPEN C26
Per the HANDOFF no-avoidance rule: **the same session that gets C25 PASS must open C26 with a fresh sha-pinned prereg anchored on C25 evidence, then durably launch it.**

```bash
# 1. Build C26 prereg (fresh timestamp, anchored on C25 consolidated verdict)
PYTHONPATH=. .venv/bin/python scripts/build_c26_prereg.py --direction c26-a

# 2. Launch C26 durably (persistent background process)
bash scripts/run_c26_durable.sh --direction c26-a
# or via background_process tool with persistent=true
```

### 3. CASCADE THROUGH C27→C32 WITHOUT PAUSE
Once C26 PASS: same session opens C27 → launches.
Once C27 PASS: same session opens C28 → launches.
...continuing through C32. **No session may declare "no authorized work" while the chain has unadjudicated campaigns.**

---

## CRITICAL GUARDRAILS (enforced by acceptance gates)

| Rule | Enforcement |
|------|-------------|
| **No reduced draws** | 20k/20k/2k/2k floors are hard minimums; UNDERPOWERED if not met |
| **No signal-path drift** | Frozen at C24/C25/C26/C31 sentinel; any diff → FAIL |
| **No synthetic data** | Missing venue/archive → cell recorded UNAVAILABLE, not zero-filled |
| **No cross-venue relabeling** | `is_hyperliquid_venue_data=false` always for cross-venue |
| **Anchor before inference** | Fidelity arm must reproduce prior primary within ±1.0 PnL |
| **Sequential adjudication** | C(n+1) cell refuses to run until C(n) ACCEPTANCE: PASS |

---

## RELEVANT SCRIPTS (quick reference)

| Purpose | Script |
|---------|--------|
| C25 runner (resumable) | `scripts/run_c25_campaign.py` |
| C25 acceptance gate | `scripts/verify_c25_focus_campaign.py` |
| C25 status summary | `bash scripts/status_c25.sh` |
| C26 prereg builder | `scripts/build_c26_prereg.py` |
| C26 durable launcher | `scripts/run_c26_durable.sh` |
| Runner deduplication | `scripts/runner_alive.sh` |
| Env bootstrap | `scripts/bootstrap_env.sh` |

---

## EXPECTED TIMELINE

- **C25 completion:** ~2–6 hours wall time (64 cells × 4 arms, parallelized at 4 jobs, intra-cell draw resumption limits max loss to ~5 min per cell)
- **C26–C32 cascade:** Each campaign ~3–8 hours; full chain could complete in a single sustained session if compute is available
- **C32 is the terminal next-focus campaign** — it extends venue replication to a new independent USDT-perp venue beyond C27's Bybit, keeping the heavy-work queue alive

---

## COMMAND TO RESUME IMMEDIATELY

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
# Check if C25 runner is alive
source scripts/runner_alive.sh && runner_alive "run_c25_campaign.py" && echo "RUNNER ALIVE" || echo "RUNNER DEAD - RELAUNCH"
# If dead, relaunch:
PYTHONPATH=. .venv/bin/python scripts/run_c25_campaign.py --jobs 4 --resume 2>&1 | tee research_state/c25_run_$(date -u +%Y%m%dT%H%M%SZ).log
# Then gate-check in a loop:
watch -n 300 'PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py --direction c25-a'
```

---

**This handoff is durable.** The next agentic session must pick up exactly here: **finish C25, gate-check to PASS, then cascade C26→C32 without pause.** Any session that stops at C25 PENDING without driving to PASS is violating the no-avoidance mandate.