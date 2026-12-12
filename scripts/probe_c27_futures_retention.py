#!/usr/bin/env python3
"""C27 futures-correct retention probe (supersedes stage-0 probe for retention).

The stage-0 probe (probe_c27_venue_acquisition.py, 2026-11-19) declared
ACQUISITION_VIABLE_KUCOIN_MULTIYEAR from KuCoin SPOT candles (SOL-USDT via
api.kucoin.com/api/v1/market/candles). The C27 prereg requires a never-used
USDT-PERP venue serving 2023-01-01..2026-09-28 1h history. Spot depth says
nothing about perp retention, so this probe measures, per candidate venue,
the earliest 48h window (from 2023-01) for which the FUTURES/perp kline API
returns >=24 hourly bars for SOL (and BTC where cheap).

Network-only and stdlib-only: no downloads of archives, no fabrication.
Writes research_state/c27_futures_retention_probe_<TS>.json and prints one
verdict token:
  C27_FUTURES_2023_VIABLE:<venue>            -> acquire on that venue (see HANDOFF)
  C27_FUTURES_RETENTION_BLOCKED_NO_2023_PERP -> no probed perp serves 2023;
                                                superseding prereg or blocker closeout
  C27_FUTURES_PROBE_INCONCLUSIVE_UNREACHABLE -> every perp endpoint unreachable
Run nice -n 19 while the C25 runner owns all cores.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
STATE = REPO_ROOT / "research_state"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "crash-rebound-research/1.0 c27-futures-retention-probe")

# 48h windows, chronological. SOL first (listed early everywhere); BTC second.
WINDOWS: List[Tuple[str, str, str]] = [
    ("2023-01", "2023-01-15T00:00:00Z", "2023-01-17T00:00:00Z"),
    ("2023-06", "2023-06-15T00:00:00Z", "2023-06-17T00:00:00Z"),
    ("2023-12", "2023-12-15T00:00:00Z", "2023-12-17T00:00:00Z"),
    ("2024-01", "2024-01-15T00:00:00Z", "2024-01-17T00:00:00Z"),
    ("2024-06", "2024-06-15T00:00:00Z", "2024-06-17T00:00:00Z"),
    ("2024-10", "2024-10-01T00:00:00Z", "2024-10-03T00:00:00Z"),
    ("2025-06", "2025-06-15T00:00:00Z", "2025-06-17T00:00:00Z"),
    ("2026-06", "2026-06-15T00:00:00Z", "2026-06-17T00:00:00Z"),
]
VIABLE_MIN_BARS = 24  # of 48 expected hours


def _ms(iso: str) -> int:
    return int(datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp() * 1000)


def _sec(iso: str) -> int:
    return _ms(iso) // 1000


def _iso(ts_ms: Optional[float]) -> Optional[str]:
    if ts_ms is None:
        return None
    try:
        return datetime.fromtimestamp(float(ts_ms) / 1000.0, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:  # noqa: BLE001
        return None


def _get(url: str, timeout: int = 12) -> Tuple[Optional[int], Any, Optional[str]]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed public APIs)
            body = resp.read().decode("utf-8", "replace")
            try:
                return resp.status, json.loads(body), None
            except Exception:  # noqa: BLE001
                return resp.status, None, f"non-JSON body[:120]={body[:120]!r}"
    except urllib.error.HTTPError as exc:
        snippet = ""
        try:
            snippet = exc.read().decode("utf-8", "replace")[:200]
        except Exception:  # noqa: BLE001
            pass
        return exc.code, None, f"HTTP {exc.code}: {snippet!r}"
    except Exception as exc:  # noqa: BLE001
        return None, None, f"{type(exc).__name__}: {exc}"


def _q(params: Dict[str, Any]) -> str:
    return urllib.parse.urlencode(params)


def _in_window(times: List[float], start_iso: str, end_iso: str) -> List[float]:
    # Count ONLY bars inside the requested window. Some endpoints (KuCoin
    # futures kline/query, verified 2026-12-12) ignore startAt/endAt and
    # always return the latest 200 bars; counting those as window evidence
    # produced a false C27_FUTURES_2023_VIABLE verdict. Never again.
    lo, hi = _ms(start_iso), _ms(end_iso)
    return [t for t in times if lo <= t < hi]


def _window_result(status, data, err, times, start_iso, end_iso, note=None):
    inside = _in_window(times, start_iso, end_iso)
    out = {"http_status": status, "n_bars": len(inside),
           "n_bars_returned_total": len(times),
           "first_bar_utc": _iso(min(inside)) if inside else None,
           "last_bar_utc": _iso(max(inside)) if inside else None,
           "error": err}
    if note:
        out["note"] = note
    return out


def probe_kucoin_futures(symbol: str, start_iso: str, end_iso: str) -> Dict[str, Any]:
    url = ("https://api-futures.kucoin.com/api/v1/kline/query?" + _q({
        "symbol": symbol, "granularity": 60,
        "startAt": _ms(start_iso), "endAt": _ms(end_iso)}))
    status, data, err = _get(url)
    bars = data.get("data") if isinstance(data, dict) else None
    times = [float(b[0]) for b in (bars or []) if isinstance(b, (list, tuple)) and b]
    res = _window_result(status, data, err, times, start_iso, end_iso)
    res["error"] = err or (None if isinstance(bars, list) else f"unexpected payload: {str(data)[:160]!r}")
    if times and not _in_window(times, start_iso, end_iso):
        res["note"] = ("endpoint returned bars outside requested window only "
                       "(window params ignored; latest bars returned)")
    return res


def probe_bingx(symbol: str, start_iso: str, end_iso: str) -> Dict[str, Any]:
    url = ("https://open-api.bingx.com/openApi/swap/v2/quote/klines?" + _q({
        "symbol": symbol, "interval": "1h",
        "startTime": _ms(start_iso), "endTime": _ms(end_iso)}))
    status, data, err = _get(url)
    bars = data.get("data") if isinstance(data, dict) else None
    times = [float(b["time"]) for b in (bars or []) if isinstance(b, dict) and "time" in b]
    res = _window_result(status, data, err, times, start_iso, end_iso)
    res["error"] = err or (None if isinstance(bars, list) else f"unexpected payload: {str(data)[:160]!r}")
    return res


def probe_bybit(symbol: str, start_iso: str, end_iso: str) -> Dict[str, Any]:
    url = ("https://api.bybit.com/v5/market/kline?" + _q({
        "category": "linear", "symbol": symbol, "interval": 60,
        "start": _ms(start_iso), "end": _ms(end_iso), "limit": 100}))
    status, data, err = _get(url)
    bars = None
    if isinstance(data, dict):
        res = data.get("result") or {}
        bars = res.get("list") if isinstance(res, dict) else None
    times = [float(b[0]) for b in (bars or []) if isinstance(b, (list, tuple)) and b]
    res = _window_result(status, data, err, times, start_iso, end_iso)
    res["error"] = err or (None if isinstance(bars, list) else f"unexpected payload: {str(data)[:160]!r}")
    return res


def probe_gate(contract: str, start_iso: str, end_iso: str) -> Dict[str, Any]:
    url = ("https://api.gateio.ws/api/v4/futures/usdt/candlesticks?" + _q({
        "contract": contract, "interval": "1h",
        "from": _sec(start_iso), "to": _sec(end_iso)}))
    status, data, err = _get(url)
    bars = data if isinstance(data, list) else None
    times = [float(b[0]) * 1000.0 for b in (bars or []) if isinstance(b, (list, tuple)) and b]
    res = _window_result(status, data, err, times, start_iso, end_iso)
    res["error"] = err or (None if isinstance(bars, list) else f"unexpected payload: {str(data)[:160]!r}")
    return res


def probe_htx(symbol: str) -> Dict[str, Any]:
    # HTX public kline API has no start/end parameters: it returns the latest
    # `size` bars only. Indeterminate for historical retention by API shape.
    url = ("https://api.hbdm.com/market/history/kline?" + _q({
        "symbol": symbol, "period": "60min", "size": 48}))
    status, data, err = _get(url)
    bars = data.get("data") if isinstance(data, dict) else None
    times = [float(b["id"]) * 1000.0 for b in (bars or []) if isinstance(b, dict) and "id" in b]
    return {"http_status": status, "n_bars": len(times),
            "latest_bar_utc": _iso(max(times)) if times else None,
            "error": err or (None if isinstance(bars, list) else f"unexpected payload: {str(data)[:160]!r}"),
            "note": "no historical window parameters; cannot measure 2023 retention"}


VENUES: List[Tuple[str, str, str, Any]] = [
    # (venue, sol_symbol, btc_symbol, probe_fn)
    ("kucoin_futures", "SOLUSDTM", "XBTUSDTM", probe_kucoin_futures),
    ("bingx_swap", "SOL-USDT", "BTC-USDT", probe_bingx),
    ("bybit_linear", "SOLUSDT", "BTCUSDT", probe_bybit),
    ("gate_futures", "SOL_USDT", "BTC_USDT", probe_gate),
]


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="C27 futures-correct retention probe")
    ap.add_argument("--out", default=None,
                    help="default: research_state/c27_futures_retention_probe_<TS>.json")
    args = ap.parse_args(argv)
    now = datetime.now(timezone.utc)
    ts = now.strftime("%Y%m%dT%H%M%SZ")

    venues: Dict[str, Any] = {}
    for name, sol_sym, btc_sym, fn in VENUES:
        per_window: Dict[str, Any] = {}
        for label, s_iso, e_iso in WINDOWS:
            per_window[label] = fn(sol_sym, s_iso, e_iso)
        btc_2023 = fn(btc_sym, WINDOWS[1][1], WINDOWS[1][2])  # 2023-06 BTC cross-check
        reachable = any(w.get("http_status") == 200 for w in per_window.values())
        served = [label for label, _, _ in WINDOWS
                  if per_window[label].get("n_bars", 0) >= VIABLE_MIN_BARS]
        viable_2023 = all(per_window[l].get("n_bars", 0) >= VIABLE_MIN_BARS
                          for l in ("2023-01", "2023-06"))
        venues[name] = {
            "sol_symbol": sol_sym, "btc_symbol": btc_sym,
            "reachable_http200": reachable,
            "windows_48h": per_window,
            "btc_2023_06_crosscheck": btc_2023,
            "earliest_window_with_data": served[0] if served else None,
            "serves_full_2023_fold_start": viable_2023,
        }
        print(f"{name}: reachable={reachable} earliest_with_data="
              f"{venues[name]['earliest_window_with_data']} viable_2023={viable_2023} "
              f"bars2023-01={per_window['2023-01'].get('n_bars')} "
              f"bars2023-06={per_window['2023-06'].get('n_bars')}")

    htx = probe_htx("SOL-USDT")
    print(f"htx_hbdm: status={htx.get('http_status')} n_bars={htx.get('n_bars')} "
          f"latest={htx.get('latest_bar_utc')} error={htx.get('error')}")

    viable = [n for n, v in venues.items() if v["serves_full_2023_fold_start"]]
    any_reachable = any(v["reachable_http200"] for v in venues.values())
    any_perp_data = any(v["earliest_window_with_data"] for v in venues.values())
    if viable:
        verdict = f"C27_FUTURES_2023_VIABLE:{viable[0]}"
    elif any_reachable or any_perp_data:
        verdict = "C27_FUTURES_RETENTION_BLOCKED_NO_2023_PERP"
    else:
        verdict = "C27_FUTURES_PROBE_INCONCLUSIVE_UNREACHABLE"

    report = {
        "schema_version": 1,
        "generated_at_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "campaign": "C27",
        "probe": "futures_correct_retention",
        "supersedes_for_retention": "probe_c27_venue_acquisition.py (stage-0; KuCoin leg was spot, not perp)",
        "prereg_window": "2023-01-01T00:00:00Z..2026-09-28T23:00:00Z",
        "viable_min_bars_per_48h_window": VIABLE_MIN_BARS,
        "venues": venues,
        "htx_hbdm": htx,
        "verdict": verdict,
        "viable_2023_venues": viable,
        "note": ("A venue counts viable only if its PERP kline API returns >=24 bars in BOTH the "
                 "2023-01 and 2023-06 48h windows for SOL, counting ONLY bars whose timestamps "
                 "fall inside the requested window (KuCoin futures ignores startAt/endAt and "
                 "returns latest bars; fixed 2026-12-12 after a false-positive run). "
                 "Spot candles never count. "
                 "HTX is indeterminate by API shape (latest-bars only)."),
    }
    out = Path(args.out) if args.out else STATE / f"c27_futures_retention_probe_{ts}.json"
    if not out.is_absolute():
        out = REPO_ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(f"Wrote {out}")
    print(f"VERDICT: {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
