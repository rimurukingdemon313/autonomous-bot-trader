"""Exness symbol report: what each strategy market maps to on this account, with live specs.

Scans mt5.symbols_get() for every market the executor trades, shows which symbol the executor will pick, other
candidate names the account has, and for each: bid/ask, spread (points and bps), contract size, tick value/size,
min/step/max lots, swap long/short and swap mode, trade mode, margin for 1 lot. Appends to
logs/exness_symbol_specs.csv and prints a table. Read-only: it never sends an order.
"""

from __future__ import annotations

import csv
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_exness_demo import LOGS, load_executor  # noqa: E402

# loose patterns to find other names the broker may use for each market
PATTERNS = {"QQQ": r"^(US100|USTEC|NAS100|NDX)", "SPY": r"^(US500|SPX|SP500)", "IWM": r"^(US2000|RUSSELL|RTY)",
            "GLD": r"^(XAUUSD|GOLD)", "SLV": r"^(XAGUSD|SILVER)", "USO": r"^(USOIL|WTI|XTIUSD|USCRUDE)",
            "TLT": r"^(TLT|US10Y|US30Y|TNOTE|USTBOND|TBOND|BUND)", "IBIT": r"^BTCUSD"}
COLS = ["utc_time", "market", "symbol", "chosen", "bid", "ask", "spread_points", "spread_bps", "contract_size",
        "tick_value", "tick_size", "lot_value_usd", "volume_min", "volume_step", "volume_max", "swap_long",
        "swap_short", "swap_mode", "trade_mode", "margin_1lot_buy_usd"]


def main() -> int:
    ex = load_executor()
    mt5 = ex._mt5
    terminal = os.environ.get("MT5_TERMINAL") or None
    if not (mt5.initialize(terminal) if terminal else mt5.initialize()):
        print(f"MT5 initialize() failed: {mt5.last_error()}")
        return 1
    try:
        acc = mt5.account_info()
        print(f"Account on {acc.server} | demo={acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO} | "
              f"leverage 1:{acc.leverage} | balance {acc.balance:,.2f} {acc.currency}")
        chosen, missing = ex.resolve_symbols(mt5, sorted(ex.FTMO_SYMBOL_MAP))
        names = [s.name for s in (mt5.symbols_get() or [])]
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        rows = []
        for market, pat in PATTERNS.items():
            cands = sorted({n for n in names if re.match(pat, n, re.I)} | ({chosen[market]} if market in chosen else set()))
            if not cands:
                rows.append({"utc_time": now, "market": market, "symbol": "(none on this account)", "chosen": "SKIPPED"})
            for sym in cands:
                mt5.symbol_select(sym, True)
                i, t = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
                if i is None:
                    continue
                bid, ask = (t.bid, t.ask) if t else (0.0, 0.0)
                mid = 0.5 * (bid + ask)
                margin = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY, sym, max(i.volume_min, 1.0), ask) if ask else None
                rows.append({"utc_time": now, "market": market, "symbol": sym,
                             "chosen": "YES" if chosen.get(market) == sym else "",
                             "bid": bid, "ask": ask, "spread_points": round((ask - bid) / i.point) if i.point and ask else "",
                             "spread_bps": round((ask - bid) / mid * 1e4, 2) if mid else "",
                             "contract_size": i.trade_contract_size, "tick_value": i.trade_tick_value,
                             "tick_size": i.trade_tick_size,
                             "lot_value_usd": round(ex.notional_per_lot(i, t) or 0, 2),
                             "volume_min": i.volume_min, "volume_step": i.volume_step, "volume_max": i.volume_max,
                             "swap_long": i.swap_long, "swap_short": i.swap_short, "swap_mode": i.swap_mode,
                             "trade_mode": i.trade_mode, "margin_1lot_buy_usd": margin})
        LOGS.mkdir(exist_ok=True)
        out = LOGS / "exness_symbol_specs.csv"
        new = not out.exists()
        with open(out, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            if new:
                w.writeheader()
            w.writerows({k: r.get(k, "") for k in COLS} for r in rows)
        for r in rows:
            print(" | ".join(f"{k}={r.get(k, '')}" for k in COLS[1:]))
        print(f"Executor will trade: {chosen} | skipped: {missing}")
        return 0
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    sys.exit(main())
