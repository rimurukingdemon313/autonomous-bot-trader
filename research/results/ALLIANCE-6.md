# ALLIANCE-6: one strategy made of the followed ones, audited and not carried

**بالعربي:** جرّبنا نسوي استراتيجية وحدة من الست الأهدأ اللي نتابعها، بحصص متساوية، وبقاعدة انكتبت قبل لا نشوف نتيجتها. طلعت أضعف من HYDRA-V2-SAFE ومن SOVEREIGN-AEGIS-SAFE بكل شي يهم حساب ممول، لأن الاستراتيجيات كلها تقريباً نفس الرهان على نفس الأسواق (ارتباطها اليومي بين 0.60 و0.97). ما تنضاف لأي سجل.

Same bars and days as every followed setting (2008-01-02..2026-11-27), $200,000, 8 bps, the replay of scripts/sovereign_redteam.py. Every member was designed on these years: this is in-sample, and only says whether the combination could be worth a forward test.

## The rule, as declared before any result

### Declared 2026-12-11T07:59:28Z, before any blend result was computed

Owner's ask (2026-12-11): analyse every strategy and make one better than all of them.

Rule, fixed now and not tuned afterwards:
- Members: the lowest-risk mode of every rule followed on paper, chosen by mode and not by results:
  SOVEREIGN-TITAN-MAX (eval), TITAN-ULTRA (eval), SEC-TSMOM-4 (eval), HYDRA-3-STRICT (as given),
  HYDRA-V2-SAFE, SOVEREIGN-AEGIS-SAFE.
- Each member's own engine weights, unchanged, decided at each close from data up to that close.
- Combined weight per market = the plain average of the six (equal capital, 1/6 each), netted per market;
  costs charged on the net trades. No shield (as the HYDRA-V2 and AEGIS records). No parameter is fitted.
- Judged by the rule of 2026-12-08 against every followed setting: G1 net > 0 at 8, 16 and 24 bps; G2 Sharpe above
  every base; G3 clean 2020-2026 years >= every base; plus the owner's priorities (FTMO 2-step, funded survival).
- Shown for information only, never chosen even if better: inverse-volatility weights over 63 sessions.
- In-sample caveat: every member was designed on these years; only a forward test can judge.

## Results

| Setting | Net at 8 bps | Net at 16 bps | Sharpe | Worst fall (adverse extremes) | Days past 5% | Clean years 2020-26 | FTMO 2-step passed | Funded $100k lost within 36 months (10% cushion) |
|---|---|---|---|---|---|---|---|---|
| **ALLIANCE-6 (declared: equal capital)** | +1,527,543 | +946,174 | 0.930 | -27.0% | 1 | 6/7 | 63% | 52% |
| **ALLIANCE-6 inverse-vol (information only)** | +1,517,401 | +941,053 | 0.956 | -24.9% | 1 | 6/7 | 63% | 50% |
| HYDRA-V2-SAFE | +1,996,925 | +1,309,537 | 1.135 | -16.9% | 2 | 7/7 | 75% | 40% |
| HYDRA-V2-PRO | +3,028,406 | +1,895,597 | 1.132 | -20.3% | 4 | 6/7 | 74% | 60% |
| SOVEREIGN-AEGIS-SAFE | +1,532,507 | +944,076 | 1.084 | -18.4% | 1 | 7/7 | 79% | 25% |
| SOVEREIGN-AEGIS-PRO | +2,335,034 | +1,352,634 | 1.081 | -21.9% | 5 | 4/7 | 73% | 57% |
| HYDRA-3-PRO (as given, no shield) | +1,886,202 | +1,154,496 | 0.848 | -31.2% | 14 | 3/7 | 49% | 99% |
| HYDRA-3-STRICT (as given, no shield) | +1,406,297 | +858,617 | 0.808 | -29.9% | 7 | 4/7 | 58% | 92% |
| SOVEREIGN-TITAN-MAX (eval) | +342,560 | +254,765 | 0.650 | -16.7% | 6 | 2/7 | 26% | 57% |
| TITAN-ULTRA (eval) | +307,372 | +168,030 | 0.608 | -18.7% | 9 | 2/7 | 15% | 57% |
| SEC-TSMOM-4 (eval) | +227,967 | +109,122 | 0.568 | -16.2% | 2 | 3/7 | 18% | 41% |
| TITAN-ULTRA (funded) | +302,400 | +160,735 | 0.538 | -21.7% | 15 | 1/7 | 19% | 58% |
| SOVEREIGN-TITAN-MAX (funded) | +221,878 | +234,673 | 0.479 | -21.8% | 13 | 1/7 | 15% | 70% |
| SEC-TSMOM-4 (funded) | +173,735 | +114,720 | 0.459 | -17.1% | 5 | 2/7 | 14% | 48% |

The rule of 2026-12-08: G1 (net > 0 at 8, 16 and 24 bps) passed; G2 (Sharpe above every followed setting) failed; G3 (clean years at least every followed setting's) failed. **Not carried forward.** The inverse-volatility variant, shown for information only, fails the same two gates.

## Why the average is not better

The followed settings are mostly one idea, trend and volatility targeting on the same seven or eight markets. Their daily returns move together (2008-2026, the six members):

| | SOVEREIGN-TITAN-MAX | TITAN-ULTRA | SEC-TSMOM-4 | HYDRA-3-STRICT | HYDRA-V2-SAFE | SOVEREIGN-AEGIS-SAFE |
|---|---|---|---|---|---|---|
| SOVEREIGN-TITAN-MAX | +1.00 | +0.91 | +0.91 | +0.78 | +0.65 | +0.65 |
| TITAN-ULTRA | +0.91 | +1.00 | +0.89 | +0.72 | +0.60 | +0.60 |
| SEC-TSMOM-4 | +0.91 | +0.89 | +1.00 | +0.75 | +0.63 | +0.62 |
| HYDRA-3-STRICT | +0.78 | +0.72 | +0.75 | +1.00 | +0.84 | +0.84 |
| HYDRA-V2-SAFE | +0.65 | +0.60 | +0.63 | +0.84 | +1.00 | +0.97 |
| SOVEREIGN-AEGIS-SAFE | +0.65 | +0.60 | +0.62 | +0.84 | +0.97 | +1.00 |

Averaging the best of them with weaker ones that make the same bet gives an average, not an improvement. A better strategy needs new information (markets or signals these do not use, with low correlation to them), found and tested on data it was not designed on, then judged forward.

## The code that produced this

```python
"""ALLIANCE-6 (declared in DECLARATION.md before this ran): the equal-capital average of the six lowest-risk followed
modes, audited on the same bars and days as every followed setting (2008-01-02..2026-11-27), plus the correlation map
of all twelve followed settings. Scratch; descriptive until a forward test judges it."""
import json, sys
from pathlib import Path
import numpy as np
from scripts import hydra_v2_truth as hv, new_rules_truth as nt, sovereign_everything as ev, aegis_truth as at_
from scripts import sovereign_redteam as rt, sovereign_v2_book as book, sov3_truth as tr, aegis_book as ab

D, out = Path(sys.argv[1]), Path(sys.argv[2])
LAST = nt.LAST
raw, raw_x = book.load(D / "history", D / "history_extra")
px7, a7 = ev.wide_panel(raw, raw_x, (), last=LAST)
px8, a8 = hv.panel(D / "history", D / "history_extra", D / "history_tlt", LAST)
assert px7["days"] == px8["days"], "the two panels must share their days"
days = px8["days"]
i0, i1 = max(i for i, d in enumerate(days) if d < tr.FROM), len(days) - 1
years = hv.calendar_years(days)
M = rt.load_package(str(book.PKG)); H = rt.load_package(str(book.HYDRA_PKG)); plain = book._no_shield()
HV = rt.load_package(str(hv.HV2)); AE = rt.load_package(str(ab.PKG))


def to8(W7):
    W = np.zeros((len(days), len(a8)))
    for j, a in enumerate(a7):
        W[:, a8.index(a)] = W7[:, j]
    return W


S = {}  # name -> (W on 8 assets, accounting package as followed, its own panel, W on its own panel)
for n, m in book.RULES:
    W7 = ev.weights_of(lambda n=n, m=m: M.STRATEGY_REGISTRY[n](risk_mode=m), px7, a7)
    S[book.key(n, m)] = (to8(W7), M, (px7, a7), W7)
for n, m in book.HYDRA_RULES:
    W7 = ev.weights_of(lambda m=m: H.make_hydra_3_engine(m), px7, a7)
    S[book.key(n, book.AS_GIVEN)] = (to8(W7), plain, (px7, a7), W7)
for name, mode in hv.MODES:
    W8 = ev.weights_of(lambda mode=mode: HV.make_hydra_v2(mode), px8, a8)
    S[name] = (W8, plain, (px8, a8), W8)
for name, mode in ab.MODES:
    W8 = ev.weights_of(lambda mode=mode: AE.make_sovereign_aegis(mode), px8, a8)
    S[name] = (W8, plain, (px8, a8), W8)
print("weights done", flush=True)

MEMBERS = ["SOVEREIGN-TITAN-MAX (eval)", "TITAN-ULTRA (eval)", "SEC-TSMOM-4 (eval)",
           "HYDRA-3-STRICT (as given, no shield)", "HYDRA-V2-SAFE", "SOVEREIGN-AEGIS-SAFE"]
assert all(m in S for m in MEMBERS), sorted(S)

# daily net returns of every followed setting, each as it is followed (its own panel, its own accounting)
R = {}
for k, (W8, A, (px, aa), Wo) in S.items():
    b = rt.replay(A, Wo, px, aa, i0, i1, tr.COST)
    R[k] = np.array([r["ret"] for r in b["rows"]])
rdays = days[i0 + 1:i1 + 1]
keys = list(S)
C = np.corrcoef(np.array([R[k] for k in keys]))
m20 = np.array([d >= "2020-01-01" for d in rdays])
C20 = np.corrcoef(np.array([R[k][m20] for k in keys]))

# the blend, as declared, and the information-only inverse-volatility variant
W_eq = np.mean([S[m][0] for m in MEMBERS], axis=0)
C8 = np.array([px8["c"][a] for a in a8], dtype=float).T
ret8 = np.vstack([np.zeros(len(a8)), C8[1:] / C8[:-1] - 1.0])
gross = {m: np.concatenate([[0.0], np.einsum("ij,ij->i", S[m][0][:-1], ret8[1:])]) for m in MEMBERS}
W_iv = np.zeros_like(W_eq)
for t in range(len(days)):
    if t < 63:
        a = np.ones(len(MEMBERS)) / len(MEMBERS)
    else:
        sig = np.array([gross[m][t - 62:t + 1].std() for m in MEMBERS])
        inv = np.where(sig > 0, 1.0 / np.where(sig > 0, sig, 1.0), 0.0)
        a = inv / inv.sum() if inv.sum() > 0 else np.ones(len(MEMBERS)) / len(MEMBERS)
    W_iv[t] = sum(a[j] * S[m][0][t] for j, m in enumerate(MEMBERS))

res = {"members": MEMBERS, "from": rdays[0], "to": rdays[-1], "corr_keys": keys,
       "corr": C.round(3).tolist(), "corr_2020": C20.round(3).tolist(), "blends": {}, "bases": {}}
for name, W in (("ALLIANCE-6 (declared: equal capital)", W_eq), ("ALLIANCE-6 inverse-vol (information only)", W_iv)):
    acc = nt.base_account(plain, W, px8, a8, i0, i1, years)
    b = rt.replay(plain, W, px8, a8, i0, i1, tr.COST)
    gr = np.abs(W[i0:i1]).sum(1)
    res["blends"][name] = {**acc, "plan": at_.plan_reads(b), "gross_mean": float(gr.mean()), "gross_max": float(gr.max()),
                           "weights_at_the_last_close": {a: round(float(W[i1, j]), 4) for j, a in enumerate(a8) if W[i1, j]}}
    print("blend", name, "done", flush=True)
for k, (W8, A, (px, aa), Wo) in S.items():
    acc = nt.base_account(A, Wo, px, aa, i0, i1, years)
    b = rt.replay(A, Wo, px, aa, i0, i1, tr.COST)
    res["bases"][k] = {**acc, "plan": at_.plan_reads(b)}
    print("base", k, "done", flush=True)
for name, r in res["blends"].items():
    r["carry_rule_of_2026_12_08"] = nt.gates({"costs": r["costs"], "sharpe": r["sharpe"],
                                              "clean_years_on_both": r["clean_years_on_both"]}, res["bases"])
out.write_text(json.dumps(res, indent=1, sort_keys=True, default=float) + "\n")
print("written", flush=True)
```
