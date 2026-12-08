# The owner's TOP-2 POWERHOUSE, as received (2026-12-08)

The owner uploaded two files in the session on 2026-12-08 (about 18:20 UTC), with one message for both: test them
on the 19 years in detail first, add the ones that pass to our strategies, and run them on the sessions the forward
record is already measuring, as if those were live. This folder holds the first of the two, a "Claude handoff" for
HYDRA-MAX-ALPHA and TITAN-CRISIS-V2, each in a safe and a pro mode, and their 50/50 blend. **Nothing here is
edited.** The file names no person.

| File | As received | sha256 |
|---|---|---|
| `TOP2_POWERHOUSE_HANDOFF.md` | `Claude_Top2_Powerhouse.md` | `39c47409b470ace614867c759688dedb55a136302eb7a64c30c41ff392b66947` |
| `strategies/hydra_max_alpha.py` | the file's first code block, byte for byte | `644c3c9d752b2e8b916819696364a491fa839f2e89be71fb60ab2d38de406ce0` |
| `strategies/titan_crisis_v2.py` | its second code block, byte for byte | `4474f5ffa22413ead8db4fff74f39925ca1ec9dda6c7ba3e778f3f8fb290cf61` |

The folder keeps the handoff's own paths, so the second file's import (`strategies.hydra_max_alpha`) resolves to the
first unchanged (`scripts/new_rules.py`). The 50/50 blend is the handoff's own definition, 0.5 × HYDRA-MAX-ALPHA +
0.5 × TITAN-CRISIS-V2 in the same mode. `tests/unit/test_new_rules.py` checks the hashes, that the modules are the
code blocks, that no setting looks ahead, and that the caps and the 3-sigma guards hold as written.

## Status

- **EXPERIMENTAL, NOT VALIDATED, and in-sample by construction.** The handoff calls its figures "verified". They are
  its author's own backtest, on the 2008-2026 years its design has seen, so those years can find it false, never true.
  Its only clean test is forward.
- **It names a frozen version that does not exist.** It asks that `SOV3-F`, `HV2-F` and `HV3-F` be left untouched.
  The first two are, and stay, sealed. There is no `HV3-F`: HYDRA-V3 was audited on 2026-12-02, found no better than
  HYDRA-V2, and dropped without a forward test.
- **Nothing is traded.** No MT5 connector, VPS, demo or challenge is built or bought for it.

## How it is judged: the rule fixed before any of its figures was computed

Written on 2026-12-08 at 18:29 UTC, before any figure of these rules existed, and committed before the audit runs.
Each new setting is replayed by this repository's accounting (`scripts/sovereign_redteam.py`: the seven markets,
bitcoin itself in IBIT's place, $200,000, weights decided at a close earn the next session, every unit traded
charged), as given with no shield, from 2008-01-02 to 2026-11-27, the days of the HYDRA-V2 and SOV3 audits. Its
bases, the settings already followed that it builds on or claims to beat, are recomputed on the same bars.

| New setting | Bases |
|---|---|
| HYDRA-MAX-ALPHA, each mode | HYDRA-V2 in the same mode |
| TITAN-CRISIS-V2, each mode | TITAN-ULTRA (eval) and SOVEREIGN-TITAN-MAX (eval) |
| COMBO 50/50, each mode | HYDRA-V2 in the same mode, TITAN-ULTRA (eval) and SOVEREIGN-TITAN-MAX (eval) |

A setting joins the forward record, with a sealed forward test, only if it passes all three gates:

| Gate | |
|---|---|
| G1 | net profit over the 19 years > 0 at 8, 16 and 24 bps |
| G2 | Sharpe ratio (daily, annualised, 8 bps) strictly above every base's |
| G3 | clean calendar years 2020-2026 on a firm's rules (5% daily, 10% total; on the closes and on the day's adverse extremes; a fresh $200,000 each January; 8 bps): at least as many as every base |

The challenges from every 21st session, the deflated Sharpe ratio, the placebo, the controls, a day's delay and
the handoff's own figures are reported, never gates. A setting that its own audit finds no better than what is already
followed is not carried forward: one more paper record would only add a chance of a lucky pass.

## What the audit found (`research/results/NEW-RULES-truth.md`)

**None of its six settings passed, so none is carried forward.** Each is net positive from 2008 at 8, 16 and 24 bps.
HYDRA-MAX-ALPHA and TITAN-CRISIS-V2 beat their bases' Sharpe ratios; the 50/50 blend does not. But every setting
breaks a firm's rules in more of the seven years 2020-2026 than what is already followed:
- HYDRA-MAX-ALPHA-SAFE is clean in 5 years of 7, against HYDRA-V2-SAFE's 7;
- the others are clean in 0 to 3 years of 7.

Most of the extra profit is extra size, and bitcoin is its largest source. The handoff's printed figures are not
reproduced by its own code on real daily bars.
