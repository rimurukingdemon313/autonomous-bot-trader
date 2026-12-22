"""A stand-in for the MetaTrader5 package: one MT5 demo account in memory, hedging like the prop-firm accounts. It
replaces the terminal and the network, never the executor's logic. Orders fill at the quoted price; a request that
names a position closes that much of it by ticket; anything else opens a new position; every fill leaves a deal
that carries its comment, swap and commission. A stop loss, inside an opening order or in a request of its own
(TRADE_ACTION_SLTP), is kept on the position as the broker's server keeps it. Closing turns the position's open profit
into balance. Prices do not move and equity is never marked to market: a test sets them. Quotes, deals, positions and
bars carry the server's own clock (`t`), as MT5's do."""

from __future__ import annotations

from types import SimpleNamespace as NS

PASS = object()  # a hook's way to say: fill this request normally

# name: (price, tick size, tick value) -> one lot is worth price * tick value / tick size
SYMBOLS = {
    "US100.cash": (20000.0, 0.01, 0.01),   # $20,000 a lot
    "US500.cash": (6000.0, 0.01, 0.01),    # $6,000 a lot
    "US2000.cash": (2300.0, 0.01, 0.01),   # $2,300 a lot
    "XAUUSD": (2600.0, 0.01, 1.0),         # $260,000 a lot
    "XAGUSD": (30.0, 0.001, 5.0),          # $150,000 a lot
    "USOIL.cash": (60.0, 0.01, 1.0),       # $6,000 a lot
    "BTCUSD": (90000.0, 0.01, 0.01),       # $90,000 a lot
    "US10Y.cash": (110.0, 0.01, 10.0),     # a 10-year note: present so a test can show TLT never maps to it
}
# An Exness Standard account: the same markets with an "m" suffix, and no US2000 or TLT.
EXNESS = {"USTECm": (20000.0, 0.01, 0.01), "US500m": (6000.0, 0.01, 0.01), "XAUUSDm": (2600.0, 0.001, 0.1),
          "XAGUSDm": (30.0, 0.001, 5.0), "USOILm": (60.0, 0.001, 0.1), "BTCUSDm": (90000.0, 0.01, 0.01)}
LABEL = "PAPER RECORD · MEASURED · NEVER TRADED · NOT REAL MONEY"
WEIGHTS = {"IWM": 0.0208, "TLT": 0.1153, "USO": -0.203}


def book(rule="SOVEREIGN-AEGIS-SAFE", weights=None, last="2026-12-10", today="2026-12-11", waiting=(),
         version="aegis-book-1.0.0", equity=200000.0, label=LABEL) -> dict:
    """A paper record as its data branch publishes it (scripts/aegis_book.py, scripts/hydra_v2_book.py)."""
    return {"version": version, "label": label, "last": last, "today": today, "waiting": list(waiting),
            "start": "2026-12-10", "capital": 200000.0,
            "rules": {rule: {"next_weights": dict(WEIGHTS if weights is None else weights), "equity": equity}}}


class FakeMT5:
    ACCOUNT_TRADE_MODE_DEMO, ACCOUNT_TRADE_MODE_CONTEST, ACCOUNT_TRADE_MODE_REAL = 0, 1, 2
    ORDER_TYPE_BUY, ORDER_TYPE_SELL = 0, 1
    POSITION_TYPE_BUY, POSITION_TYPE_SELL = 0, 1
    TRADE_ACTION_DEAL, TRADE_ACTION_SLTP, TRADE_ACTION_REMOVE = 1, 6, 8
    DEAL_TYPE_BUY, DEAL_TYPE_SELL, DEAL_TYPE_BALANCE = 0, 1, 2
    DEAL_ENTRY_IN, DEAL_ENTRY_OUT, DEAL_ENTRY_INOUT, DEAL_ENTRY_OUT_BY = 0, 1, 2, 3
    ORDER_TIME_GTC = 0
    ORDER_FILLING_FOK, ORDER_FILLING_IOC, ORDER_FILLING_RETURN = 0, 1, 2
    SYMBOL_TRADE_MODE_DISABLED, SYMBOL_TRADE_MODE_CLOSEONLY, SYMBOL_TRADE_MODE_FULL = 0, 3, 4
    TRADE_RETCODE_DONE = 10009
    TIMEFRAME_M1, TIMEFRAME_D1 = 1, 16408

    def __init__(self, server="FTMO-Demo", mode=0, balance=100_000.0, symbols=SYMBOLS):
        self.acc = NS(server=server, trade_mode=mode, balance=balance, equity=balance, currency="USD",
                      trade_expert=True, login=1)
        self.term = NS(trade_allowed=True)
        self.t = 1_765_000_000  # the server's tick clock
        self.syms, self.ticks = {}, {}
        self.positions, self.deals, self.sent = [], [], []
        self.orders = []  # what is still working on the broker's book
        self.rates = {}  # symbol -> [(unix time, close), ...] oldest first; the last bar is the one still forming
        self.minutes = {}  # the same for one-minute bars: the server's time a minute began, and its last bid
        self.part = None  # a share: the next orders are filled only so far (10010)
        self.rests = False  # True: the rest of such an order stays on the book instead of being cancelled
        self.hook = None
        self.account_fail = self.positions_fail = False
        self.blind = 0  # account_info() gives nothing this many times, then answers again
        self.late = 0  # reads that do not list the newest position yet, as a terminal can list a fill a moment late
        self.takes_sl = True  # False: a broker that opens the position but drops the stop inside the order
        self.inited = False
        self._ticket = 5000
        for name, (price, size, value) in symbols.items():
            self.add(name, price, size, value)

    def add(self, name, price, size, value, spread_bps=2.0, trade_mode=4, stops_level=0):
        half = price * spread_bps / 2e4
        self.syms[name] = NS(name=name, visible=True, trade_mode=trade_mode, volume_min=0.01, volume_step=0.01,
                             volume_max=1000.0, trade_tick_size=size, trade_tick_value=value, filling_mode=1,
                             point=size, trade_stops_level=stops_level)
        self.ticks[name] = NS(bid=price - half, ask=price + half, time=self.t)

    def hold(self, symbol, lots, magic=20261210, swap=0.0, sl=0.0, profit=0.0, deal=True):
        """An open position already on the account: lots > 0 long, < 0 short; sl its stop on the server, 0 for none;
        profit its open profit or loss. Like any position, it was opened by a deal."""
        self._ticket += 1
        if deal:
            self.deals.append(NS(symbol=symbol, magic=magic, comment="", volume=abs(lots), price=0.0, swap=0.0,
                                 commission=0.0, fee=0.0, profit=0.0, time=self.t, type=0 if lots > 0 else 1,
                                 entry=self.DEAL_ENTRY_IN, position_id=self._ticket))
        self.positions.append(NS(ticket=self._ticket, symbol=symbol, type=0 if lots > 0 else 1, volume=abs(lots),
                                 magic=magic, swap=swap, profit=profit, price_open=0.0, time=self.t,
                                 time_msc=1000 * self.t, sl=sl, tp=0.0))
        return self._ticket

    def pos(self, ticket):
        return next(p for p in self.positions if p.ticket == ticket)

    def net(self, symbol, magic=20261210):
        return round(sum((1 if p.type == 0 else -1) * p.volume for p in self.positions
                         if p.symbol == symbol and (magic is None or p.magic == magic)), 8)

    # ---- the API surface the executor uses ----
    def initialize(self, path=None, portable=False):
        self.inited, self.path, self.portable = True, path, portable
        return True

    def shutdown(self):
        self.inited = False

    def last_error(self):
        return (1, "Success")

    def account_info(self):
        if self.blind:
            self.blind -= 1
            return None
        return None if self.account_fail else self.acc

    def terminal_info(self):
        return self.term

    def symbol_info(self, name):
        return self.syms.get(name)

    def symbol_select(self, name, enable=True):
        return name in self.syms

    def symbol_info_tick(self, name):
        return self.ticks.get(name)

    def copy_rates_from_pos(self, symbol, timeframe, start_pos, count):
        """Like MT5: position 0 is the newest bar (the one still forming), and the bars come back oldest first."""
        assert timeframe == self.TIMEFRAME_D1, "only daily bars are read"
        bars = self.rates.get(symbol)
        if bars is None:
            return None
        end = len(bars) - start_pos
        return [{"time": t, "close": c} for t, c in bars[max(0, end - count):max(0, end)]]

    def copy_rates_from(self, symbol, timeframe, date_from, count):
        """Like MT5: the last `count` bars that began at date_from or before it, oldest first."""
        assert timeframe == self.TIMEFRAME_M1, "only one-minute bars are read from a date"
        bars = self.minutes.get(symbol)
        if bars is None:
            return None
        return [{"time": t, "close": c} for t, c in bars if t <= date_from][-count:]

    def orders_get(self):
        return tuple(self.orders)

    def positions_get(self):
        if self.positions_fail:
            return None
        if self.late:
            self.late -= 1
            return tuple(self.positions[:-1])
        return tuple(self.positions)

    def history_deals_get(self, date_from, date_to):
        return tuple(self.deals)

    def order_send(self, req):
        assert self.inited, "an order was sent without a connection"
        self.sent.append(dict(req))
        if self.hook is not None:
            r = self.hook(self, req)
            if r is not PASS:
                return r
        if req["action"] == self.TRADE_ACTION_REMOVE:
            self.orders = [o for o in self.orders if o.ticket != req["order"]]
            return NS(retcode=10009, comment="Request executed")
        if req["action"] == self.TRADE_ACTION_SLTP:
            p = self.pos(req["position"])
            assert p.symbol == req["symbol"], "a stop for another symbol's position"
            side = 1 if p.type == 0 else -1
            t = self.ticks[p.symbol]
            assert (req["sl"] < t.bid) if side > 0 else (req["sl"] > t.ask), "a stop on the wrong side of the price"
            s = self.syms[p.symbol]
            if abs(req["sl"] - (t.bid if side > 0 else t.ask)) < s.trade_stops_level * s.point - 1e-9:
                return NS(retcode=10016, comment="Invalid stops")  # nearer than the broker's stop level
            p.sl, p.tp = req["sl"], req["tp"]
            return NS(retcode=10009, comment="Request executed")
        return self.fill(req)

    def fill(self, req):
        if self.part is not None:  # filled in part
            asked, req = req, {**req, "volume": max(round(self.part * req["volume"], 2), 0.01)}
            part, self.part = self.part, None
            r = self.fill(req)
            self.part = part
            if self.rests:
                self._ticket += 1
                self.orders.append(NS(ticket=self._ticket, symbol=req["symbol"], magic=req["magic"],
                                      volume_current=round(asked["volume"] - req["volume"], 8)))
            return NS(**{**vars(r), "retcode": 10010}) if r.retcode == 10009 else r
        side = 1 if req["type"] == self.ORDER_TYPE_BUY else -1
        won = swap = 0.0
        if "position" in req:
            p = next(p for p in self.positions if p.ticket == req["position"])
            assert (1 if p.type == 0 else -1) == -side, "a close must be on the other side of its position"
            assert req["volume"] <= p.volume + 1e-9, "a close larger than its position"
            assert "sl" not in req, "a close carries no stop"
            part = req["volume"] / p.volume  # its share of the open profit and swap becomes balance
            self.acc.balance = round(self.acc.balance + part * (p.profit + p.swap), 2)
            won, swap = part * p.profit, part * p.swap
            p.profit, p.swap = p.profit * (1 - part), p.swap * (1 - part)
            p.volume = round(p.volume - req["volume"], 8)
            if p.volume <= 1e-9:
                self.positions.remove(p)
        else:
            sl, t, s = req.get("sl", 0.0), self.ticks[req["symbol"]], self.syms[req["symbol"]]
            if sl:
                px = t.bid if side > 0 else t.ask
                assert (sl < px) if side > 0 else (sl > px), "a stop on the wrong side of the price"
                if abs(sl - px) < s.trade_stops_level * s.point - 1e-9:
                    return NS(retcode=10016, comment="Invalid stops")  # nothing is opened
            self.hold(req["symbol"], side * req["volume"], magic=req["magic"], sl=sl if self.takes_sl else 0.0,
                      deal=False)
        self.deals.append(NS(symbol=req["symbol"], magic=req["magic"], comment=req["comment"], volume=req["volume"],
                             price=req["price"], swap=swap, commission=0.0, fee=0.0, profit=won, time=self.t,
                             type=req["type"], entry=self.DEAL_ENTRY_OUT if "position" in req else self.DEAL_ENTRY_IN,
                             position_id=req.get("position", self._ticket)))
        return NS(retcode=10009, price=req["price"], volume=req["volume"], deal=len(self.deals),
                  order=len(self.deals), comment="Request executed")
