"""The truth of the owner's three best new rules (scripts/sov3f.py: HYDRA-3-STRICT as given, SOVEREIGN-TITAN-MAX eval,
TITAN-ULTRA eval) on every daily bar read so far: one account from 2008 to the last day, where its profit comes
from, what simpler rules earn on the same days, whether its directions beat random ones, what a day's delay, dearer
costs and the next open do to it, how a prop challenge started on any day ends, and its Sharpe ratio deflated for the
trials behind it.

DESCRIPTIVE, on read data, every year of which existed when the rules were designed: it can find a rule false, never
true. Their only test is SOV3-F (research/preregistrations/SOV3-F.md), on sessions after 2026-11-27.

    python3 -B scripts/sov3_truth.py <history_dir> <history_extra_dir> <last day> <out.json> [--placebo N]
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import sov3f  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402
from scripts import sovereign_v2_redteam as v2rt  # noqa: E402

FROM = "2008-01-01"
COST = 8.0
BLOCK = 21  # the placebo flips each market's direction in blocks of a trading month
TRIALS = (13, 100)  # the settings seen from the rules' source (a floor), and a hundred
LABEL = "DESCRIPTIVE, RESEARCH ONLY: read data, years the rules' design has seen; it can find a rule false, never true"


def settings(px: dict, assets: list[str]) -> dict:
    """The three, each with the account it runs in and its weights, as the forward record runs them."""
    M = ev.extended_module(str(book.PKG), ())
    H = rt.load_package(str(book.HYDRA_PKG))
    make = {sov3f.THREE[0]: (book._no_shield(), lambda: H.make_hydra_3_engine("strict")),
            sov3f.THREE[1]: (M, lambda: M.STRATEGY_REGISTRY["SOVEREIGN-TITAN-MAX"](risk_mode="eval")),
            sov3f.THREE[2]: (M, lambda: M.STRATEGY_REGISTRY["TITAN-ULTRA"](risk_mode="eval"))}
    return {k: (A, ev.weights_of(f, px, assets)) for k, (A, f) in make.items()}


def returns(b: dict) -> np.ndarray:
    return np.array([r["equity"] / r["start"] - 1.0 for r in b["rows"]])


def stats(r: np.ndarray) -> dict:
    n, m, s = len(r), float(r.mean()), float(r.std(ddof=1))
    return {"sessions": n, "mean_daily": m, "sd_daily": s, "t": m / s * math.sqrt(n) if s else None,
            "sharpe": m / s * math.sqrt(252) if s else None}


def attribution(A, W, px, assets, i0, i1, cost_bp=COST) -> dict:
    """Each market's share of the account's return, long and short apart, from the weights the account held (the
    shield applied as the replay applies it), in points of return summed over the days."""
    C = np.array([px["c"][a] for a in assets], dtype=float).T
    eq = peak = rt.CAPITAL
    w_prev = np.zeros(len(assets))
    long_, short_ = np.zeros(len(assets)), np.zeros(len(assets))
    for t in range(i0, i1):
        target = A.apply_prop_shield({a: float(W[t, j]) for j, a in enumerate(assets)},
                                     current_drawdown=max(eq / peak - 1.0, -0.08))
        w = np.array([target[a] for a in assets])
        rc = C[t + 1] / C[t] - 1.0
        long_ += np.where(w > 0, w * rc, 0.0)
        short_ += np.where(w < 0, w * rc, 0.0)
        eq *= 1.0 + float(w @ rc) - float(np.abs(w - w_prev).sum()) * cost_bp / 1e4
        peak, w_prev = max(peak, eq), w
    return {"final_equity": eq, "long_points": dict(zip(assets, map(float, long_))),
            "short_points": dict(zip(assets, map(float, short_))),
            "long_total": float(long_.sum()), "short_total": float(short_.sum())}


def concentration(b: dict) -> dict:
    r, days = returns(b), [x["day"] for x in b["rows"]]
    pnl = np.array([x["equity"] - x["start"] for x in b["rows"]])
    best = np.argsort(r)[::-1][:10]
    keep = np.ones(len(r), bool)
    keep[best] = False
    no_years = np.array([d[:4] not in ("2020", "2026") for d in days])
    grow = lambda m: float(np.prod(1.0 + r[m]) - 1.0) * rt.CAPITAL  # noqa: E731
    return {"best_10_days": [days[i] for i in sorted(best)], "best_10_share_of_pnl": float(pnl[best].sum() / pnl.sum()),
            "profit_without_best_10_days": grow(keep), "profit_without_2020_and_2026": grow(no_years),
            "profit": grow(np.ones(len(r), bool))}


def tsmom_weights(px: dict, assets: list[str], look: int = 252, vol: int = 60, target: float = 0.40) -> np.ndarray:
    """The textbook time-series momentum of Moskowitz, Ooi and Pedersen (2012): each market long or short on the sign
    of its last year's return, sized to 40% a year of its own volatility, an equal share of the markets with a year
    of their own data. Only bars up to the close it decides at."""
    C = np.array([px["c"][a] for a in assets], dtype=float).T
    live = np.array([px.get("live", {}).get(a, [True] * len(C)) for a in assets], dtype=bool).T
    W = np.zeros_like(C)
    for t in range(len(C)):
        ok = [j for j in range(len(assets)) if t >= look and live[t - look:t + 1, j].all()]
        for j in ok:
            rets = C[t - vol + 1:t + 1, j] / C[t - vol:t, j] - 1.0
            sd = float(rets.std(ddof=1))
            if sd > 0:
                W[t, j] = math.copysign(target / math.sqrt(252) / sd, C[t, j] / C[t - look, j] - 1.0) / len(ok)
    return W


def placebo(A, W, px, assets, i0, i1, n: int, seed: int = 20261130) -> dict:
    """The rule's own sizes with random directions: each market's sign flipped at random in blocks of 21 sessions."""
    rng = np.random.default_rng(seed)
    nb = len(W) // BLOCK + 1
    out = []
    for _ in range(n):
        s = np.repeat(rng.choice([-1.0, 1.0], size=(nb, W.shape[1])), BLOCK, axis=0)[:len(W)]
        b = rt.replay(A, W * s, px, assets, i0, i1, COST)
        out.append(b["rows"][-1]["equity"] - rt.CAPITAL)
    return {"n": n, "seed": seed, "median": float(np.median(out)), "p95": float(np.quantile(out, 0.95)),
            "profits": out}


def open_vs_close(W, px, assets, i0, i1, cost_bp=COST) -> dict:
    """With no shield, decided at a close: traded at that close, or at the next session's open (the night is still
    held at the earlier weights). Plain compounding of the day's return, for comparison between the two only."""
    C = np.array([px["c"][a] for a in assets], dtype=float).T
    O = np.array([px["o"][a] for a in assets], dtype=float).T
    close = opn = 1.0
    for t in range(i0, i1):
        cost = float(np.abs(W[t] - (W[t - 1] if t else 0)).sum()) * cost_bp / 1e4
        close *= 1.0 + float(W[t] @ (C[t + 1] / C[t] - 1.0)) - cost
        night = W[t - 1] if t else np.zeros(len(assets))
        opn *= 1.0 + float(night @ (O[t + 1] / C[t] - 1.0)) + float(W[t] @ (C[t + 1] / O[t + 1] - 1.0)) - cost
    return {"at_the_close": (close - 1.0) * rt.CAPITAL, "at_the_next_open": (opn - 1.0) * rt.CAPITAL}


def every_start(A, W, px, assets, i0, i1, step: int = 21, horizon: int = 504) -> dict:
    out = {"PASS": 0, "FAIL": 0, "OPEN": 0}
    days_to_pass = []
    for s in range(i0, i1 - step, step):
        ch = v2rt.challenge(rt.replay(A, W, px, assets, s, min(s + horizon, i1), COST), target=0.08, daily=0.05,
                            total=0.10, extremes=True)
        out[ch["outcome"]] += 1
        if ch["outcome"] == "PASS":
            days_to_pass.append(ch["days"])
    n = sum(out.values())
    return {"starts": n, **out, "pass_share": out["PASS"] / n if n else None,
            "median_sessions_to_pass": float(np.median(days_to_pass)) if days_to_pass else None}


def deflated_sharpe(r: np.ndarray, trials: int) -> dict:
    """Bailey and Lopez de Prado (2014): the chance the true Sharpe ratio is above the best of `trials` unskilled
    ones, per session, with the estimator's own variance for theirs."""
    T, sr = len(r), float(r.mean() / r.std(ddof=1))
    z = (r - r.mean()) / r.std(ddof=0)
    g3, g4 = float((z ** 3).mean()), float((z ** 4).mean())
    var = (1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr ** 2) / (T - 1)
    nd, gamma = NormalDist(), 0.5772156649
    sr0 = math.sqrt(var) * ((1 - gamma) * nd.inv_cdf(1 - 1 / trials) + gamma * nd.inv_cdf(1 - 1 / (trials * math.e)))
    return {"trials": trials, "sharpe_per_session": sr, "sharpe_to_beat": sr0,
            "deflated": nd.cdf((sr - sr0) / math.sqrt(var))}


def _brief(b: dict) -> dict:
    s = rt.summary(b)
    return {"profit": b["rows"][-1]["equity"] - rt.CAPITAL, **stats(returns(b)), "max_dd_intraday": s["max_dd_intraday"],
            "firm_5pct_days_extremes": s["daily_loss_5pct_days"]}


def run(hist: Path, hist_x: Path, last: str, n_placebo: int) -> dict:
    raw, raw_x = book.load(hist, hist_x)
    px, assets = ev.wide_panel(raw, raw_x, (), last=last)
    days = px["days"]
    i0, i1 = max(i for i, d in enumerate(days) if d < FROM), len(days) - 1
    plain = book._no_shield()
    R = {"label": LABEL, "from": days[i0 + 1], "to": days[i1], "assets": assets, "capital": rt.CAPITAL, "rules": {}}
    C_spy = px["c"]["SPY"]
    eq_w = np.zeros((len(days), len(assets)))
    live = np.array([px["live"].get(a, [True] * len(days)) for a in assets], dtype=bool).T
    eq_w[live] = 1.0
    eq_w /= eq_w.sum(axis=1, keepdims=True)
    tw = tsmom_weights(px, assets)
    spy_w = np.zeros((len(days), len(assets)))
    spy_w[:, assets.index("SPY")] = 1.0
    R["benchmarks"] = {"holding_spy_closes": (C_spy[i1] / C_spy[i0] - 1.0) * rt.CAPITAL}
    for name, Wb in (("holding_spy", spy_w), ("equal_weight_seven", eq_w), ("textbook_tsmom", tw)):
        b = rt.replay(plain, Wb, px, assets, i0, i1, COST)
        R["benchmarks"][name] = _brief(b)
    for k, (A, W) in settings(px, assets).items():
        b = rt.replay(A, W, px, assets, i0, i1, COST)
        s, r = rt.summary(b), returns(b)
        years = {}
        for x in b["rows"]:
            y = x["day"][:4]
            years[y] = years.get(y, 1.0) * (x["equity"] / x["start"])
        att = attribution(A, W, px, assets, i0, i1)
        pl = placebo(A, W, px, assets, i0, i1, n_placebo)
        profit = b["rows"][-1]["equity"] - rt.CAPITAL
        R["rules"][k] = {
            "profit": profit, **stats(r), "max_dd_close": s["max_dd_close"], "max_dd_intraday": s["max_dd_intraday"],
            "worst_day": s["worst_day"], "firm_5pct_days_extremes": s["daily_loss_5pct_days"],
            "years_return": {y: v - 1.0 for y, v in years.items()},
            "concentration": concentration(b), "attribution": att,
            "attribution_check": abs(att["final_equity"] - b["rows"][-1]["equity"]) / b["rows"][-1]["equity"],
            "placebo": {**{x: pl[x] for x in ("n", "seed", "median", "p95")},
                        "p_value": (1 + sum(p >= profit for p in pl["profits"])) / (1 + pl["n"])},
            "costs": {f"{int(c)}bp": rt.replay(A, W, px, assets, i0, i1, c)["rows"][-1]["equity"] - rt.CAPITAL
                      for c in (8.0, 16.0, 24.0)},
            "one_day_late": rt.replay(A, W, px, assets, i0, i1, COST, delay=1)["rows"][-1]["equity"] - rt.CAPITAL,
            "controls": {name: _brief(rt.replay(acct, Wc, px, assets, i0, i1, COST)) for name, acct, Wc in (
                ("without_the_shield", plain, W),                 # the rule's own weights, nothing throttled
                ("always_long_same_sizes", A, np.abs(W)),         # its sizes, every direction long: drift alone
                ("without_bitcoin", A, np.where(np.arange(W.shape[1]) == assets.index("IBIT"), 0.0, W)))},
            "open_vs_close_no_shield": open_vs_close(W, px, assets, i0, i1),
            "challenges_every_21st_start": every_start(A, W, px, assets, i0, i1),
            "deflated_sharpe": [deflated_sharpe(r, n) for n in TRIALS],
        }
    return R


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("history"), ap.add_argument("history_extra"), ap.add_argument("last"), ap.add_argument("out")
    ap.add_argument("--placebo", type=int, default=1000)
    a = ap.parse_args(argv)
    R = run(Path(a.history), Path(a.history_extra), a.last, a.placebo)
    Path(a.out).write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    for k, r in R["rules"].items():
        print(k, round(r["profit"]), "t", round(r["t"], 2), "p", round(r["placebo"]["p_value"], 3),
              "dsr", [round(d["deflated"], 3) for d in r["deflated_sharpe"]])
    print("benchmarks", {k: (round(v) if isinstance(v, float) else round(v["profit"])) for k, v in R["benchmarks"].items()})
    for k, r in R["rules"].items():
        print(k, {c: (round(v["profit"]), round(v["sharpe"], 2), round(v["max_dd_intraday"], 3)) for c, v in r["controls"].items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
