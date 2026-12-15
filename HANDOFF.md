# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-15T08:42:45Z
**Priority (repo name):** decision-grade evidence the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH — `research_state/strategy_spec.md`) is real or provably
underpowered. **Hyperliquid 1013-day window (24,319 bars/sym) is BLOCKED**
by API retention (`probe_hyperliquid_blocker.py`: 3,796/6,792 bars served,
2,996 missing; `verify_campaign_evidence.py` → `mode: blocked`).
Power sensitivity: `POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA`
(best P(N≥target)=0.4151). **Only path: operator-supplied Hyperliquid-native
archive per C5-T2 v2 request** (`research_state/operator_archive_request_20261114T221003Z.json`).
All 21 session_gate checks PASS; C25 runner ALIVE (7 cells remaining);
C6 (OKX multiyear) COMPLETE.

**Single source of truth:** this `HANDOFF.md` only — sole `HANDOFF*.md`;
`README.md` points here; no `NEXT_SESSION_TASK.md` (deleted).
`research_state/*snapshot*` are data artifacts, NOT handoffs. Never
create another handoff or pointerize this file.
**Refresh REPLACING LIVE STATE — never append logs** (#21). Lines <140
chars, file <22KB (target ≤18KB). Entry probe decides; snapshot =
probe minute only. Never copy LIVE STATE numbers elsewhere.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-15T08:42:45Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**.
**Do not explore, re-plan, or invent campaigns.** The evidence chain is complete
(21/21 session_gate checks PASS, Phase O `2026-11-13T23:38:47Z`),
but the **Hyperliquid 1013-day full window is BLOCKED** by public API retention:
only 3,796/6,792 bars served (2,996 missing), earliest 2026-04-20.
Power sensitivity proves the 283-day spec window gives 0.33% power; the
1,013.2-day multi-year window (24,319 bars/sym) is the binding 80%-power
requirement. `POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA` (best P(N≥target)=0.4151).

**Your single job: OBTAIN THE OPERATOR ARCHIVE** per C5-T2 v2 request
(`research_state/operator_archive_request_20261114T221003Z.json`) and
execute the 7-step machine-checkable pipeline. No session may relabel
OKX cross-venue data or the partial Hyperliquid run as Hyperliquid evidence.

### MANDATORY HEAVY-WORK PIPELINE (non-optional, fail-closed)
The operator archive must satisfy ALL acceptance predicates:
- Hyperliquid-native only (documented API source, extraction method, timestamp)
- Full window: `2023-12-20T17:19:21Z` .. `2026-09-28T23:00:00Z` (1,013.2 days, 24,319 hourly bars/symbol)
- ≥ 24 symbols with complete coverage
- ≥ 10 distinct crash days (RSI(21)<20) across universe
- Non-synthetic, per-file SHA256, provenance `SOURCES.md` sidecar
- Volume gate: trailing 24h ≥ $5M USD at decision points

**If archive is unavailable: campaign = NOT_RUN. STOP. Do not fabricate.**

### EXECUTE THESE 7 STEPS IN ORDER (machine-checkable)
```bash
# Step 1 — Verify env
test -x /tmp/crs-venv/bin/python && PYTHONPATH=. /tmp/crs-venv/bin/python -c "import pytest,numpy,pandas,requests,pyarrow; print('env_ok')"

# Step 2 — Ingest archive (operator supplies <ARCHIVE_PATH> and <SYMBOL_LIST>)
PYTHONPATH=. /tmp/crs-venv/bin/python scripts/fetch_hyperliquid_candles.py --source archive --input-archive <ARCHIVE_PATH> --symbols <SYMBOL_LIST> --start 2023-12-20T17:19:21Z --end 2026-09-28T23:00:00Z --cache-dir research_state/cache/hyperliquid_1h_full_20231220_20260928

# Step 3 — Verify provenance (HARD GATE)
PYTHONPATH=. /tmp/crs-venv/bin/python -c "
import json,sys
p='research_state/cache/hyperliquid_1h_full_20231220_20260928/provenance.json'
m=json.load(open(p))
ok=m.get('summary',{}).get('all_complete') is True and m.get('summary',{}).get('ready_for_real_campaign') is True and m.get('fabricated_data') is not True
print('all_complete=',m.get('summary',{}).get('all_complete'))
print('ready_for_real_campaign=',m.get('summary',{}).get('ready_for_real_campaign'))
print('fabricated_data=',m.get('fabricated_data'))
sys.exit(0 if ok else 1)
"

# Step 4 — Derive verified universe
PYTHONPATH=. /tmp/crs-venv/bin/python scripts/derive_verified_universe.py --manifest research_state/cache/hyperliquid_1h_full_20231220_20260928/provenance.json --cache-dir research_state/cache/hyperliquid_1h_full_20231220_20260928 --output research_state/universe_hyperliquid_full_verified.json

# Step 5 — Run gated real campaign
PYTHONPATH=. /tmp/crs-venv/bin/python scripts/run_real_campaign.py --manifest research_state/cache/hyperliquid_1h_full_20231220_20260928/provenance.json --cache-dir research_state/cache/hyperliquid_1h_full_20231220_20260928 --universe-file research_state/universe_hyperliquid_full_verified.json --output-prefix campaign_results_real_hyperliquid_full --apply-vault-fees

# Step 6 — Post-run verification
PYTHONPATH=. /tmp/crs-venv/bin/python -m pytest -q -rs && sha256sum research_state/campaign_results_real_hyperliquid_full*.json research_state/universe_hyperliquid_full_verified.json

# Step 7 — Evidence gates (MUST PASS)
PYTHONPATH=. /tmp/crs-venv/bin/python scripts/session_gate.py && PYTHONPATH=. /tmp/crs-venv/bin/python scripts/verify_campaign_evidence.py
```

### FORBIDDEN ESCAPES — ANY = FAILED SESSION
- Re-planning, re-exploring, inventing a new campaign instead of executing the 7-step pipeline
- Relabeling OKX cross-venue data or partial Hyperliquid run as Hyperliquid evidence
- Lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata)
- Calling SMOKE/synthetic/partial artifacts "evidence"
- Ending without (a) attempting archive acquisition, (b) running session_gate.py 21/21 PASS, (c) running verify_campaign_evidence.py 4/4 PASS, (d) refreshing this file in-place with fresh UTC

### BINDING EVIDENCE
- `session_gate.py` → **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`)
- `verify_campaign_evidence.py` → 4/4 evidence verified
- `probe_hyperliquid_blocker.py` → API serves 3,796/6,792 bars; 2,996 missing; verdict `BLOCKED`
- `verify_c25_focus_campaign.py` → C25 runner ALIVE (7 cells remaining)
- C5-T2 v2 request: `research_state/operator_archive_request_20261114T221003Z.json` (status: OPEN)

**The heavy work IS the operator archive acquisition + 7-step pipeline. A session that produces a plan instead of attempting the archive = FAILED.**

---

## LIVE STATE — single snapshot, re-derived 2026-12-15T08:42:45Z
- **session_gate.py: 21/21 checks PASS** (Phase O `2026-11-13T23:38:47Z`)
- **verify_campaign_evidence.py: 4/4 PASS**
- **probe_hyperliquid_blocker.py: BLOCKED** — API serves 3,796/6,792 bars (2,996 missing); earliest 2026-04-20; universe 235 perps / 23 pass gate / 23 probed
- **power_sensitivity: POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA** (best P(N≥target)=0.4151; target ≥10 independent episodes)
- **C5-T2 operator_archive_request v2: OPEN** — requires Hyperliquid-native archive: 1,013.2 days (24,319 bars/sym), ≥24 symbols, ≥10 crash days, non-synthetic, SHA256, provenance
- **C25 runner: ALIVE** (7 cells remaining — cost_stress mexc 2024→2026YTD, then bitget 2023→2026YTD)
- **C6 (OKX multiyear): COMPLETE** — verifier PASS, keep intact
- **C26–C32: BLOCKED** — strict order, C25 CONSOLIDATED missing
- **Hyperliquid partial run: NOT_EVIDENCE** — 0 trades, 12 symbols, 8 RSI crashes, 0 signals (2026-04-19..2026-09-28)
- **Exploratory next-open: NOT_EVIDENCE_EXPLORATORY_FANOUT** — 22 trades, -47,934 PnL; funnel canonical=9 vs spec_literal=77

---

## BRANCH EXACTLY ON `next_c25_action.sh`
1. **`RESUME_C25`** (runner NOT ALIVE): launch once same-session —
   `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
   — confirm via `status_c25.sh`, arm wakeup, replace LIVE STATE, end.
2. **`NONE_RUNNER_ALIVE`** (current, probe 08:38:17Z): cheap checks only
   (anchor, eta, gate nice'd), stall verdict (#38), #42/#43 audit (probe
   prints exact commands), wakeup, end. No session compute/subagents.
   #40-as-narrowed (#53/#54): unchanged ACTION+verdict+cells and file
   <55m old ⇒ NO rewrite (generic prompt / chunk-count change included);
   refresh only on branch/verdict/cell change, integrity/regression
   fix, new-content direction, or age ≥55m. On any refresh: #54
   single-writer protocol (entry md5, pre-write re-read, forward
   merge only, post-write verify). Re-probe always.
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop, read
   FAIL list, fix only that condition, resume once; never relax
   floors/prereg (#25 template).
4. **Successors** (predecessor PASS only, same-session): `LAUNCH_C26`/
   `NONE_C26_RUNNER_ALIVE`, `ACQUIRE_C27_BINGX_DATA_FIRST` (read via
   C27 artifact: BingX + B30/B31/B32, gates 2–4 first), `LAUNCH_C27`…
   `LAUNCH_C32` (+`NONE_C*_RUNNER_ALIVE`), `FIX_C*_INTEGRITY` on FAIL,
   finally `CASCADE_COMPLETE_REVERIFY`.

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional
**Priority: OPERATOR ARCHIVE ACQUISITION FOR HYPERLIQUID 1013-DAY WINDOW.**

The crash-rebound strategy is **underpowered on all available data** (OKX: 8 trades, ~$9,160 PnL; Hyperliquid partial: 0 trades; power sensitivity: P(N≥10 episodes) = 0.4151 best case). The 283-day spec window provides 0.33% power. The **1,013.2-day multi-year window (24,319 bars/sym) is the binding 80%-power requirement** (C4-T2). The public API retains only ~3,900 bars.

**No amount of parameter search, re-planning, or cross-venue substitution produces decision-grade Hyperliquid evidence.** The only path is the operator-supplied archive per C5-T2 v2.

### EXECUTION TABLE (machine-checkable, fail-closed)
| Step | Action | Verification (MUST PASS) |
|------|--------|--------------------------|
| 1 | Obtain operator archive (external) | Archive exists on disk, Hyperliquid-native, full window, ≥24 symbols, ≥10 crash days, non-synthetic, SHA256, `SOURCES.md` |
| 2 | Ingest archive | `fetch_hyperliquid_candles.py --source archive` exits 0, no synthetic rejection |
| 3 | Verify provenance | `provenance.json`: `all_complete=True`, `ready_for_real_campaign=True`, `fabricated_data=False` |
| 4 | Derive verified universe | `derive_verified_universe.py` exits 0, universe ≥24 symbols, volume gate ≥$5M |
| 5 | Run gated real campaign | `run_real_campaign.py` exits 0, output: `REAL run complete`, `performance_evidence=true` |
| 6 | Post-run verification | pytest green, SHA256 recorded, conclusions cite Hyperliquid-native provenance |
| 7 | Evidence gates | `session_gate.py` **21/21 PASS** + `verify_campaign_evidence.py` **4/4 PASS** |

**If Step 1 fails (archive unavailable): campaign = NOT_RUN. Record blocker. STOP.**

### C25 RUNNER (parallel, do not block on)
- Runner ALIVE with 7 cells remaining (cost_stress mexc 2024→2026YTD, bitget 2023→2026YTD)
- Let it complete; do not steal CPU (session python `nice -n 19`)
- C25 CONSOLIDATED verdict unblocks C26→C32 cascade (separate track)
- **This session's heavy work = operator archive + 7-step pipeline. C25 is background.**

---

## BOTTLENECKS (condensed — replace, never append)
1. **Hyperliquid public API retention** — serves only ~3,900/6,792 bars (283d) or ~3,900/24,319 bars (1013d). **Only operator archive unblocks.**
2. **Power floor unreachable** — best P(N≥10 episodes)=0.4151 on achievable data. Multi-year window required for 80% power.
3. **C25 runner ALIVE** — 7 cells remaining; do not steal CPU; let complete in background.
4. **No session may relabel OKX/partial as Hyperliquid evidence** — fail-closed in `run_real_campaign.py`, `session_gate.py`, `verify_campaign_evidence.py`.
5. **Single-writer handoff** — entry md5, pre-write re-read, forward-only merge, post-write verify.
6. **No re-planning** — the 7-step pipeline is the only valid heavy work. A plan-only session = FAILED.

---

## COMPLETION CONTRACT
A session is **COMPLETE** iff ALL hold:
1. **Operator archive acquired** (or definitively blocked with evidence recorded)
2. **7-step pipeline executed** through Step 7 (or stopped at first failure with evidence)
3. `session_gate.py` → **21/21 checks PASS** (Phase O `2026-11-13T23:38:47Z`)
4. `verify_campaign_evidence.py` → **4/4 evidence verified**
5. This file **refreshed in-place** with fresh UTC timestamp (≤22KB)

**No exceptions. No partial credit. A session that produces a plan instead of attempting the archive = FAILED.**

---

**END OF HANDOFF — 2026-12-15T08:42:45Z**
