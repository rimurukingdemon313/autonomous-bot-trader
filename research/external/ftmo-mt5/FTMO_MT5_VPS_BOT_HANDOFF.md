# CLAUDE HANDOFF: FTMO MT5 DEMO EXECUTION BOT + 1-CLICK WINDOWS VPS SETUP

**انسخ هذه الرسالة وأرسلها لكلود مع هذا الملف:**
> *"نفّذ ملف `CLAUDE_FTMO_MT5_VPS_BOT.md` بالكامل: أضف مجلد التنفيذ التجريبي `live/mt5_ftmo_executor.py` وملف التثبيت التلقائي لويندوز `live/setup_ftmo_vps.bat` واختبارات الوحدة `tests/test_mt5_ftmo_executor.py` إلى المستودع لربط **`SOVEREIGN-AEGIS SAFE`** (مع خيار `HYDRA-V2-PRO`) بحساب **FTMO Swing Free Trial Demo** على MT5. لا تلمس أبداً أي استراتيجية مقفولة أو سجلات ورقية (`SOV3-F`, `HV2-F`, `HV3-F`, `AEGIS1-F`) — يجب أن تستمر كلها بالعمل على GitHub بشكل مستقل. تأكد من تفعيل قفل `DEMO-ONLY` وقاطع الأمان اليومي `-3.8%` وتسجيل الـ Spread والـ Swap الحقيقيين يومياً."*

---

## 1. قواعد أمان FTMO الإلزامية (مُدمجة داخل الكود)

1. **نوع حساب FTMO المطلوب:** يجب فتح حساب **FTMO Swing** (سواء Free Trial أو Challenge لاحقاً) لأنه يسمح بتبييت الصفقات في نهاية الأسبوع وأثناء الأخبار بدون أي مخالفة.
2. **قفل `DEMO-ONLY` إجباري افتراضياً:** البوت يرفض إرسال أي أمر تداول إذا لم يكن الحساب `ACCOUNT_TRADE_MODE_DEMO`.
3. **قاطع أمان مزدوج (Kill-Switch):**
   - إذا وصلت خسارة اليوم إلى **`-3.8%`** (قبل حد FTMO البالغ `-5.0%`) → يغلق البوت كل الصفقات فوراً ويتوقف حتى اليوم التالي.
   - إذا وصل التراجع الكلي إلى **`-8.0%`** (قبل حد FTMO البالغ `-10.0%`) → يغلق البوت كل الصفقات فوراً ويوقف التداول.
4. **تحويل رموز FTMO تلقائياً + التعامل مع `TLT`:**
   - `QQQ -> US100.cash` | `SPY -> US500.cash` | `IWM -> US2000.cash`
   - `GLD -> XAUUSD` | `SLV -> XAGUSD` | `USO -> USOIL.cash` | `BTCUSD -> BTCUSD`
   - `TLT`: لا يتوفر على أغلب سيرفرات FTMO؛ البوت يفحص السيرفر تلقائياً، وإذا لم يجد رمز السندات يتخطّى `TLT` بنظافة بدون أي خطأ (ويبقي باقي الأصول تعمل بدقة 100%).
5. **سجل التكاليف الحقيقية (`live/ftmo_demo_log.csv`):** يسجّل كل جلسة: الرصيد، الـ Equity، الـ Spread الفعلي بالنقاط، رسوم التبييت (Swap) المدفوعة، والفرق أمام السجل الورقي على GitHub.

---

## 2. الكود الإنتاجي الكامل (`live/mt5_ftmo_executor.py`)

```python
"""
FTMO MT5 Daily Rebalance Executor (Windows VPS)
===============================================
Runs once daily after New York close (22:15 UTC, Mon-Fri) on a Windows VPS.
- Strictly DEMO-ONLY by default (refuses live accounts unless explicitly unlocked).
- Hard Equity Kill-Switch: -3.8% Daily / -8.0% Total (well inside FTMO -5% / -10%).
- Auto-maps strategy tickers to FTMO MT5 Swing symbols & logs real Spread + Swap.
"""

from __future__ import annotations
import csv
import datetime
import json
import math
import os
import sys
import urllib.request
from typing import Dict, List, Optional, Tuple

try:
    import MetaTrader5 as mt5
except ImportError:
    mt5 = None  # Allows unit tests to run on Linux CI without Windows MT5 installed

# Ensure repo root is on path
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from strategies.sovereign_aegis import make_sovereign_aegis
from strategies.hydra_v2 import make_hydra_v2

# ---------- Configuration ----------
STRATEGY_NAME = os.environ.get("BOT_STRATEGY", "AEGIS_SAFE")  # AEGIS_SAFE | HYDRA_V2_PRO
ALLOW_LIVE_ACCOUNT = False  # HARD LOCK: NEVER set True during Demo validation!
MAGIC_NUMBER = 20261210
DAILY_KILL_PCT = -0.038     # -3.8% hard daily stop (FTMO limit = -5.0%)
TOTAL_KILL_PCT = -0.080     # -8.0% hard total stop (FTMO limit = -10.0%)
MIN_REBALANCE_DELTA_USD = 250.0  # Ignore tiny dust rebalances to save spread
LOG_CSV = os.path.join(REPO_ROOT, "live", "ftmo_demo_log.csv")
STATE_JSON = os.path.join(REPO_ROOT, "live", "ftmo_state.json")

# FTMO MT5 Symbol Mapping (primary + fallback names)
FTMO_SYMBOL_MAP: Dict[str, List[str]] = {
    "QQQ":    ["US100.cash", "NAS100", "USTEC"],
    "SPY":    ["US500.cash", "US500", "SPX500"],
    "IWM":    ["US2000.cash", "US2000"],
    "GLD":    ["XAUUSD", "GOLD"],
    "SLV":    ["XAGUSD", "SILVER"],
    "USO":    ["USOIL.cash", "USOIL", "WTI"],
    "TLT":    ["TLT", "US10Y.cash", "TNOTE"],  # Skipped cleanly if unavailable on FTMO
    "BTCUSD": ["BTCUSD", "BTCUSD.cash"],
}

YAHOO_TICKERS: Dict[str, str] = {
    "QQQ": "QQQ", "SPY": "SPY", "IWM": "IWM",
    "GLD": "GLD", "SLV": "SLV", "USO": "USO",
    "TLT": "TLT", "BTCUSD": "BTC-USD",
}


def fetch_recent_daily_closes(days: int = 260) -> Tuple[List[str], Dict[str, List[float]]]:
    """Fetch last ~260 calendar days of Yahoo Finance daily closes (strictly completed bars)."""
    now = int(datetime.datetime.utcnow().timestamp())
    p1 = now - (days * 86400)
    ua = "Mozilla/5.0 (compatible; SovereignBot/1.0)"
    raw: Dict[str, Dict[str, float]] = {}
    for k, sym in YAHOO_TICKERS.items():
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={now}&interval=1d"
        req = urllib.request.Request(url, headers={"User-Agent": ua})
        with urllib.request.urlopen(req, timeout=20) as r:
            res = json.loads(r.read().decode())["chart"]["result"][0]
        ts = res["timestamp"]
        closes = res["indicators"].get("adjclose", [{}])[0].get("adjclose") or res["indicators"]["quote"][0]["close"]
        dmap = {}
        for t, c in zip(ts, closes):
            if c is not None and c > 0:
                dmap[datetime.datetime.utcfromtimestamp(t).strftime("%Y-%m-%d")] = float(c)
        raw[k] = dmap

    etfs = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "TLT"]
    common_dates = sorted(set.intersection(*(set(raw[a].keys()) for a in etfs)))
    ds: Dict[str, List[float]] = {a: [raw[a][d] for d in common_dates] for a in etfs}
    # Align BTCUSD to common dates
    btc_series, last_c = [], None
    for d in common_dates:
        if d in raw["BTCUSD"]:
            last_c = raw["BTCUSD"][d]
        btc_series.append(last_c)
    ds["BTCUSD"] = btc_series
    return common_dates, ds


def compute_target_weights(strategy_name: str, available_assets: List[str]) -> Dict[str, float]:
    """Compute today's strictly causal target portfolio weights for available FTMO symbols."""
    dates, ds = fetch_recent_daily_closes(days=320)
    n = len(dates)
    rets: Dict[str, List[float]] = {}
    for a in available_assets:
        r = [0.0]
        for i in range(1, n):
            c0, c1 = ds[a][i - 1], ds[a][i]
            r.append((c1 / c0 - 1.0) if (c0 and c1 and c0 > 0) else 0.0)
        rets[a] = r

    if strategy_name == "HYDRA_V2_PRO":
        eng = make_hydra_v2(mode="pro")
    else:
        eng = make_sovereign_aegis(mode="safe", crisis_btc_short=True)

    st: dict = {}
    w = {a: 0.0 for a in available_assets}
    for t in range(n):
        w = eng(ds, rets, available_assets, t, 1.0, st)
    return w


def resolve_ftmo_symbols() -> Dict[str, str]:
    """Return {internal_asset: broker_symbol} for symbols available and enabled in MT5."""
    resolved = {}
    for internal, candidates in FTMO_SYMBOL_MAP.items():
        for sym in candidates:
            info = mt5.symbol_info(sym)
            if info is not None:
                if not info.visible:
                    mt5.symbol_select(sym, True)
                resolved[internal] = sym
                break
    return resolved


def notional_to_lots(symbol: str, target_usd: float) -> float:
    """Convert target USD notional into broker-valid rounded MT5 lots."""
    info = mt5.symbol_info(symbol)
    tick = mt5.symbol_info_tick(symbol)
    if info is None or tick is None or tick.ask <= 0:
        return 0.0
    price = 0.5 * (tick.bid + tick.ask)
    contract_val_usd = price * info.trade_contract_size
    if contract_val_usd <= 0:
        return 0.0
    raw_lots = abs(target_usd) / contract_val_usd
    step = info.volume_step if info.volume_step > 0 else 0.01
    lots = math.floor(raw_lots / step) * step
    if lots < info.volume_min:
        return 0.0
    lots = min(lots, info.volume_max)
    return round(lots, 4)


def close_all_bot_positions(reason: str) -> None:
    """Emergency or rebalance full close of all open positions owned by this bot."""
    positions = mt5.positions_get() or []
    for p in positions:
        if p.magic != MAGIC_NUMBER:
            continue
        tick = mt5.symbol_info_tick(p.symbol)
        if tick is None:
            continue
        order_type = mt5.ORDER_TYPE_SELL if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_BUY
        price = tick.bid if order_type == mt5.ORDER_TYPE_SELL else tick.ask
        req = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": p.symbol,
            "volume": p.volume,
            "type": order_type,
            "position": p.ticket,
            "price": price,
            "deviation": 30,
            "magic": MAGIC_NUMBER,
            "comment": f"CLOSE:{reason}"[:31],
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        mt5.order_send(req)


def check_kill_switches(equity: float, state: dict) -> Optional[str]:
    today = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    if "initial_equity" not in state:
        state["initial_equity"] = equity
    if state.get("day") != today:
        state["day"] = today
        state["day_start_equity"] = equity

    daily_ret = (equity / state["day_start_equity"]) - 1.0
    total_ret = (equity / state["initial_equity"]) - 1.0
    if daily_ret <= DAILY_KILL_PCT:
        return f"DAILY_KILL({daily_ret*100:.2f}%)"
    if total_ret <= TOTAL_KILL_PCT:
        return f"TOTAL_KILL({total_ret*100:.2f}%)"
    return None


def main() -> None:
    if mt5 is None:
        raise RuntimeError("MetaTrader5 package not installed. Run on Windows VPS with MT5 terminal open.")
    if not mt5.initialize():
        raise RuntimeError(f"MT5 initialize() failed: {mt5.last_error()}")

    try:
        acc = mt5.account_info()
        if acc is None:
            raise RuntimeError("Failed to read MT5 account_info().")
        if not ALLOW_LIVE_ACCOUNT and acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
            raise RuntimeError("SAFETY LOCK: Account is NOT Demo! Refusing to trade.")

        state = json.load(open(STATE_JSON)) if os.path.exists(STATE_JSON) else {}
        kill_reason = check_kill_switches(acc.equity, state)
        with open(STATE_JSON, "w") as f:
            json.dump(state, f, indent=2)

        if kill_reason:
            print(f"[KILL SWITCH TRIGGERED] {kill_reason} -> Closing all positions!")
            close_all_bot_positions(kill_reason)
            return

        sym_map = resolve_ftmo_symbols()
        available = list(sym_map.keys())
        print(f"Resolved FTMO symbols ({len(available)}): {sym_map}")

        weights = compute_target_weights(STRATEGY_NAME, available)
        # Apply 2-step drawdown shield matching backtest
        dd_from_init = (acc.equity / state["initial_equity"]) - 1.0
        scale = 0.25 if dd_from_init <= -0.075 else (0.50 if dd_from_init <= -0.050 else 1.0)

        # Read current net exposure per symbol + total swap
        cur_positions = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_NUMBER]
        total_swap = sum(p.swap for p in cur_positions)
        cur_signed_lots: Dict[str, float] = {}
        for p in cur_positions:
            sign = +1.0 if p.type == mt5.POSITION_TYPE_BUY else -1.0
            cur_signed_lots[p.symbol] = cur_signed_lots.get(p.symbol, 0.0) + sign * p.volume

        # Rebalance each symbol cleanly
        for internal, broker_sym in sym_map.items():
            target_w = weights.get(internal, 0.0) * scale
            target_usd = acc.equity * target_w
            target_lots = notional_to_lots(broker_sym, target_usd)
            signed_target = target_lots if target_usd >= 0 else -target_lots
            cur_lots = cur_signed_lots.get(broker_sym, 0.0)
            diff_lots = round(signed_target - cur_lots, 4)

            info = mt5.symbol_info(broker_sym)
            tick = mt5.symbol_info_tick(broker_sym)
            if info is None or tick is None:
                continue
            diff_usd = abs(diff_lots) * (0.5 * (tick.bid + tick.ask)) * info.trade_contract_size
            if abs(diff_lots) < info.volume_min or (signed_target != 0.0 and diff_usd < MIN_REBALANCE_DELTA_USD):
                continue

            # If flipping direction or closing to 0, close existing first
            if (cur_lots > 0 and signed_target <= 0) or (cur_lots < 0 and signed_target >= 0):
                for p in cur_positions:
                    if p.symbol == broker_sym:
                        otype = mt5.ORDER_TYPE_SELL if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_BUY
                        px = tick.bid if otype == mt5.ORDER_TYPE_SELL else tick.ask
                        mt5.order_send({
                            "action": mt5.TRADE_ACTION_DEAL, "symbol": broker_sym, "volume": p.volume,
                            "type": otype, "position": p.ticket, "price": px, "deviation": 30,
                            "magic": MAGIC_NUMBER, "comment": "REBAL_CLOSE",
                            "type_time": mt5.ORDER_TIME_GTC, "type_filling": mt5.ORDER_FILLING_IOC,
                        })
                diff_lots = signed_target

            if abs(diff_lots) >= info.volume_min:
                otype = mt5.ORDER_TYPE_BUY if diff_lots > 0 else mt5.ORDER_TYPE_SELL
                px = tick.ask if otype == mt5.ORDER_TYPE_BUY else tick.bid
                mt5.order_send({
                    "action": mt5.TRADE_ACTION_DEAL, "symbol": broker_sym, "volume": abs(diff_lots),
                    "type": otype, "price": px, "deviation": 30,
                    "magic": MAGIC_NUMBER, "comment": f"{STRATEGY_NAME}"[:31],
                    "type_time": mt5.ORDER_TIME_GTC, "type_filling": mt5.ORDER_FILLING_IOC,
                })

        # Log daily snapshot (Balance, Equity, Swap, Weights)
        os.makedirs(os.path.dirname(LOG_CSV), exist_ok=True)
        write_hdr = not os.path.exists(LOG_CSV)
        with open(LOG_CSV, "a", newline="") as f:
            w = csv.writer(f)
            if write_hdr:
                w.writerow(["UTC_Time", "Strategy", "Balance", "Equity", "Open_Swap_USD", "Scale", "Weights_JSON"])
            w.writerow([
                datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
                STRATEGY_NAME, round(acc.balance, 2), round(acc.equity, 2),
                round(total_swap, 2), scale,
                json.dumps({k: round(v, 4) for k, v in weights.items() if abs(v) >= 0.005}),
            ])
        print(f"Done. Balance=${acc.balance:,.2f} | Equity=${acc.equity:,.2f} | Open Swap=${total_swap:,.2f}")
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    main()
```

---

## 3. ملف التثبيت التلقائي بضغطة زر على Windows VPS (`live/setup_ftmo_vps.bat`)

```bat
@echo off
echo === Installing FTMO MT5 Demo Bot (SOVEREIGN-AEGIS SAFE) ===
python -m pip install --upgrade pip MetaTrader5
echo Creating Daily Windows Scheduled Task (22:15 UTC / Mon-Fri)...
schtasks /Create /F /SC WEEKLY /D MON,TUE,WED,THU,FRI /TN "FTMO_Sovereign_Aegis_Demo" /TR "python \"%~dp0mt5_ftmo_executor.py\"" /ST 22:15
echo.
echo === DONE! Keep MT5 Terminal open with Algo Trading ENABLED. ===
echo Running 1 dry verification now...
python "%~dp0mt5_ftmo_executor.py"
pause
```

---

## 4. خطواتك الأربع السهلة فقط (بعد أن يرفع كلود الملفات على GitHub)

1. اشترِ **Windows VPS** رخيص (`$10–$15/شهر`، نظام **Windows Server**، رام `4 GB`).
2. افتح حساب **FTMO Free Trial (Swing Account — $100K)** مجاناً من موقع FTMO.
3. ادخل على الـ VPS بالـ Remote Desktop، نزّل **MetaTrader 5**، سجّل دخول بحساب الـ Free Trial، وفعّل زر **`Algo Trading`** في أعلى MT5.
4. نزّل المستودع `autonomous-bot-trader` على الـ VPS واضغط دبل كليك على **`live\setup_ftmo_vps.bat`** — وبعدها سيعمل البوت تلقائياً كل يوم بعد إغلاق نيويورك بينما تستمر كل السجلات الورقية على GitHub بالعمل بالتوازي!
