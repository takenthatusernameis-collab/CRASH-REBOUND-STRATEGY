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
# Fixed 2026-12-13 (#38, mirrors next_c25_action.sh): at a cell transition the
# newest surviving chunk is a future cell's git-tracked leftover (mtime = VM
# restore), so chunk age alone false-alarms (239m on a healthy runner at
# 10:21Z). Verdict also uses R-state worker busyness + last-cell-ckpt age;
# busy workers => NOT_STALLED regardless of chunk age.
perm_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_perm_' || true)"
placebo_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_placebo_' || true)"
chunks=$(( ${perm_chunks:-0} + ${placebo_chunks:-0} ))
newest_chunk="$(ls -t research_state/c25_draw_ckpts/ 2>/dev/null | grep -m1 'c25_partial_' || true)"
chunk_cell="$(printf '%s' "$newest_chunk" | grep -o 'c25_partial_[a-z]*_[a-z_]*_[a-z_]*_[0-9]*' | sed 's/^c25_partial_[a-z]*_//')"
chunk_age_min="unknown"
chunk_mtime=0
if [ -n "$newest_chunk" ]; then
  chunk_mtime="$(stat -c %Y "research_state/c25_draw_ckpts/$newest_chunk" 2>/dev/null || true)"
  case "$chunk_mtime" in *[!0-9]*|'') chunk_mtime=0 ;; *) chunk_age_min=$(( ($(date +%s) - chunk_mtime) / 60 )) ;; esac
fi
# #38: last completed cell ckpt age + worker busyness -> stall verdict.
last_ckpt="$(ls -t research_state/c25_ckpt_*_${TS}.json 2>/dev/null | head -1 || true)"
ckpt_age_min="unknown"
ckpt_mtime=0
if [ -n "$last_ckpt" ]; then
  ckpt_mtime="$(stat -c %Y "$last_ckpt" 2>/dev/null || true)"
  case "$ckpt_mtime" in *[!0-9]*|'') ckpt_mtime=0 ;; *) ckpt_age_min=$(( ($(date +%s) - ckpt_mtime) / 60 )) ;; esac
fi
chunk_note="in-flight cell"
if [ "$chunk_mtime" -le "$ckpt_mtime" ]; then
  chunk_note="STALE/future-cell leftover (predates last ckpt; not in-flight)"
fi
workers_busy="$(ps -eww -o stat=,comm=,args= 2>/dev/null \
  | awk -v pat="run_c25_cost_fidelity_campaign.py" \
      '$2 ~ /^python/ && index($0, pat) && $1 ~ /^R/ {n++} END {print n+0}')"
if ! runner_alive "run_c25_cost_fidelity_campaign.py"; then
  stall_verdict="RUNNER_DEAD"
elif [ "${workers_busy:-0}" -ge 1 ]; then
  stall_verdict="NOT_STALLED_WORKERS_BUSY"
elif [ "$chunk_age_min" != "unknown" ] && [ "$chunk_age_min" -le 25 ]; then
  stall_verdict="NOT_STALLED_CHUNK_FRESH"
else
  stall_verdict="INVESTIGATE_ALIVE_BUT_NO_BUSY_WORKERS_AND_CHUNK_STALE"
fi
echo "  draw chunks: total=${chunks} perm=${perm_chunks:-0} placebo=${placebo_chunks:-0} (${chunk_cell:-none})"
echo "  newest chunk: ${newest_chunk:-none} age=${chunk_age_min}m [${chunk_note}] last_ckpt_age=${ckpt_age_min}m workers_busy=${workers_busy:-0} verdict=${stall_verdict} (never kill on age/elapsed alone)"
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
