# FTMO MT5 VPS bot: the handoff as received

`FTMO_MT5_VPS_BOT_HANDOFF.md` is the owner's handoff (received 2026-12-10 as `Claude_Ftmo_Mt5_Vps_Bot_4.md`), stored
unchanged: sha256 `b531b2cdad2597cae1fd5730807ac564dbd97efde27fd1213c1083f24768f7e9`
(`tests/test_mt5_ftmo_executor.py` checks it).

It is built as `live/mt5_ftmo_executor.py` and `live/setup_ftmo_vps.bat`. Its code could not run as written (it
imports a `strategies` package that is not at the repository root), and several of its safety claims did not hold
in its own code; every change, and why, is listed in [live/README.md](../../../live/README.md).
