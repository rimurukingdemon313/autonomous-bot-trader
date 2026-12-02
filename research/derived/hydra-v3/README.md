# HYDRA-V3: HYDRA-V2 with a cap on each market's daily risk (2026-12-02)

**Made here, on the owner's word of 2026-12-02** ("keep them running and make HYDRA"), after the owner asked for the
weaknesses the audits found to be fixed. It is not the owner's code. It is HYDRA-V2 (`../../external/hydra-v2/`,
imported unchanged) with **one** change, decided and committed before any backtest of it was run:

- After HYDRA-V2 has made its weights, no single market may take more than a third of the portfolio's daily 3-sigma
  budget: `|w| x sigma x 3 <= budget / 3`.
  - `sigma` is HYDRA-V2's own 20-session volatility.
  - The budget is HYDRA-V2's own for the mode: 5.5% safe, 6.5% pro.
- A larger weight is cut to the limit, and nothing is moved elsewhere, so the book's risk can only fall.

**Why this one.** Every setting held one market (the oil short) at 14% to 28% of the account, so one market's move
could carry the day. A per-market risk cap is a general rule of risk control, not fitted to one day. The other
weaknesses are left alone:
- bitcoin dependence and the in-sample design need time, not code;
- costs and the ETF-to-CFD gap need measuring on a broker's account, which is the owner's decision.

## Status

- **EXPERIMENTAL, NOT VALIDATED.** Its backtest runs on years HYDRA-V2's design had seen, so it can find the change
  harmful, never prove it useful. Its test is forward.
- HYDRA-V2's own record and its sealed test (HV2-F) are untouched. So are SOV3-F and the second edition's record.
- Nothing is built or bought for execution.

## What the audit found, and the decision (`research/results/HYDRA-V3-truth.md`)

On the same days and bars as HYDRA-V2, the cap takes 15% (safe) and 17% (pro) off the profit of one account from 2008
and buys no safety:
- the worst fall, the clean 2020-2026 years and the challenge pass rate are unchanged;
- it binds mostly on oil, one of HYDRA-V2's best positions over these years.

**Not carried forward:** no paper record and no forward test, so as not to add another chance of a lucky pass for a
variant its own audit finds no better. HYDRA-V2 and every other record keep running, untouched.
