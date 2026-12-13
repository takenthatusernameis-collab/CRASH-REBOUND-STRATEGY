#!/usr/bin/env bash
# One-shot, read-only C25 status probe. Never launches, never kills, never blocks.
# Usage: bash scripts/status_c25.sh
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY="$REPO/.venv/bin/python"
TS="20261119T045500Z"

echo "UTC: $(date -u +%Y-%m-%dT%H:%M:%SZ)"

echo "--- runner ---"
. "$REPO/scripts/runner_alive.sh"
if runner_alive "run_c25_cost_fidelity_campaign.py"; then
  echo "RUNNER: ALIVE"
  runner_ps "run_c25_cost_fidelity_campaign.py"
else
  echo "RUNNER: NOT ALIVE -> launch once with: background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true"
fi

echo "--- arm/venue/fold cells (a cell is DONE only when its ckpt exists) ---"
# Intra-cell progress: permutation/placebo draws checkpoint every 500 subsets
# (research_state/c25_draw_ckpts/). Without this, a healthy runner on a long
# cell reads as "0/16 cells" for hours and a session may kill it. Read-only.
# Fixed 2026-12-13 (#36, mirrors next_c25_action.sh): count chunks of ANY stage
# and report the NEWEST chunk (any stage) + same-VM age. Counting only perm
# froze at 74 in the placebo phase (2026-12-13T09:38Z) and clear_partials()
# deletes a finished cell's chunks, so count baselines are invalid stall tests.
perm_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_perm_' || true)"
placebo_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_placebo_' || true)"
chunks=$(( ${perm_chunks:-0} + ${placebo_chunks:-0} ))
newest_chunk="$(ls -t research_state/c25_draw_ckpts/ 2>/dev/null | grep -m1 'c25_partial_' || true)"
chunk_cell="$(printf '%s' "$newest_chunk" | grep -o 'c25_partial_[a-z]*_[a-z_]*_[a-z_]*_[0-9]*' | sed 's/^c25_partial_[a-z]*_//')"
chunk_age_min="unknown"
if [ -n "$newest_chunk" ]; then
  chunk_mtime="$(stat -c %Y "research_state/c25_draw_ckpts/$newest_chunk" 2>/dev/null || true)"
  case "$chunk_mtime" in *[!0-9]*|'') : ;; *) chunk_age_min=$(( ($(date +%s) - chunk_mtime) / 60 )) ;; esac
fi
echo "  draw chunks: total=${chunks} perm=${perm_chunks:-0} placebo=${placebo_chunks:-0} (${chunk_cell:-none})"
echo "  newest chunk: ${newest_chunk:-none} age=${chunk_age_min}m (same-VM; ALIVE + age>25m = investigate, never kill on age/elapsed alone)"
for arm in cost_base cost_taker cost_taker_funding cost_stress; do
  done=0
  for v in okx binance_um mexc bitget; do
    for f in 2023 2024 2025 2026YTD; do
      [ -f "research_state/c25_ckpt_${arm}_${v}_${f}_${TS}.json" ] && done=$((done + 1))
    done
  done
  echo "  ${arm}: ${done}/16"
done

echo "--- cost/funding inference (all arms; 20k/20k/2k floors) ---"
# One nice'd python pass over all 64 cells (2026-12-11 bottleneck removal):
# this used to spawn one python heredoc per existing checkpoint (~54 process
# starts at normal priority on saturated cores) to print identical lines.
if [ -x "$PY" ]; then
  nice -n 19 "$PY" - "$TS" <<'EOF' 2>/dev/null
import json, sys
ts = sys.argv[1]
for arm in ("cost_base", "cost_taker", "cost_taker_funding", "cost_stress"):
    for v in ("okx", "binance_um", "mexc", "bitget"):
        for f in ("2023", "2024", "2025", "2026YTD"):
            p = f"research_state/c25_ckpt_{arm}_{v}_{f}_{ts}.json"
            try:
                d = json.load(open(p))
            except FileNotFoundError:
                print(f"    {arm}/{v}/{f}: pending")
                continue
            except Exception:
                print(f"    {arm}/{v}/{f}: unreadable")
                continue
            if d.get("unavailable_funding"):
                print(f"    {d['arm']}/{d['venue']}/{d['fold']}: UNAVAILABLE_FUNDING")
            else:
                ep = d.get("episode") or {}
                print(f"    {d['arm']}/{d['venue']}/{d['fold']}: boot={(ep.get('episode_block_bootstrap') or {}).get('resamples')} "
                      f"perm={(ep.get('temporal_edge_permutation') or {}).get('draws')} "
                      f"placebo={((d.get('placebo') or {}).get('placebo') or {}).get('runs')}")
EOF
else
  for arm in cost_base cost_taker cost_taker_funding cost_stress; do
    for v in okx binance_um mexc bitget; do
      for f in 2023 2024 2025 2026YTD; do
        if [ -f "research_state/c25_ckpt_${arm}_${v}_${f}_${TS}.json" ]; then
          echo "    ${arm}/${v}/${f}: unreadable"
        else
          echo "    ${arm}/${v}/${f}: pending"
        fi
      done
    done
  done
fi

echo "--- artifacts ---"
for a in c25_prereg c25_decision_verdict_cost_base c25_decision_verdict_cost_taker \
         c25_decision_verdict_cost_taker_funding c25_decision_verdict_cost_stress \
         c25_decision_verdict_CONSOLIDATED; do
  [ -f "research_state/${a}_${TS}.json" ] && echo "  present: ${a}_${TS}.json" || echo "  missing: ${a}_${TS}.json"
done

echo "--- gate ---"
if [ -x "$PY" ] && [ -f scripts/verify_c25_focus_campaign.py ]; then
  nice -n 19 env PYTHONPATH=. "$PY" scripts/verify_c25_focus_campaign.py 2>&1 | head -8
else
  echo "  missing venv ($PY) or gate script; run: bash scripts/bootstrap_env.sh"
fi
