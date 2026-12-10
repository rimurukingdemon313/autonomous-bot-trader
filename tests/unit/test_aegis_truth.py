"""The reads the owner's funded-account plan needs (scripts/aegis_truth.py), on paths built so the answer is known: a
challenge passes at its target and fails at the first breach of either rule, FTMO's two steps need both targets in
turn, and a funded account pays out only above its cushion and is lost on the first breach."""

import numpy as np

from scripts import aegis_truth as at


def _days(n, start="2025-01-01"):
    d, out = np.datetime64(start), []
    while len(out) < n:
        if np.is_busday(d):
            out.append(str(d))
        d += 1
    return out


def test_a_challenge_passes_at_its_target_and_fails_on_either_rule():
    up = np.full(40, 0.01)
    assert at._phase(up, np.zeros(40), 0, 0.10) == ("PASS", 9)       # 1.01^10 >= 1.10 on the tenth session
    worst = np.zeros(40)
    worst[3] = -0.051
    assert at._phase(up, worst, 0, 0.10) == ("FAIL", 3)               # 5% of the day's start
    down = np.full(40, -0.02)
    assert at._phase(down, np.full(40, -0.02), 0, 0.10)[0] == "FAIL"  # 10% of the initial balance, never 5% a day
    assert at._phase(np.full(40, 0.001), np.zeros(40), 0, 0.10) == ("OPEN", None)


def test_ftmo_needs_both_steps_in_turn():
    n = 700
    r = at.ftmo_two_step(np.full(n, 0.01), np.zeros(n), step=21)
    assert r["pass_share"] == 1.0 and r["median_sessions_to_pass"] == 15.0  # 10 sessions to +10%, then 5 to +5%
    worst = np.zeros(n)
    worst[::12] = -0.06  # a breach every twelve sessions: the first step is never reached
    assert at.ftmo_two_step(np.full(n, 0.01), worst, step=21)["pass_share"] == 0.0


def test_a_funded_account_pays_only_above_its_cushion_and_is_lost_on_a_breach():
    days = _days(130)
    ret = np.full(130, 0.001)
    calm = at.funded(days, ret, np.zeros(130), cushion=0.0, months=3)
    held = at.funded(days, ret, np.zeros(130), cushion=0.10, months=3)
    assert calm["lost_share"] == 0.0 and calm["mean_paid_per_month"] > 0.0
    assert held["mean_paid_per_month"] == 0.0  # +0.1% a session (about +6.5% in three months) never fills the cushion
    worst = np.zeros(130)
    worst[30] = -0.05
    assert at.funded(days, ret, worst, cushion=0.0, months=3)["lost_share"] > 0.0
