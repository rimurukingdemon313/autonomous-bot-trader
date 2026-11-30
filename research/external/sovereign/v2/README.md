# The owner's SOVEREIGN package, second edition, as received (2026-11-28)

The owner uploaded two files in the session on 2026-11-28 (about 23:00 UTC), a "master trading system handoff" and a
"Claude handoff specification", with no message beside them. Both describe the same three rules
(SOVEREIGN-TITAN-MAX, TITAN-ULTRA, SEC-TSMOM-4), each in an "eval" and a "funded" setting, and ask for the code to
be installed and tested, for an MT5 connector, a scheduler, a kill-switch daemon and Telegram alerts, a two-week
demo soak test on a rented Windows VPS, and then prop-firm challenges. **Nothing here is edited.** Neither file names
a person; both are stored as sent.

| File | As received | sha256 |
|---|---|---|
| `MASTER_HANDOFF.md` | `Claude.md` | `55ccafacd2d11c59d25dd353fe6c10ed7cc614e3aa11e2a75be64ae610f612ff` |
| `HANDOFF_SPEC.md` | `How_.md` | `f2fc4117396a6067052ce83dc407b93d7ab3c1d2a428bc686d7b9c58e08b2f25` |
| `sovereign_top3_suite.py` | the code block of `MASTER_HANDOFF.md`, byte for byte | `ad73433e6e210b769f6394eda1110a3b3df945b24fb17d8241e4255c3194ca63` |

The two files' code blocks differ only in docstrings and in `DEFAULT_MT5_SYMBOL_MAP`, which only the master file has;
on every rule and setting they return the same weights. `tests/unit/test_sovereign_v2.py` checks the hashes, the
code block and that equivalence.

## Status

- **EXPERIMENTAL, NOT VALIDATED.** The figures in both files are their author's own backtest. No preregistered test
  on unread data has judged any of the three rules, so none is eligible for DEMO or live trading, and none is sized
  above what the risk engine allows an unvalidated rule. Their figures are never to be repeated as verified.
- **What changed from the first edition** (`../sovereign_top3_suite.py`): PanicTrim (shorts halved after a
  2.5-sigma five-day fall), lower "eval" settings, TITAN-ULTRA (12- and 28-day windows) in place of
  SOVEREIGN-TITAN-7, and a rolling five-tranche average in place of the first edition's ring, which returns the
  same weights to rounding.
- **Short selling and leverage, stated plainly** (the owner's Islamic condition asks for it): every rule sells
  short, bitcoin included, and the weights it prints for 2026-11-30 are all short; their sum can exceed the equity.
- **Execution.** No MT5 connector, scheduler, daemon or alert is built for these rules: they are unvalidated, and
  the red team below found the handoff's long-run figures do not hold on daily bars. The reasons are in
  `docs/SOVEREIGN.md`.
- **The forward record (from 2026-11-29, on the owner's word to watch only these rules; from 2026-11-30 it also
  holds HYDRA-3-ENGINE's two modes, `../../hydra/README.md`):** the six settings at
  their own weights from the close of 2026-11-27, measured and never traded (`scripts/sovereign_v2_book.py`, branch
  `sovereign-v2-book-data`).

The replay on real daily bars is `scripts/sovereign_v2_redteam.py`, with the first red team's accounting
(`scripts/sovereign_redteam.py`, unchanged); its results are `research/results/SOVEREIGN-v2-redteam.md` and `.json`.
