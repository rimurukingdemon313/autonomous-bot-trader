# The owner's HYDRA-V2, as received (2026-11-30)

The owner uploaded one file in the session on 2026-11-30 (about 06:55 UTC), a "Claude handoff" for HYDRA-V2, with
no message beside it. It describes one rule in two modes, HYDRA-V2-SAFE (`mode="safe"`) and HYDRA-V2-PRO
(`mode="pro"`), made to mend what this repository's truth audit of the best three found
(`research/results/SOV3-truth.md`):
- equities, metals and bitcoin become long-only (cash in a downtrend);
- oil and US long Treasuries (TLT, a new market) may go both ways;
- the caps and the 3-sigma guard are tighter.

It asks for the same audit on both modes and a verdict on buying a VPS for a demo, and for nothing to be built or
bought. **Nothing here is edited.** The file names no person.

| File | As received | sha256 |
|---|---|---|
| `HYDRA_V2_HANDOFF.md` | `Claude_Hydra_V2_Handoff.md` | `3745a0f601fa138353e32b3a553c7185d9106a1df49c2978d9c0b50c7b2a768a` |
| `hydra_v2.py` | the file's only code block, byte for byte | `3ba8f0511db998b486a6144adfa02e21aea57244a414cabbe55fffb8702a7e7f` |

`tests/unit/test_hydra_v2.py` checks both hashes, that the module is the code block, that it has no look-ahead,
that only oil and TLT are ever sold short, and that its caps and its 3-sigma guard hold in both modes.

## Status

- **EXPERIMENTAL, NOT VALIDATED, and in-sample by construction.** It was designed after its author read this
  repository's 2008-2026 truth audit, to remove what lost money in that very sample: any year from 2008 to 2026
  can find it false, never true.
- **The owner's halal condition is waived** (their word of 2026-11-30): TLT, short sales of oil and TLT, and
  leverage are allowed.
- **SOV3-F is untouched.** TLT is fetched by `scripts/hydra_v2_data.py`, which calls the SOVEREIGN fetcher unchanged
  (that file is frozen by SOV3-F), on GitHub's runner (`.github/workflows/hydra-v2-data.yml`, branch `hydra-v2-data`).
- **Execution.** No MT5 connector, VPS, demo or challenge is built or bought for it. Its two modes, as given, have
  their own forward paper record from the close of 2026-11-27 (`scripts/hydra_v2_book.py`, branch
  `hydra-v2-book-data`), measured and never traded. That record is HV2-F's (`research/preregistrations/HV2-F.md`),
  registered on 2026-11-30 before its first session closed and judged once on or after 2027-12-02.

## What the audit found (`research/results/HYDRA-V2-truth.md`)

On the years it was designed on, it beats everything tested here.
- **Profit:** +$2.00M (safe) and +$3.03M (pro) in one account from 2008, at a Sharpe ratio of 1.14 and 1.13.
- **Prop-firm rules:** all seven 2020-2026 years are clean in the safe mode, and six in the pro mode.
- **Challenges:** 85% and 83% pass from any start.

Its gain comes from holding cash instead of the shorts that lost in this sample. TLT adds nothing: the Sharpe ratio
without it is 1.20. Bitcoin is still the largest single source. In-sample by construction, it is not evidence: its
test can only be forward.
