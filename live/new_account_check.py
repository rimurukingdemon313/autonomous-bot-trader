"""Is a new account ready for the bot? One command, READY or the list of what is not and what to do about each.

It reads only: nothing is sent, closed, changed or written. It looks with the bot's own eyes, because it imports the bot
that will trade the account, and it asks the broker about the bot's own orders with order_check, which checks an order
without sending it. It goes through EVERY market of the strategy: a dry run shows only the markets that have a weight that
day, so a symbol name the bot does not know would otherwise be found out weeks later, on the day it is needed.

usage, in the folder of the bot that will trade the account:
  python new_account_check.py --bot C:\\path\\to\\bot --account NAME --strategy S --profile P [--live-account TOKEN]
                              [--balance 100000] [--terminal PATH] [--portable]
Exit code 0 only for READY. Run it once while the markets are open: a closed market cannot be asked about its orders."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

# What each market's price can look like: a wide range that only tells an index from a stock with the same name (GOLD and
# WTI are shares too). It is no opinion about a price.
RANGE = {"QQQ": (5_000, 120_000), "SPY": (1_500, 30_000), "IWM": (700, 15_000), "GLD": (800, 20_000), "SLV": (8, 600),
         "USO": (12, 400), "TLT": (20, 400), "IBIT": (3_000, 2_000_000)}
LOOKS = {"QQQ": ("100", "NAS", "USTEC", "NDX", "NQ"), "SPY": ("500", "SPX", "SP5"), "IWM": ("2000", "RUSS", "RTY"),
         "GLD": ("XAU", "GOLD"), "SLV": ("XAG", "SILV"), "USO": ("OIL", "WTI", "XTI", "CRUDE"), "TLT": ("TLT",),
         "IBIT": ("BTC", "BITCOIN")}
NAME = {"QQQ": "Nasdaq 100", "SPY": "S&P 500", "IWM": "Russell 2000", "GLD": "gold", "SLV": "silver", "USO": "oil",
        "TLT": "long bonds", "IBIT": "bitcoin"}
CLOSED = 10018
SMALLEST_SHARE = 0.02  # a smallest lot above this share of the equity makes the sizes coarse


def markets(ex, strategy: str, profile: str | None) -> list[str]:
    """Every market the strategy can hold on this account, whether it has a weight today or not."""
    return [a for a in ex.FTMO_SYMBOL_MAP if not (profile and a in ex.PROFILE_ZEROED)]


def look(mt5, ex, root: Path, strategy: str, profile: str | None, token: str | None, now: datetime,
         balance: float | None = None, plan=None) -> tuple[list[str], list[str], list[str]]:
    """(what was read, what is not ready, what is only worth knowing)."""
    facts, stop, note = [], [], []
    files = ex.Files(root, True)  # dry: it writes nothing
    halt = files.load_halt()
    if halt:
        stop.append(f"a halt stands in this folder ({halt.get('kind')}: {halt.get('reason')}): find out why, then a person "
                    f"deletes {ex.FILES['halt']}")
    ti = mt5.terminal_info()
    if ti is None or not getattr(ti, "connected", False):
        stop.append("the terminal is not connected to its broker: sign the account in and look again")
    if ti is None or not getattr(ti, "trade_allowed", False):
        stop.append("Algo Trading is off in this terminal: switch the button on, and look that it stays on after a restart")
    if getattr(ti, "tradeapi_disabled", False):
        stop.append("the terminal refuses orders from Python (Options, Expert Advisors, 'Disable algorithmic trading via "
                    "external Python API'): untick it")
    try:
        acc = ex.read_account(mt5)
    except ex.SafetyStop as exc:
        return facts, stop + [str(exc)], note
    kind = {0: "demo", 1: "contest", 2: "real"}.get(getattr(acc, "trade_mode", None), "unknown")
    facts.append(f"account: the broker calls it {kind}; balance {acc.balance:,.2f}, equity {acc.equity:,.2f} "
                 f"{getattr(acc, 'currency', '?')}, leverage 1:{getattr(acc, 'leverage', '?')}")
    owned = files.p["account"].exists()
    try:
        files.same_account(acc)
    except ex.SafetyStop as exc:
        stop.append(str(exc))
    demo = ex.not_demo(acc, mt5) is None
    if demo and token:
        stop.append("the bot sees a demo here, and a demo is traded WITHOUT --live-account: leave the token out")
    if not demo and not owned:
        stop.append("the bot does not see a demo here, and this folder is not locked to the account yet: run --lock-account "
                    "first. A normal run before that leaves a halt that stays")
    elif not demo and token != ex.live_token(acc, files.account["salt"], mt5):
        stop.append("the bot does not see a demo here, so every run, the scheduled one too, needs --live-account with the "
                    "token --lock-account printed; " + ("this one is not it" if token else "none was given"))
    if getattr(acc, "trade_allowed", True) is False:
        stop.append("the broker lets nobody trade on this sign-in: most likely it is the read-only (investor) password")
    if getattr(acc, "trade_expert", None) is not True:
        stop.append("the broker does not allow bots on this account (account_info().trade_expert)")
    if getattr(acc, "margin_mode", 2) != 2:
        note.append("the account is netting, not hedging: one position a market")
    if getattr(acc, "currency", "USD") != "USD":
        note.append(f"the account is in {acc.currency}, not in USD: the limits are counted in it")
    if balance is not None and abs(acc.balance - balance) > 0.005:
        stop.append(f"the balance is {acc.balance:,.2f}, not the {balance:,.2f} that was expected")
    ran = files.p["state"].exists()
    pos, orders = mt5.positions_get(), mt5.orders_get() if hasattr(mt5, "orders_get") else ()
    if pos is None or orders is None:
        stop.append("the open positions or the working orders could not be read")
    elif not ran and (len(pos) or len(orders)):
        stop.append(f"{len(pos)} positions and {len(orders)} orders are already there: the first run needs an empty account")
    try:
        own = ex.symbols_for(root)
        found, missing = ex.resolve_symbols(mt5, markets(ex, strategy, profile), own)
    except ex.SafetyStop as exc:
        return facts, stop + [str(exc)], note
    listed = [s.name for s in (mt5.symbols_get() or ())] if hasattr(mt5, "symbols_get") else []
    for a in missing:
        near = [n for n in listed if any(k in n.upper() for k in LOOKS[a])][:8]
        stop.append(f"{NAME[a]} ({a}): the bot finds no symbol for it" + (f"; names here that look like it: {', '.join(near)}"
                    if near else "") + f". Write the right one into symbols.txt as {a}=NAME")
    ticks = {s: mt5.symbol_info_tick(s) for s in found.values()}
    newest = max((t.time for t in ticks.values() if t is not None), default=None)
    for a, s in found.items():
        info, t = mt5.symbol_info(s), ticks[s]
        per = ex.notional_per_lot(info, t)
        if per is None:
            stop.append(f"{s}: no quote or no contract value yet: open its chart once and look again")
            continue
        mid = 0.5 * (t.bid + t.ask)
        if not RANGE[a][0] <= mid <= RANGE[a][1]:
            stop.append(f"{s}: a price of {mid:,.2f} is not {NAME[a]}'s: it is another product of that name. Write the right one "
                        f"into symbols.txt as {a}=NAME")
            continue
        shut = newest - t.time > ex.MAX_TICK_LAG_S
        spread = (t.ask - t.bid) / mid * 1e4
        small = info.volume_min * per
        far = info.trade_stops_level * info.point / mid
        swap = (getattr(info, "swap_long", 0.0), getattr(info, "swap_short", 0.0))
        lev = ""
        if hasattr(mt5, "order_calc_margin"):
            m = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY, s, 1.0, t.ask)
            lev = f", leverage 1:{per / m:.0f}" if m else ""
        facts.append(f"{NAME[a]}: {s}, {mid:,.2f}, one lot = {per:,.0f}, smallest {info.volume_min} = {small:,.0f}, spread "
                     f"{spread:.1f} bps, swaps {swap[0]}/{swap[1]}{lev}" + (", closed now" if shut else ""))
        if info.trade_mode != getattr(mt5, "SYMBOL_TRADE_MODE_FULL", 4):
            stop.append(f"{s}: the broker does not allow opening on it (trade_mode {info.trade_mode})")
        if small > SMALLEST_SHARE * acc.equity:
            note.append(f"{s}: its smallest lot is worth {small:,.0f}, {100 * small / acc.equity:.1f}% of the equity: sizes are "
                        "rounded down to it, and a smaller weight is not traded")
        if far > 0.02:
            stop.append(f"{s}: a stop must be {100 * far:.1f}% away from the price, farther than the bot may need it")
        if not shut and spread > ex.MAX_SPREAD_BPS.get(a, 25.0):
            note.append(f"{s}: a spread of {spread:.1f} bps now is above the {ex.MAX_SPREAD_BPS.get(a, 25.0):.0f} the bot pays: "
                        "look at it between 15:00 and 19:30 UTC")
        if any(swap):
            note.append(f"{s}: this account pays swaps ({swap[0]} long, {swap[1]} short): not swap-free")
        if ex.symbol_vol(mt5, s, now) is None:
            stop.append(f"{s}: its daily bars are not on this terminal yet, and without them the bot trades smaller than it "
                        "should: open its daily chart once, wait a minute and look again")
        if hasattr(mt5, "order_check"):
            for side, typ, px, sl in ((1, mt5.ORDER_TYPE_BUY, t.ask, t.bid), (-1, mt5.ORDER_TYPE_SELL, t.bid, t.ask)):
                r = mt5.order_check({"action": mt5.TRADE_ACTION_DEAL, "symbol": s, "volume": info.volume_min, "type": typ,
                                     "price": px, "deviation": 30, "magic": ex.MAGIC_NUMBER, "comment": "check only",
                                     "type_time": mt5.ORDER_TIME_GTC, "type_filling": ex._filling(info, mt5),
                                     "sl": ex.stop_price(side, sl, 0.10, info)})
                rc = getattr(r, "retcode", None)
                if rc == CLOSED or (shut and rc not in (0, 10009)):
                    note.append(f"{s}: its market is closed, so its order could not be asked about: look again when it is open")
                    break
                if rc not in (0, 10009):
                    stop.append(f"{s}: the broker would refuse the bot's {'buy' if side == 1 else 'sell'} order: {rc} "
                                f"{getattr(r, 'comment', '')}")
    hours = ex.server_hours(newest, now) if newest else None
    facts.append(f"the server's clock: {f'UTC{hours:+d}' if hours is not None else 'not told, no fresh quote'}")
    if plan is not None and not stop:
        try:
            facts.append("the bot's own dry run: " + plan())
        except (ex.SafetyStop, ex.AmbiguousExecution) as exc:
            stop.append(f"the bot's own dry run refuses: {exc}")
    return facts, stop, note


def main(argv=None, mt5=None, now=None) -> int:
    ap = argparse.ArgumentParser(description="Is a new account ready for the bot? Reads only.")
    ap.add_argument("--bot", required=True, help="the folder of the bot that will trade the account")
    ap.add_argument("--account", required=True)
    ap.add_argument("--strategy", required=True)
    ap.add_argument("--profile", default=None)
    ap.add_argument("--live-account", default=None, metavar="TOKEN")
    ap.add_argument("--balance", type=float, default=None)
    ap.add_argument("--terminal", default=None)
    ap.add_argument("--portable", action="store_true")
    a = ap.parse_args(argv)
    sys.path.insert(0, a.bot)
    from live import mt5_ftmo_executor as ex
    mt5, now = mt5 or ex._mt5, now or datetime.now(timezone.utc)
    if mt5 is None:
        print("NOT READY: the MetaTrader5 package is not installed")
        return 2
    try:
        root = ex.account_dir(Path(ex.__file__).resolve().parent, a.account)
        terminal, portable = ex.terminal_for(root, a.terminal), ex.portable_for(root, a.portable)
        ex.connect(mt5, terminal, portable)
    except ex.SafetyStop as exc:
        print(f"NOT READY: {exc}")
        return 1

    def plan() -> str:
        said = []
        r = ex.run(mt5, a.strategy, now, root, True, out=said.append, terminal=terminal, portable=portable,
                   profile=ex.profile_for(root, a.profile), live=a.live_account)
        return "\n    ".join([r["status"], *said])
    try:
        facts, stop, note = look(mt5, ex, root, a.strategy, ex.profile_for(root, a.profile), a.live_account, now, a.balance,
                                 plan)
    finally:
        mt5.shutdown()
    print("\n".join(["  " + x for x in facts] + ["  to know: " + x for x in note] + ["  NOT READY: " + x for x in stop]))
    print("READY" if not stop else f"NOT READY: {len(stop)} to settle")
    return 1 if stop else 0


if __name__ == "__main__":
    sys.exit(main())
