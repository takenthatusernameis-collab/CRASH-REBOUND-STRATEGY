#!/usr/bin/env bash
# Session entry probe for the C25 -> C26 -> C27 heavy queue.
#
# Purpose: collapse "read the handoff, run three scripts, reason about the gate"
# into one command that prints exactly one ACTION line and, where possible, the
# exact command to run next. It never launches, never kills, never blocks, and
# never writes campaign state. It is safe to run at the top of every session.
#
# Two bottlenecks this file removes (fixed 2026-11-21T10:20Z):
#   1. It used to match "*ALIVE*" against the status line, so the string
#      "RUNNER: NOT ALIVE" was read as ALIVE and the probe told a fresh session
#      to do nothing while the runner was dead. Dead-runner detection now runs
#      first and matches the explicit NOT ALIVE token.
#   2. It used to derive pacing from scripts/eta_c25.sh, which exits 1 when the
#      durable venv is missing (every fresh CI job starts without .venv). That
#      made remaining=0 -> wake_after=0s and hid the real 48-cell backlog.
#      Remaining cells are now counted from on-disk checkpoints in pure bash, so
#      pacing and the resume decision work with or without a venv.
#   3. It used to derive runner liveness by running the whole status_c25.sh
#      (54 python heredocs + verifier at normal priority) and keeping only the
#      RUNNER line, then re-running both verifiers at normal priority — stealing
#      saturated cores from the ALIVE runner on every session entry. Liveness
#      now comes from runner_alive.sh directly (pure ps/awk), and only the two
#      gate greps + anchor run, all nice -n 19. Fixed 2026-12-11.
#   4. It used to prescribe wake_after=8h/4h, but the CI job ceiling is 360 min
#      (controller cutoff 355 min), so those wakeups could never fire and every
#      session armed a dead reminder believing a re-check was scheduled. Pacing
#      is now capped at <=55m; the durable scheduler is the CI */5 cron +
#      controller successor sessions, never the wakeup. Fixed 2026-12-11.
#   5. The successor cascade dead-ended after C26: with C25+C26 PASS it emitted
#      PROBE_AND_LAUNCH_C27 forever, C28+ had no branch, and it told successors
#      nothing about C27's missing KuCoin data precondition (the runner exits
#      instantly without cache+universe). The cascade below now walks
#      C26-single -> C27 (data-gated) -> C28-A -> ... -> C32-A -> complete.
#      Fixed 2026-12-12.
#   6. Stall signal counted ONLY perm chunks: it froze at 74 when the in-flight
#      cell finished perm 40/40 and entered placebo (2026-12-13T09:38Z), so the
#      handoff ">74 chunks" rule false-alarmed on a healthy runner. Chunks are
#      also deleted per finished cell (draw_checkpoint.clear_partials), invalidating
#      any cross-cell count baseline. Stall is now derived here from the newest
#      chunk of ANY stage (identity + same-VM mtime age). Fixed 2026-12-13.
#   7. The C27 branch still gated on KuCoin cache/universe paths the retention
#      decision proved unacquirable for 2023 (decision Bottleneck B32). It now
#      gates on the conditional BingX successor in
#      research_state/c27_retention_decision_20261212T203544Z.* (gates 1-4 at
#      C26 PASS; probe-only edit, no runner/verifier/prereg change, no compute).
#      Fixed 2026-12-13.
#   8. Stall/in-flight false alarm at cell transitions (2026-12-13T10:21Z,
#      Bottleneck #38): after clear_partials() deletes a finished cell's
#      chunks, the newest remaining chunk belongs to a NOT-YET-STARTED cell
#      (git-tracked leftover; mtime = VM restore/checkout), so the probe
#      reported that future cell as in_flight with age=239m on a healthy
#      runner (4 workers R @95% CPU). Stall now also uses worker state
#      (R-state matching python procs) + last-cell-ckpt age: busy workers =>
#      NOT_STALLED regardless of chunk age; in_flight is only the newest
#      chunk's cell when that chunk postdates the last completed cell ckpt.
#   9. The NONE_RUNNER_ALIVE emit still ordered an unconditional HANDOFF.md
#      LIVE STATE rewrite, contradicting anti-churn rule #40 (2026-12-13):
#      every branch-2 session rewrote numbers stale within ~15m, generating
#      checkpoint-commit churn while the runner did all real work. The emit
#      now orders the #40 rule (rewrite only on branch/verdict/cell change,
#      integrity fix, or age >=55m; re-probe always) PLUS a mandatory
#      successor-readiness audit, so a branch-2 session cannot exit free:
#      bash -n + py_compile the C26->C32-A chain, re-run the cheap
#      read-only verifiers (C6 PASS, C26 PENDING), nice -n 19 throughout.
#  10. That audit was blind to the C28-A..C32-A campaign runners (it compiled
#      only their verifiers + the C26/C27 runners) and to every status_*.sh
#      the cascade tells successors to run after launch (2026-12-14, #43):
#      a syntax break there would pass the branch-2 audit and only surface
#      at PASS->launch, forcing improvised fixes. Audit now also bash -n's
#      status_c26..c32.sh and py_compiles run_c28..c32_campaign.py (plus the
#      C25 runner/verifier as a sanity pair). Probe-only edit; never
#      imported by the runner. Expanded list verified passing 2026-12-14.
#  11. Two wrapper blind spots (2026-12-14, Bottlenecks #45/#46): (a) every
#      run_c{24..32}_durable.sh piped block-buffered python to tee, so the
#      run log sat stale for hours (C25 log mtime 23:39Z while workers busy
#      at 02:21Z) and sessions wasted probes distrusting it — wrappers now
#      exec `python -u` (wrapper-only; ALIVE process already exec'd, takes
#      effect next resume; no campaign code/floor touched). (b) The audit
#      bash-n'd run_c26..c32 wrappers but never run_c24/run_c25_durable.sh —
#      the exact script a RESUME_C25 launch executes — so a syntax break
#      there passed branch-2 audits and surfaced only at resume. Audit
#      list now includes both. Probe-only edit; never imported by runner.
#  12. Same blind-spot class recurred a third time (2026-12-14, #47): the
#      audit bash-n'd run_c24..c32 + status_c26..c32 but never status_c24/
#      status_c25.sh (the INVESTIGATE/launch-confirm scripts every session
#      is told to run) nor the entry scripts themselves (check_c25_anchor,
#      eta_c25, runner_alive, this probe), and py_compiled neither
#      run_c24_margin_fidelity_campaign.py nor verify_next_focus_campaign.py.
#      A syntax break there passed branch-2 audits and surfaced only when a
#      session needed it. Audit now covers all of them (bash-n 22/22,
#      py_compile 18/18). Probe-only edit; never imported by runner.
#  13. Same blind-spot class, fourth recurrence (2026-12-14, #48): the audit
#      never bash-n'd run_c25_okx_funding_durable.sh (its python calls also
#      lacked -u, unlike every run_c24..c32 wrapper) nor bootstrap_env.sh
#      (fresh-CI self-bootstrap every RESUME depends on), and py_compiled
#      neither the binding-evidence scripts every stage must re-run
#      (verify_campaign_evidence, probe_hyperliquid_blocker, session_gate)
#      nor the C27 gate-2 pair (fetch_mexc_perp_archive template +
#      derive_verified_universe). Audit now covers all of them (bash-n
#      24/24, py_compile 23/23); okx-funding wrapper now execs python -u.
#      Probe/wrapper-only edits; never imported by the runner.
#  14. Same blind-spot class, fifth recurrence (2026-12-14, #49): the audit
#      still used hand-enumerated file lists, so any script added after the
#      list was written (8 of 32 .sh, 86 of 109 .py today) silently escaped
#      it — the root cause behind #43/#46/#47/#48. The branch-2 audit emit
#      now globs scripts/*.sh + scripts/*.py, so new scripts are covered
#      automatically forever. Verified this session: bash -n 32/32,
#      py_compile 109/109, all pass. Probe-only edit; never imported by
#      the runner. Also #49: a duplicate HANDOFF_NEXT_SESSION.md (stale,
#      conflicting, told sessions to launch run_c25 directly while ALIVE)
#      was deleted — HANDOFF.md is again the sole HANDOFF*.md.
#  15. Successor NONE branches were a free exit (2026-12-16, #50): after C25
#      PASS, launch_or_none emitted NONE_C26..NONE_C32_RUNNER_ALIVE with one
#      line and none of the mandatory audit/gate/wake that branch-2 (#9)
#      imposes on NONE_RUNNER_ALIVE — so the first successor sessions could
#      exit having done nothing verifiable while their runner computed. The
#      NONE emit now carries the same mandatory successor-readiness audit +
#      session_gate + <=55m wakeup (C25 wake tier is void at PASS). Probe-only
#      edit; never imported by any runner; today's C25-PENDING path unchanged.
#
#  16. The NONE/pacing path was still C25-only (2026-12-17, #52): while C26 was the
#      active campaign (0/64 cells, first cell in perm with 2 chunks flushed) the
#      probe counted C25 cells/chunks/workers, so it printed remaining=0,
#      RUNNER_DEAD and wake_after=0s and could tell a future agent the heavy
#      campaign was finished or dead. Fixed by counting C26 ckpts
#      (c26_ckpt_*_20261119T121500Z.json) and c26_partial_* chunks in
#      research_state/c25_draw_ckpts/ and selecting the active campaign (C26 when
#      C25 PASS and C26 not PASS) for RUNNER/PROGRESS/STALL/PACING. Verified:
#      remaining=64, workers_busy=4, NOT_STALLED_WORKERS_BUSY, wake_after=55m.
#      Probe-only edit; never imported by the runner.
#
#  17. Fresh CI jobs start without .venv, so the probe could not run the
#      verifiers and fell through to RESUME_C25 even when C25 was complete
#      (64/64 ckpts incl. the 8 okx funding skips) and C26 was the active
#      campaign — a successor could relaunch a finished campaign and waste
#      the job window (2026-12-22). The dead-runner fallback now selects C26
#      when real_remaining==0 and c26_remaining>0 without a venv, counting
#      ckpts/skips in pure bash; verified in a copy with no .venv and with
#      the live repo (LAUNCH_C26/NONE_C26_RUNNER_ALIVE). Probe-only;
#      never imported by any runner.
#
# Usage: bash scripts/next_c25_action.sh
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY="$REPO/.venv/bin/python"
TS="20261119T045500Z"
C26_TS="20261119T121500Z"  # C26 prereg/checkpoint TS (run_c26_path_fidelity_campaign.py:80); do NOT reuse C25's TS here

echo "UTC: $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# Cheap liveness only (2026-12-11 bottleneck 3): do NOT run all of
# status_c25.sh just for this line. runner_alive.sh is pure ps/awk.
. "$REPO/scripts/runner_alive.sh"
if runner_alive "run_c25_cost_fidelity_campaign.py"; then
  runner_line="ALIVE"
else
  runner_line="NOT ALIVE"
fi
have_venv=0
[ -x "$PY" ] && have_venv=1

if [ "$have_venv" -eq 1 ]; then
  gate_c25="$(nice -n 19 env PYTHONPATH=. "$PY" scripts/verify_c25_focus_campaign.py 2>/dev/null | grep -m1 '^C25 ACCEPTANCE:')"
  gate_c26="$(nice -n 19 env PYTHONPATH=. "$PY" scripts/verify_c26_focus_campaign.py 2>/dev/null | grep -m1 '^C26 ACCEPTANCE:')"
  anchor="$(nice -n 19 bash scripts/check_c25_anchor.sh 2>/dev/null | grep -m1 '^ANCHOR:')"
else
  gate_c25=""
  gate_c26=""
  anchor=""
fi

# --- remaining cells, counted from checkpoints (no venv required) ------------
real_remaining=0
skipped=0
for arm in cost_base cost_taker cost_taker_funding cost_stress; do
  for v in okx binance_um mexc bitget; do
    for f in 2023 2024 2025 2026YTD; do
      ck="research_state/c25_ckpt_${arm}_${v}_${f}_${TS}.json"
      if [ -f "$ck" ]; then
        if grep -q '"unavailable_funding": true' "$ck" 2>/dev/null; then
          skipped=$((skipped + 1))
        fi
      else
        # okx has no realized funding history (OKX_FUNDING_BLOCKED_BY_API_RETENTION):
        # the two funding arms are instant UNAVAILABLE_FUNDING skips, not compute.
        if [ "$v" = "okx" ] && { [ "$arm" = "cost_taker_funding" ] || [ "$arm" = "cost_stress" ]; }; then
          skipped=$((skipped + 1))
        else
          real_remaining=$((real_remaining + 1))
        fi
      fi
    done
  done
done

# C26 active-campaign counts (4 arms x 4 venues x 4 folds = 64 cells).
# Fixed 2026-12-17: the probe derived pacing/workers/STALL from C25, so while
# C26 ran (0/64 cells, first cell in perm) it printed remaining=0 +
# RUNNER_DEAD + wake_after=0s and could tell a future agent the heavy campaign
# was finished. C26 cell ckpts and c26_partial_* draw chunks live in the same
# research_state/c25_draw_ckpts/ dir (draw_checkpoint.py always writes there).
c26_remaining=0
for arm in path_base path_funding_trade path_intrabar_adverse_first path_intrabar_combined; do
  for v in okx binance_um mexc bitget; do
    for f in 2023 2024 2025 2026YTD; do
      [ -f "research_state/c26_ckpt_${arm}_${v}_${f}_${C26_TS}.json" ] || c26_remaining=$((c26_remaining + 1))
    done
  done
done
c26_perm_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c26_partial_perm_' || true)"
c26_placebo_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c26_partial_placebo_' || true)"
c26_inflight_chunks=$(( ${c26_perm_chunks:-0} + ${c26_placebo_chunks:-0} ))
c26_newest_chunk="$(ls -t research_state/c25_draw_ckpts/ 2>/dev/null | grep -m1 'c26_partial_' || true)"
c26_chunk_cell="$(printf '%s' "$c26_newest_chunk" | grep -o 'c26_partial_[a-z]*_[a-z_]*_[a-z_]*_[0-9]*' | sed 's/^c26_partial_[a-z]*_//')"
c26_chunk_age_min="unknown"
c26_chunk_mtime=0
if [ -n "$c26_newest_chunk" ]; then
  c26_chunk_mtime="$(stat -c %Y "research_state/c25_draw_ckpts/$c26_newest_chunk" 2>/dev/null || true)"
  case "$c26_chunk_mtime" in *[!0-9]*|'') c26_chunk_mtime=0 ;; *) c26_chunk_age_min=$(( ($(date +%s) - c26_chunk_mtime) / 60 )) ;; esac
fi
c26_last_ckpt="$(ls -t research_state/c26_ckpt_*_${C26_TS}.json 2>/dev/null | head -1 || true)"
c26_ckpt_age_min="unknown"
c26_ckpt_mtime=0
if [ -n "$c26_last_ckpt" ]; then
  c26_ckpt_mtime="$(stat -c %Y "$c26_last_ckpt" 2>/dev/null || true)"
  case "$c26_ckpt_mtime" in *[!0-9]*|'') c26_ckpt_mtime=0 ;; *) c26_ckpt_age_min=$(( ($(date +%s) - c26_ckpt_mtime) / 60 )) ;; esac
fi
# C26 inference-usability (under-counted cell) count, using the same criterion
# as run_c26_path_fidelity_campaign.py:_cell_inference_usable: a cell whose
# recorded permutation is below the 20000-draw floor and is not a complete exact
# enumeration must be redone even though its checkpoint exists. The old probe
# counted only MISSING checkpoints, so it printed remaining=0 while 24 cells
# (5 primary being redone by the alive runner + 19 descriptive for the all-arms
# resume) still needed redo — an anti-avoidance hole. Fixed 2026-12-25T01:22Z.
c26_under=0
if [ -x "$PY" ] || command -v python3 >/dev/null 2>&1; then
  c26_py="$PY"
  [ -x "$c26_py" ] || c26_py="python3"
  c26_under="$("$c26_py" - <<'PY' 2>/dev/null || echo 0
import json, pathlib
TS = "20261119T121500Z"
ARMS = ["path_base", "path_funding_trade", "path_intrabar_adverse_first", "path_intrabar_combined"]
VENUES = ["okx", "binance_um", "mexc", "bitget"]
FOLDS = ["2023", "2024", "2025", "2026YTD"]
def usable(ck):
    if ck.get("unavailable_funding"):
        return True
    ep = ck.get("episode") or {}
    perm = ep.get("temporal_edge_permutation") or {}
    d = perm.get("draws_evaluated")
    dist = perm.get("distinct_possible_draws")
    mode = perm.get("mode") or ""
    exact = (mode.startswith("exact_enumeration") and isinstance(dist, int)
            and d is not None and int(d) == dist)
    return (d is not None and int(d) >= 20000) or exact
n = 0
for a in ARMS:
    for v in VENUES:
        for f in FOLDS:
            p = pathlib.Path(f"research_state/c26_ckpt_{a}_{v}_{f}_{TS}.json")
            if p.exists():
                try:
                    if not usable(json.loads(p.read_text())):
                        n += 1
                except Exception:
                    n += 1
print(n)
PY
)"
fi
if [ -n "$c26_chunk_cell" ] && [ "$c26_chunk_mtime" -gt "$c26_ckpt_mtime" ]; then
  c26_inflight_cell="$c26_chunk_cell"
else
  c26_inflight_cell="transition(first_chunk_pending_or_stale_chunks_only)"
fi
c26_workers_busy="$(ps -eww -o stat=,comm=,args= 2>/dev/null \
  | awk -v pat="run_c26_path_fidelity_campaign.py" \
      '$2 ~ /^python/ && index($0, pat) && $1 ~ /^R/ {n++} END {print n+0}')"
if runner_alive "run_c26_path_fidelity_campaign.py --jobs"; then
  c26_runner_line="ALIVE"
else
  c26_runner_line="NOT ALIVE"
fi
if [ "$c26_runner_line" != "ALIVE" ]; then
  c26_stall_verdict="RUNNER_DEAD"
elif [ "${c26_workers_busy:-0}" -ge 1 ]; then
  c26_stall_verdict="NOT_STALLED_WORKERS_BUSY"
elif [ "$c26_chunk_age_min" != "unknown" ] && [ "$c26_chunk_age_min" -le 25 ]; then
  c26_stall_verdict="NOT_STALLED_CHUNK_FRESH"
else
  c26_stall_verdict="INVESTIGATE_ALIVE_BUT_NO_BUSY_WORKERS_AND_CHUNK_STALE"
fi

# In-flight draw chunks (research_state/c25_draw_ckpts/) are a finer progress
# signal than cell checkpoints: a cell mid-permutation has no cell ckpt yet.
# Fixed 2026-12-13 (#36, header item 6): count chunks of ANY stage (perm +
# placebo), take in_flight from the NEWEST chunk overall, and report its
# same-VM mtime age. The old perm-only count froze in the placebo phase and
# clear_partials() deletes a finished cell's chunks, so no count baseline
# survives a stage/cell boundary — age+identity is the stall signal.
# Newest-by-mtime (ls -t) also keeps the 2026-12-10 fix (never alphabetical).
perm_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_perm_' || true)"
placebo_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_placebo_' || true)"
inflight_chunks=$(( ${perm_chunks:-0} + ${placebo_chunks:-0} ))
newest_chunk="$(ls -t research_state/c25_draw_ckpts/ 2>/dev/null | grep -m1 'c25_partial_' || true)"
chunk_cell="$(printf '%s' "$newest_chunk" | grep -o 'c25_partial_[a-z]*_[a-z_]*_[a-z_]*_[0-9]*' | sed 's/^c25_partial_[a-z]*_//')"
chunk_age_min="unknown"
chunk_mtime=0
if [ -n "$newest_chunk" ]; then
  chunk_mtime="$(stat -c %Y "research_state/c25_draw_ckpts/$newest_chunk" 2>/dev/null || true)"
  case "$chunk_mtime" in *[!0-9]*|'') chunk_mtime=0 ;; *) chunk_age_min=$(( ($(date +%s) - chunk_mtime) / 60 )) ;; esac
fi
# Fixed 2026-12-13 (#38): the newest chunk overall is NOT necessarily the
# in-flight cell. At a cell transition clear_partials() has just deleted the
# finished cell's chunks, so the newest survivor is a future cell's leftover
# (mtime = VM restore). The in-flight cell is the newest chunk's cell ONLY
# when that chunk postdates the last completed cell checkpoint; otherwise
# the runner is between cells (first chunk of the new cell not yet flushed).
last_ckpt="$(ls -t research_state/c25_ckpt_*_${TS}.json 2>/dev/null | head -1 || true)"
ckpt_age_min="unknown"
ckpt_mtime=0
if [ -n "$last_ckpt" ]; then
  ckpt_mtime="$(stat -c %Y "$last_ckpt" 2>/dev/null || true)"
  case "$ckpt_mtime" in *[!0-9]*|'') ckpt_mtime=0 ;; *) ckpt_age_min=$(( ($(date +%s) - ckpt_mtime) / 60 )) ;; esac
fi
if [ -n "$chunk_cell" ] && [ "$chunk_mtime" -gt "$ckpt_mtime" ]; then
  inflight_cell="$chunk_cell"
else
  inflight_cell="transition(first_chunk_pending_or_stale_chunks_only)"
fi
# Worker busyness: R-state real-python procs running this campaign (the
# parent sits Sl waiting on pool.map; its workers go R while computing).
# Busy workers override chunk age: a long chunk age with R workers is the
# transition/stale-chunk artifact above, never a stall.
workers_busy="$(ps -eww -o stat=,comm=,args= 2>/dev/null \
  | awk -v pat="run_c25_cost_fidelity_campaign.py" \
      '$2 ~ /^python/ && index($0, pat) && $1 ~ /^R/ {n++} END {print n+0}')"
if [ "$runner_line" != "ALIVE" ]; then
  stall_verdict="RUNNER_DEAD"
elif [ "${workers_busy:-0}" -ge 1 ]; then
  stall_verdict="NOT_STALLED_WORKERS_BUSY"
elif [ "$chunk_age_min" != "unknown" ] && [ "$chunk_age_min" -le 25 ]; then
  stall_verdict="NOT_STALLED_CHUNK_FRESH"
else
  stall_verdict="INVESTIGATE_ALIVE_BUT_NO_BUSY_WORKERS_AND_CHUNK_STALE"
fi

# Active campaign for the RUNNER/PROGRESS/STALL/PACING display: C26 once C25
# has PASSed and C26 is not yet PASS (the heavy current campaign); otherwise C25.
# Fixed 2026-12-17 so the probe cannot print remaining=0 / RUNNER_DEAD while
# C26 is 0/64 and progressing.
if [[ "$gate_c25" == *"ACCEPTANCE: PASS"* && "$gate_c26" != *"ACCEPTANCE: PASS"* ]]; then
  active_campaign="C26"
  active_runner="$c26_runner_line"; active_workers="$c26_workers_busy"
  if [ "${c26_under:-0}" -gt 0 ]; then active_remaining=$(( c26_remaining + c26_under ));
  else active_remaining="$c26_remaining"; fi
  active_chunks="$c26_inflight_chunks"
  active_newest="$c26_newest_chunk"; active_chunk_age="$c26_chunk_age_min"
  active_last_ckpt_age="$c26_ckpt_age_min"; active_inflight="$c26_inflight_cell"
  active_stall="$c26_stall_verdict"
elif [ "$have_venv" -eq 0 ] && [ "$real_remaining" -eq 0 ] && [ "$c26_remaining" -gt 0 ]; then
  # Fresh job without .venv: C25 checkpoints cover all 64 cells (okx funding
  # arms are the 8 recorded skips) and C26 is still PENDING, so C26 is the
  # active campaign for display/pacing even though the verifier cannot run.
  active_campaign="C26"
  active_runner="$c26_runner_line"; active_workers="$c26_workers_busy"
  if [ "${c26_under:-0}" -gt 0 ]; then active_remaining=$(( c26_remaining + c26_under ));
  else active_remaining="$c26_remaining"; fi
  active_chunks="$c26_inflight_chunks"
  active_newest="$c26_newest_chunk"; active_chunk_age="$c26_chunk_age_min"
  active_last_ckpt_age="$c26_ckpt_age_min"; active_inflight="$c26_inflight_cell"
  active_stall="$c26_stall_verdict"
else
  active_campaign="C25"
  active_runner="$runner_line"; active_workers="$workers_busy"
  active_remaining="$real_remaining"; active_chunks="$inflight_chunks"
  active_newest="$newest_chunk"; active_chunk_age="$chunk_age_min"
  active_last_ckpt_age="$ckpt_age_min"; active_inflight="$inflight_cell"
  active_stall="$stall_verdict"
fi

echo "RUNNER: ${active_runner:-UNKNOWN} (active campaign ${active_campaign})"
echo "GATE:   ${gate_c25:-C25 ACCEPTANCE: UNKNOWN$([ "$have_venv" -eq 1 ] || echo ' (no venv)')}"
echo "GATE:   ${gate_c26:-C26 ACCEPTANCE: UNKNOWN}"
if [ -n "$anchor" ]; then
  echo "ANCHOR: ${anchor#ANCHOR: }"
elif [ "$have_venv" -eq 1 ]; then
  echo "ANCHOR: UNKNOWN"
else
  echo "ANCHOR: UNKNOWN (no venv; bootstrap to enable the anchor check)"
fi
echo "PROGRESS: remaining=${active_remaining} skipped_unavailable_funding=${skipped} draw_chunks_on_disk=${active_chunks} c26_under=${c26_under:-0} (c25_perm=${perm_chunks:-0} c25_placebo=${placebo_chunks:-0} c26_perm=${c26_perm_chunks:-0} c26_placebo=${c26_placebo_chunks:-0}) in_flight=${active_inflight:-none} newest_chunk_cell=${c26_chunk_cell:-${chunk_cell:-none}} (basis ${active_campaign})"
echo "STALL: newest_chunk=${active_newest:-none} age=${active_chunk_age}m last_ckpt_age=${active_last_ckpt_age}m workers_busy=${active_workers:-0} verdict=${active_stall} (basis ${active_campaign}; same-VM mtimes; verdict=INVESTIGATE_* + ALIVE => status_c26.sh/ps, never kill on age/elapsed alone; NOT_STALLED_* = proceed)"

# --- pacing -------------------------------------------------------------------
# The tier is derived from ground truth (remaining cells), never from a guess.
# wake_after is capped at <=55m: the CI job ceiling is 360 min (controller cutoff
# 355 min incl. 5-min checkpoint reserve), so the old 8h/4h tiers could never
# fire inside the job that armed them. The durable re-check scheduler is the
# CI */5 * * * * cron + controller successor sessions; a wakeup here is only a
# same-session courtesy and must stay well inside the remaining job budget.
wake_after="55m"
wake_why=">6 cells left; re-check <=55m (360-min job ceiling caps pacing; CI cron is the durable scheduler)"
if [ "$active_remaining" -eq 0 ]; then
  wake_after="0s"
  wake_why="no real cells left in ${active_campaign}; act in this turn, do not suspend"
elif [ "$active_remaining" -le 2 ]; then
  wake_after="30m"
  wake_why="<=2 cells left in ${active_campaign}; re-check <=30m to catch the gate near PASS (CI cron is the durable scheduler)"
elif [ "$active_remaining" -le 6 ]; then
  wake_after="45m"
  wake_why="<=6 cells left in ${active_campaign}; re-check <=45m (CI cron is the durable scheduler)"
fi

echo "PACING: remaining=${active_remaining} draw_chunks=${active_chunks} wake_after=${wake_after} (${wake_why})"

emit() {
  echo "ACTION: $1"
  shift
  for line in "$@"; do echo "$line"; done
  exit 0
}

# --- successor cascade (C26 -> C32-A), entered only on predecessor PASS -------
# Fixed 2026-12-12: the old probe dead-ended in this block. With C25+C26 PASS it
# emitted PROBE_AND_LAUNCH_C27 forever (even after C27 PASS), C28+ had no branch
# at all, and the fall-through below would have told successors to RESUME_C25.
# Later gates are computed lazily (nice'd, read-only) only after every
# predecessor PASSes, so today's C25-PENDING entry stays exactly as cheap.
# The C27 branch also gained the data precondition it lacked: run_c27 exits
# immediately without its venue cache+universe. Its content is now the BingX
# successor gates of c27_retention_decision_20261212T203544Z.* (header item 7).
state_of() {  # $1 = raw "Cx ACCEPTANCE: ..." line -> PASS/FAIL/PENDING/UNKNOWN
  case "$1" in
    *"ACCEPTANCE: PASS"*) echo PASS ;;
    *"ACCEPTANCE: FAIL"*) echo FAIL ;;
    *"ACCEPTANCE: PENDING"*) echo PENDING ;;
    *) echo UNKNOWN ;;
  esac
}
gate_of() {  # $@ = verifier argv (after python); nice'd, read-only
  state_of "$(nice -n 19 env PYTHONPATH=. "$PY" "$@" 2>/dev/null | grep -m1 'ACCEPTANCE:' || true)"
}
launch_or_none() {  # $1 stage, $2 runner ps pattern, $3 launch cmd, $4 status cmd
  if runner_alive "$2"; then
    emit "NONE_$1_RUNNER_ALIVE" \
      "  Do not relaunch, do not kill, do not start the successor. Checkpoint progress is the only state." \
      "  Mandatory successor-readiness audit (nice -n 19, read-only; NONE is NOT a free exit — skipping it = FAILED session):" \
      "    for f in scripts/*.sh; do bash -n \"\$f\" || echo \"BASHN FAIL \$f\"; done" \
      "    nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL" \
      "    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)" \
      "  Then arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session."
  else
    emit "LAUNCH_$1" \
      "  background_process start command=\"$3\" persistent=true" \
      "  then: bash $4"
  fi
}

case "$gate_c25" in
  *"ACCEPTANCE: FAIL"*)
    emit "FIX_C25_INTEGRITY" \
      "  PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py" \
      "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
    ;;
  *"ACCEPTANCE: PASS"*)
    c26_state="$(state_of "$gate_c26")"
    if [ "$c26_state" = FAIL ]; then
      if [ "$c26_runner_line" = "ALIVE" ] && [ "${c26_under:-0}" -gt 0 ]; then
        emit "NONE_C26_RUNNER_ALIVE_REDO" \
          "  The alive C26 runner is redoing under-counted cells; DO NOT relaunch, kill, or start a second runner. Verify its live cmdline with: ps -ef | grep run_c26_path_fidelity_campaign.py. The durable all-arms resume is --jobs 4 --resume with NO --arms. If it is the all-arms resume, it is working through all 21 under-counted cell-arm pairs (4 path_base + 5 path_funding_trade + 7 path_intrabar_adverse_first + 5 path_intrabar_combined) and will write all four verdicts + CONSOLIDATED when done. If it is a primary-only --arms variant, let it finish the primary redos, then when it exits and c26_under>0 launch exactly one all-arms resume." \
          "  Let it finish. Do NOT launch a second all-arms resume while any C26 runner is alive. Re-probe until the runner is NOT ALIVE; if c26_under>0 then, launch exactly one all-arms resume: PYTHONPATH=. .venv/bin/python -u scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume (no --arms restriction) — it redoes any remaining under-counted cells and rewrites all four verdicts + CONSOLIDATED (valid cells are never re-run)." \
          "  Re-probe when it prints completion or the log stalls >55m. Only after verify_c26_focus_campaign.py -> C26 ACCEPTANCE: PASS may cascade to C27." \
          "  Mandatory successor-readiness audit (nice -n 19, read-only): for f in scripts/*.sh; do bash -n \"\$f\" || echo \"BASHN FAIL \$f\"; done; .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL; .venv/bin/python scripts/session_gate.py (must end 21/21 checks passed — DONE)." \
          "  Arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session."
      elif [ "${c26_under:-0}" -gt 0 ] && [ "$c26_runner_line" = "NOT ALIVE" ]; then
        emit "LAUNCH_C26_RESUME" \
          "  The canonical C26 runner is NOT ALIVE with ${c26_under} under-counted cell-arm pair(s) (inference draws below floor). The fix is one all-arms durable resume — it redoes only under-counted cells (valid cells are never re-run) and rewrites all four verdicts + CONSOLIDATED. Never force PASS (see HANDOFF.md)." \
          "  background_process start command=\"bash scripts/run_c26_durable.sh\" persistent=true" \
          "  then: bash scripts/status_c26.sh" \
          "  The wrapper bootstraps .venv if absent, refuses a duplicate, and execs --jobs 4 --resume with no --arms. Only when C26 ACCEPTANCE: PASS AND c26_under=0 may cascade to C27-T1." \
          "  Mandatory successor-readiness audit (nice -n 19, read-only): for f in scripts/*.sh; do bash -n \"\$f\" || echo \"BASHN FAIL \$f\"; done; .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL; .venv/bin/python scripts/session_gate.py (must end 21/21 checks passed)." \
          "  Arm your OWN wakeup <=55m (mandatory), re-probe when it prints completion or the log/chunk stream stalls >55m, and END cleanly. Do NOT busy-wait in-session."
      else
        emit "FIX_C26_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
      fi
    fi
    if [ "$c26_state" != PASS ]; then
      launch_or_none C26 "run_c26_path_fidelity_campaign.py --jobs" \
        "bash scripts/run_c26_durable.sh" "scripts/status_c26.sh"
    fi
    # C26 can PASS on primary floors while descriptive cells remain under-counted
    # (the verifier only enforces the PRIMARY arm's draw floors). Never cascade to
    # C27 in that state: redo the under-counted cells with one all-arms resume
    # first, then re-probe. Fixed 2026-12-25T01:24Z.
    if [ "$c26_state" = PASS ] && [ "${c26_under:-0}" -gt 0 ] && [ "$c26_runner_line" != "ALIVE" ]; then
      emit "C26_PASS_BUT_UNDER_COUNTED_REDO" \
        "  The C26 verifier PASSes on primary floors, but ${c26_under} cell-arm pair(s) are still under-counted (descriptive). Do not cascade to C27." \
        "  Launch exactly one all-arms resume: PYTHONPATH=. .venv/bin/python -u scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume (no --arms restriction); it redoes the under-counted cells and rewrites all four verdicts + CONSOLIDATED. Then re-probe; only when c26_under=0 and C26 ACCEPTANCE: PASS may cascade to C27." \
        "  Mandatory successor-readiness audit (nice -n 19, read-only): for f in scripts/*.sh; do bash -n \"\$f\" || echo \"BASHN FAIL \$f\"; done; .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL; .venv/bin/python scripts/session_gate.py (must end 21/21 checks passed — DONE)." \
        "  Arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session."
    fi
    # C26 PASS -> C27 (data precondition first: cache dir + verified universe)
    c27_state="$(gate_of scripts/verify_c27_focus_campaign.py)"
    case "$c27_state" in
      FAIL)
        emit "FIX_C27_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C28-A below
      *)
        # B32 probe leg fixed 2026-12-13 (header item 7): gate on the BingX
        # successor cache, not the KuCoin paths the retention decision proved
        # unacquirable for 2023. Content: gates 1-4 of
        # research_state/c27_retention_decision_20261212T203544Z.* — this emit
        # authorizes acquisition/change-set work at C26 PASS, never compute.
        if ! ls -d research_state/cache/bingx_1h_* >/dev/null 2>&1; then
          emit "ACQUIRE_C27_BINGX_DATA_FIRST" \
            "  No BingX perp cache yet (research_state/cache/bingx_1h_<window>/candles + provenance.json)." \
            "  Execute c27_retention_decision_20261212T203544Z.* gates 1-4 AT C26 PASS, in order:" \
            "  (2) scripts/fetch_bingx_perp_archive.py (modeled on fetch_mexc_perp_archive.py), then" \
            "      derive_verified_universe.py --require-complete-manifest; first_continuous_bar from" \
            "      coverage/provenance only. No history reaching 2024 => STOP, record BingX blocker" \
            "      closeout. NEVER substitute spot, never trim folds silently, never edit a prereg." \
            "  (3) ONE pre-compute change-set (B30 anchor determinism re-run, B31 PRIMARY/REOPENS fix," \
            "      BingX loader + recorded taker bps, FOLDS 2024PARTIAL/2025/2026YTD, new TS," \
            "      test_c27_campaign.py); (4) tests + session_gate 21/21 nice'd, zero cells; (5) launch." \
            "  KuCoin/2023 prereg stays CLOSED untouched; do not re-probe retention or re-draft."
        fi
        launch_or_none C27 "run_c27_campaign.py --jobs" \
          "bash scripts/run_c27_durable.sh" "scripts/status_c27.sh"
        ;;
    esac
    # C27 PASS -> C28-A
    c28_state="$(gate_of scripts/verify_c28_focus_campaign.py --direction c28-a)"
    case "$c28_state" in
      FAIL)
        emit "FIX_C28_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C29-A below
      *)
        launch_or_none C28 "run_c28_campaign.py --direction c28-a --jobs" \
          "bash scripts/run_c28_durable.sh --direction c28-a" "scripts/status_c28.sh --direction c28-a"
        ;;
    esac
    # C28-A PASS -> C29-A
    c29_state="$(gate_of scripts/verify_c29_focus_campaign.py --direction c29-a)"
    case "$c29_state" in
      FAIL)
        emit "FIX_C29_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C30-A below
      *)
        launch_or_none C29 "run_c29_campaign.py --direction c29-a --jobs" \
          "bash scripts/run_c29_durable.sh --direction c29-a" "scripts/status_c29.sh --direction c29-a"
        ;;
    esac
    # C29-A PASS -> C30-A
    c30_state="$(gate_of scripts/verify_c30_focus_campaign.py --direction c30-a)"
    case "$c30_state" in
      FAIL)
        emit "FIX_C30_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C31-A below
      *)
        launch_or_none C30 "run_c30_campaign.py --direction c30-a --jobs" \
          "bash scripts/run_c30_durable.sh --direction c30-a" "scripts/status_c30.sh --direction c30-a"
        ;;
    esac
    # C30-A PASS -> C31-A
    c31_state="$(gate_of scripts/verify_c31_focus_campaign.py --direction c31-a)"
    case "$c31_state" in
      FAIL)
        emit "FIX_C31_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C32-A below
      *)
        launch_or_none C31 "run_c31_campaign.py --direction c31-a --jobs" \
          "bash scripts/run_c31_durable.sh --direction c31-a" "scripts/status_c31.sh --direction c31-a"
        ;;
    esac
    # C31-A PASS -> C32-A; C32-A PASS -> cascade complete (re-verify, relaunch nothing)
    c32_state="$(gate_of scripts/verify_c32_focus_campaign.py --direction c32-a)"
    case "$c32_state" in
      FAIL)
        emit "FIX_C32_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS)
        emit "CASCADE_COMPLETE_REVERIFY" \
          "  PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py" \
          "  then refresh HANDOFF.md in place; relaunch nothing."
        ;;
      *)
        launch_or_none C32 "run_c32_campaign.py --direction c32-a --jobs" \
          "bash scripts/run_c32_durable.sh --direction c32-a" "scripts/status_c32.sh --direction c32-a"
        ;;
    esac
    ;;
esac

if [[ "$anchor" == *"MISMATCH"* ]]; then
  emit "P0_STOP_ANCHOR_MISMATCH" \
    "  bash scripts/check_c25_anchor.sh" \
    "  record evidence, stop the battery, fix the cause, resume once. Never relax floors or edit the prereg."
fi

# Dead runner first: "NOT ALIVE" contains the substring "ALIVE", so the old
# ordering silently swallowed every resume.
if [[ "$runner_line" == *"NOT ALIVE"* && "$have_venv" -eq 0 && "$real_remaining" -eq 0 && "$c26_remaining" -gt 0 ]]; then
  # Fresh job without .venv, C25 complete (64/64 ckpts or okx funding skips),
  # C26 still PENDING: the active campaign is C26. Do not relaunch C25.
  if runner_alive "run_c26_path_fidelity_campaign.py --jobs"; then
    emit "NONE_C26_RUNNER_ALIVE" \
      "  Do not relaunch, do not kill, do not start C27-C32. Checkpoint progress is the only state." \
      "  Bootstrap .venv if absent, then run the mandatory successor-readiness audit" \
      "    for f in scripts/*.sh; do bash -n \"\$f\" || echo \"BASHN FAIL \$f\"; done" \
      "    nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL" \
      "    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)" \
      "  Then arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly."
  else
    emit "LAUNCH_C26" \
      "  background_process start command=\"bash scripts/run_c26_durable.sh\" persistent=true" \
      "  then: bash scripts/status_c26.sh"
  fi
fi

if [[ "$runner_line" == *"NOT ALIVE"* ]]; then
  if [ "$have_venv" -eq 0 ]; then
    emit "RESUME_C25" \
      "  .venv is missing (fresh CI job). run_c25_durable.sh now bootstraps it:" \
      "  background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true" \
      "  then: bash scripts/status_c25.sh" \
      "  NOTE: if C25 is complete (64/64 ckpts or okx funding skips) and C26 is PENDING, use the C26 branch above / bootstrap .venv first; this RESUME_C25 line is the stale-campaign fallback."
  fi
  emit "RESUME_C25" \
    "  background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true" \
    "  then: bash scripts/status_c25.sh" \
    "  NOTE: if C25 is complete (64/64 ckpts or okx funding skips) and C26 is PENDING, bootstrap .venv and use the C26 branch above."
fi

if [[ "$runner_line" == *"ALIVE"* ]]; then
  emit "NONE_RUNNER_ALIVE" \
    "  The durable runner is the progress engine; do NOT relaunch/kill/start C26-C27/add CPU work." \
    "  Cheap checks only (all nice -n 19): bash scripts/check_c25_anchor.sh ; bash scripts/eta_c25.sh ; PYTHONPATH=. .venv/bin/python scripts/session_gate.py" \
    "  Stall = STALL verdict line (#38): NOT_STALLED_WORKERS_BUSY / NOT_STALLED_CHUNK_FRESH => proceed (chunk age alone, incl. transition windows with stale future-cell chunks, is NEVER a stall). Only verdict=INVESTIGATE_* => status_c25.sh + ps/CPU; alive-but-wedged fix only that condition. Never judge by handoff counts or elapsed cell time." \
    "  Then arm your OWN wakeup at wake_after=${wake_after} (mandatory, <=55m; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session (no 'sleep 540' loops); the persistent runner keeps computing across sessions." \
    "  HANDOFF rewrite ONLY on #40 trigger (branch/verdict/cell change, integrity fix, age >=55m) — never unconditional churn; re-probe is always mandatory." \
    "  Mandatory successor-readiness audit (nice -n 19, read-only; branch-2 is NOT a free exit — skipping it = FAILED session):" \
    "    for f in scripts/*.sh; do bash -n \"\$f\" || echo \"BASHN FAIL \$f\"; done  (glob = bb #49 permanent fix; was hand-enumerated 24/32, py 23/109)" \
    "    nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL  (glob covers every current/future script)" \
    "    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py  (must print C6 ACCEPTANCE: PASS)" \
    "    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py  (must print C26 ACCEPTANCE: PENDING while C25 PENDING)"
fi

emit "RESUME_C25" \
  "  runner state unknown; re-run status_c25.sh before any launch" \
  "  background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true"