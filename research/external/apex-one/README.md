# The owner's SOVEREIGN-APEX-ONE, as received (2026-12-08)

The second of the two files the owner uploaded on 2026-12-08 (about 18:20 UTC; the first is in
`research/external/top2/`, with their message for both). It is a "Claude handoff" for one rule, SOVEREIGN-APEX-ONE,
in a safe and a pro mode: a regime switch between a bull engine built like HYDRA-MAX-ALPHA and a crisis engine built
like TITAN. **Nothing here is edited.** The file names no person.

| File | As received | sha256 |
|---|---|---|
| `APEX_ONE_HANDOFF.md` | `Claude_Sovereign_Apex_One.md` | `ab9a523920bd9bf2904223731c3c7664210359af7feaaf5b19bca672b296c2a4` |
| `strategies/sovereign_apex_one.py` | the file's only code block, byte for byte | `f35e48298ff17a4e8b67210add96080fce59b2a9966d42ddb1f64ffab4ecdc6c` |

`tests/unit/test_new_rules.py` checks both hashes, that the module is the code block, that it has no look-ahead, and
that its caps and its 3-sigma guard hold as written.

## Status

- **EXPERIMENTAL, NOT VALIDATED, and in-sample by construction.** Its "verified" table is its author's own backtest
  on the years its design has seen.
- **Where the code differs from its own text.** The text lists a "2-step drawdown shield (-5% → 0.50x, -7.5% →
  0.25x)"; the code has none. The code is the rule: it is replayed as given. The text also asks that `HV3-F` be left
  untouched: no such test exists (`research/external/top2/README.md`).
- **Nothing is traded.** No MT5 connector, VPS, demo or challenge is built or bought for it.

## How it is judged

By the rule fixed on 2026-12-08 at 18:29 UTC, before any of its figures was computed. The rule is written out in
`research/external/top2/README.md`. Its bases are HYDRA-V2 in the same mode, TITAN-ULTRA (eval) and
SOVEREIGN-TITAN-MAX (eval): the settings its own table claims to beat. It joins the forward record only if it passes
G1, G2 and G3 against all of them.

## What the audit found (`research/results/NEW-RULES-truth.md`)

**Neither mode passed, so neither is carried forward.** Both are net positive from 2008 at 8, 16 and 24 bps (+$3.11M
safe, +$4.52M pro, at 8 bps). But:
- their Sharpe ratios (0.951 and 0.930) are below HYDRA-V2's (1.135 and 1.132);
- they fall 36% and 41% from a peak on the day's extremes;
- they are clean on a firm's rules in 2 and 0 of the seven years 2020-2026, against HYDRA-V2's 7 and 6.

Its "0/0 breaches" for 2025-2026 is not reproduced: the code breaks the 5% daily rule on the extremes in that very
period.
