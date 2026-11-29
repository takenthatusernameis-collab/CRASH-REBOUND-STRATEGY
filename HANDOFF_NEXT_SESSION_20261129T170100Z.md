# DURABLE HANDOFF — NEXT AGENTIC SESSION
**Timestamp:** 2026-11-29T17:01:00Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session ID:** handoff-20261129T170100Z

---

## CURRENT STATE (as of 2026-11-29T17:01:00Z)

### Campaign Chain Status
| Campaign | Status | Details |
|----------|--------|---------|
| **C24** | ✅ **PASS** | Margin/liquidation fidelity adjudicated (d15 primary arm) |
| **C25** | 🔄 **IN PROGRESS** | Round-trip cost & realized-funding fidelity — **RUNNER ALIVE**, 15/64 cells remaining |
| **C26** | ⏸ **BLOCKED** | Intrabar path & per-trade funding — requires C25 ACCEPTANCE: PASS |
| **C27** | ⏸ **BLOCKED** | Next-venue replication — requires C26 ACCEPTANCE: PASS |
| **C28** | ⏸ **BLOCKED** | Portfolio capital allocation — requires C27 ACCEPTANCE: PASS |
| **C29** | ⏸ **BLOCKED** | Strict temporal holdout (multiyear) — requires C28 ACCEPTANCE: PASS |
| **C30** | ⏸ **BLOCKED** | Execution-realism stress — requires C29 ACCEPTANCE: PASS |
| **C31** | ⏸ **BLOCKED** | Forward-time holdout (newest window) — requires C30 ACCEPTANCE: PASS |
| **C32** | ⏸ **BLOCKED** | Next-venue replication axis — requires C31 ACCEPTANCE: PASS |

### C25 Live Status (from `bash scripts/status_c25.sh`)
- **Runner:** ALIVE (persistent, started 2026-11-29T13:47Z, 4 workers @ jobs=4)
- **Progress:**
  - `cost_base`: 16/16 ✅
  - `cost_taker`: 16/16 ✅
  - `cost_taker_funding`: 11/16 (5 pending: mexc/2024-2026YTD, bitget/2025-2026YTD)
  - `cost_stress`: 6/16 (10 pending: binance_um/2025-2026YTD, mexc/all, bitget/all)
- **Gate:** `C25 ACCEPTANCE: PENDING` — 15 missing cells, missing `cost_stress` verdict artifact
- **Next action:** Runner will complete remaining cells via `--resume`; no intervention needed

### Sequential Adjudication Chain Logic
```
C24(PASS) → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32+
           ↑       ↑       ↑       ↑       ↑       ↑       ↑
        RUNNING  BLOCKED  BLOCKED  BLOCKED  BLOCKED  BLOCKED  BLOCKED
```
- Each campaign **requires the prior campaign ACCEPTANCE: PASS** to launch cells
- C25 `cost_taker_funding` (PRIMARY arm) decides: **REOPENS** (edge survives) vs **NO_GO_ROBUST_TO_COST** (edge dies)
- If C25 = NO_GO: chain terminates at C25; "same-data fidelity work is CLOSED"
- If C25 = PASS: C26 unblocks → C27 → ... → C32

---

## IMMEDIATE NEXT ACTIONS FOR NEXT SESSION

### 1. MONITOR C25 TO COMPLETION (PRIORITY 1)
```bash
# Check live status (run repeatedly until gate shows PASS or NO_GO)
bash scripts/status_c25.sh

# If runner dies unexpectedly, restart:
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

**Do not launch C26 until C25 gate shows `C25 ACCEPTANCE: PASS` or final `NO_GO_ROBUST_TO_COST`.**

### 2. ON C25 COMPLETION — BRANCH IMMEDIATELY

#### BRANCH A: C25 ACCEPTANCE: PASS (edge survives cost/funding fidelity)
→ **LAUNCH C26 IMMEDIATELY**
```bash
# C26 prereg exists at research_state/c26_prereg_20261119T121500Z.json
# Verify C25 anchor available (c25_decision_verdict_cost_taker_funding_*.json has venue_totals)
PYTHONPATH=. .venv/bin/python scripts/run_c26_campaign.py --jobs 4 --resume
# Then verify:
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
bash scripts/status_c26.sh
```

#### BRANCH B: C25 NO_GO_ROBUST_TO_COST (edge dies at cost/funding fidelity)
→ **CHAIN TERMINATES AT C25**
- Record: `C1-C25 NO_GO ROBUST TO MARGIN AND COST`
- Same-data fidelity work is **CLOSED** per C25 decision rule
- Only remaining authorized paths (per C25 guardrails):
  1. **New-venue data acquisition** (C27 track) — but C27 prereg blocks on C26 PASS
  2. **Hyperliquid-native acquisition** — marked `CLOSED: FULL_283D_BLOCKED_BY_API_RETENTION`

**If Branch B: Next session must either (a) acknowledge terminal NO_GO and conclude, or (b) propose a NEW campaign with NEW hypothesis on NEW data (not the frozen spec) that does not depend on the dead chain.**

---

## BOTTLENECK ANALYSIS & REMOVAL

### Current Bottleneck
**Only one:** C25 has 15 cells remaining (~2-4 hours at current throughput). Runner is healthy, persistent, and making progress. **No action needed — let it finish.**

### Structural Bottleneck (if C25 = NO_GO)
The sequential `PASS` requirement creates a hard stop at the first NO_GO. C26-C32 preregs explicitly block on prior PASS.

**Removal options for future sessions (only if Branch B occurs):**
1. **New prereg with new hypothesis** — unfrozen signal path, new data venue, new spec
2. **C27 acquisition probe** — run `scripts/probe_c27_venue_acquisition.py` to check Bybit viability; if viable, could justify a C27-A campaign with modified blocking logic (but requires human authorization to override chain)
3. **Hyperliquid-native re-attempt** — currently `FULL_283D_BLOCKED_BY_API_RETENTION`; no path forward without API change

---

## VERIFICATION CHECKLIST FOR NEXT SESSION

Run these in order on session start:
```bash
# 1. Confirm C25 runner status
bash scripts/status_c25.sh

# 2. If C25 gate = PASS: launch C26
#    If C25 gate = NO_GO: read consolidated verdict, then decide Branch B path
#    If C25 gate = PENDING: wait/monitor; do NOT launch anything else

# 3. Verify environment
bash scripts/bootstrap_env.sh  # if venv missing
```

---

## KEY FILES TO REFERENCE

| File | Purpose |
|------|---------|
| `research_state/c25_prereg_20261119T045500Z.json` | C25 pre-registration (frozen config) |
| `research_state/c26_prereg_20261119T121500Z.json` | C26 pre-registration (ready if C25 PASS) |
| `scripts/run_c25_cost_fidelity_campaign.py` | C25 runner (currently alive) |
| `scripts/run_c25_durable.sh` | Persistent launcher for C25 |
| `scripts/verify_c25_focus_campaign.py` | C25 acceptance gate |
| `scripts/status_c25.sh` | Read-only status probe |
| `research_state/c25_decision_verdict_CONSOLIDATED_*.json` | Final verdict (written after all cells done) |

---

## COMMAND FOR NEXT SESSION START

```bash
# First thing: check C25 status
bash scripts/status_c25.sh

# Then follow BRANCH A or BRANCH B above based on gate output
```

---

**NO OTHER WORK IS AUTHORIZED UNTIL C25 GATE RESOLVES.** The heavy-work queue is single-threaded by design. Any attempt to launch C26-C32 before C25 PASS violates the pre-registration chain and produces invalid artifacts.

**End of handoff.** Next session resumes at the C25 gate.