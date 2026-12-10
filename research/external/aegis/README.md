# The owner's SOVEREIGN-AEGIS, as received (2026-12-10)

The owner uploaded one file in the session on 2026-12-10 (about 09:05 UTC), a "Claude handoff" for SOVEREIGN-AEGIS
in a safe and a pro mode, with three words: "add this with them". It asks for the rule to be audited as the others
were, added to the paper record and sealed in a forward test, `AEGIS1-F`. **Nothing here is edited.** The file names
no person.

| File | As received | sha256 |
|---|---|---|
| `AEGIS_HANDOFF.md` | `Claude_Sovereign_Aegis.md` | `335119f3a3229be399e7d779871b81b1d799a1db3764aa70441330d796372214` |
| `strategies/sovereign_aegis.py` | the file's only code block, byte for byte | `43e243f3d6e8e4404e6667c846104d97c6c342fd6143a63294195b2cc6cb0495` |

`tests/unit/test_aegis.py` checks:
- both hashes, and that the module is the code block;
- that it has no look-ahead;
- that equities and metals are never sold short, and bitcoin only while its 20- and 60-day returns are both below -8%;
- that its caps, its per-market risk cap and its 3-sigma guard hold, in both modes.

## Status

- **EXPERIMENTAL, NOT VALIDATED, and in-sample by construction.** It was written after its author had seen every year
  it has been replayed on. Those years can find it false, never true; its test is forward.
- **More than "two upgrades".** The text calls it HYDRA-V2 with two upgrades, a faster volatility guard and a
  crisis-only bitcoin short. The code changes HYDRA-V2 (`research/external/hydra-v2/hydra_v2.py`) in five places in
  the safe mode:
  - volatility is `max(5-day, 20-day)` instead of 20-day;
  - bitcoin may be sold short at 0.70x while its 20- and 60-day returns are both below -8%;
  - a new per-market daily risk cap (`|w| x vol <= 0.75%`, pro `0.90%`);
  - `vol_core` 0.021 instead of 0.020 (pro 0.024 instead of 0.023);
  - `div_boost` 1.38 instead of 1.35 (pro 1.48 instead of 1.45).

  The pro mode also raises four caps: QQQ, SPY, IWM and GLD to 0.52, 0.62, 0.52 and 0.32.
- **It names frozen files that are not all ours.** `SOV3-F` and `HV2-F` are untouched. HYDRA-V3's file was not
  touched either. There is no `HV3-F`.
- **On the paper record, on the owner's word.** By the rule that judged the owner's rules of 2026-12-08, neither mode
  would have been carried forward. Both fall short of HYDRA-V2's Sharpe ratio, and the pro mode also of its clean
  years (`research/results/AEGIS-truth.md`). The owner asked on 2026-12-10 for it to be added. Both modes are measured
  on their own record from the close of 2026-12-10 (`scripts/aegis_book.py`, branch `aegis-book-data`), never traded.
  That record is AEGIS1-F's (`research/preregistrations/AEGIS1-F.md`), judged once on or after 2027-12-02.
- **Nothing is traded.** No MT5 connector, VPS, demo or challenge is built or bought for it.
