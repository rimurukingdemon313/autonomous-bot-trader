"""Account #2 feasibility check: log in to the portable terminal, verify demo, and map SEC-TSMOM-4's markets.

Read-only: sends no order. Never prints the login or the password.
"""
import math
import re
import sys

import MetaTrader5 as mt5

ENV = r"C:\MT5_ACCOUNT2\account2.env"


def load_env(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


# Every market SEC-TSMOM-4 can hold (research/external/sovereign/v2/sovereign_top3_suite.py SECTORS).
PATTERNS = {
    "QQQ": r"^(USTEC|NAS100|NDX|US100|NQ)",
    "SPY": r"^(US500|SPX|SP500|ES)",
    "IWM": r"^(US2000|RUSSELL|RUT|RTY|US2K|IWM)",
    "GLD": r"^XAUUSD",
    "SLV": r"^XAGUSD",
    "USO": r"^(USOIL|WTI|XTIUSD|CL)",
    "IBIT": r"^BTCUSD",
}


def main():
    e = load_env(ENV)
    ok = mt5.initialize(path=e["ACC2_TERMINAL"], login=int(e["ACC2_LOGIN"]), password=e["ACC2_PASSWORD"],
                        server=e["ACC2_SERVER"], portable=True, timeout=60000)
    if not ok:
        print("initialize failed:", mt5.last_error())
        return 1
    a, t = mt5.account_info(), mt5.terminal_info()
    demo = a.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO
    right = a.login == int(e["ACC2_LOGIN"]) and a.server == e["ACC2_SERVER"]
    print(f"server {a.server} | demo {demo} | expected account {right} | balance {a.balance:,.2f} {a.currency} | "
          f"leverage 1:{a.leverage} | margin_mode {a.margin_mode} | algo(terminal) {t.trade_allowed} | "
          f"algo(account) {a.trade_expert} | connected {t.connected} | path {t.path}")
    if not (demo and right):
        print("REFUSED: not the expected demo account")
        mt5.shutdown()
        return 2
    names = [s.name for s in (mt5.symbols_get() or [])]
    print(f"symbols on server: {len(names)}")
    missing = []
    for mkt, pat in PATTERNS.items():
        rx = re.compile(pat, re.I)
        cands = [n for n in names if rx.search(n)]
        std = [n for n in cands if n.endswith("m")] or cands
        if not std:
            missing.append(mkt)
            print(f"{mkt:5s} MISSING (no symbol matches {pat})")
            continue
        sym = sorted(std, key=len)[0]
        mt5.symbol_select(sym, True)
        i, tk = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
        mid = (tk.bid + tk.ask) / 2 if tk and tk.bid else float("nan")
        bps = (tk.ask - tk.bid) / mid * 1e4 if tk and tk.bid else float("nan")
        lot_usd = i.trade_contract_size * mid if not math.isnan(mid) else float("nan")
        print(f"{mkt:5s} {sym:10s} spread {bps:6.2f} bps | contract {i.trade_contract_size:g} | lot ~${lot_usd:,.0f} | "
              f"min {i.volume_min:g} step {i.volume_step:g} | swap long {i.swap_long:g} short {i.swap_short:g} "
              f"(mode {i.swap_mode}) | trade_mode {i.trade_mode} | others: {', '.join(c for c in cands if c != sym)[:80]}")
    print("MISSING:", ", ".join(missing) if missing else "none")
    mt5.shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())
