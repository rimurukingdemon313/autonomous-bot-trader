"""The audit of the owner's rules of 2026-12-08 (scripts/new_rules_truth.py) applies the carry rule fixed before any
of their figures was computed (research/external/top2/README.md): each gate fails alone, a tie on the Sharpe ratio is
not a pass while a tie on clean years is, every base must be beaten, and the bases are the ones the rule names."""

from scripts import new_rules as nr
from scripts import new_rules_truth as nt

ULTRA, MAX = "TITAN-ULTRA (eval)", "SOVEREIGN-TITAN-MAX (eval)"


def _new(c8=1.0, c16=1.0, c24=1.0, sharpe=1.5, clean=6):
    return {"costs": {"8bp": c8, "16bp": c16, "24bp": c24}, "sharpe": sharpe, "clean_years_on_both": clean}


BASES = {"A": {"sharpe": 1.2, "clean_years_on_both": 6}, "B": {"sharpe": 0.6, "clean_years_on_both": 2}}


def test_a_setting_better_on_every_gate_is_carried_and_each_gate_fails_alone():
    assert nt.gates(_new(), BASES)["carried_forward"]
    cases = {"G1_net_positive_at_8_16_24bp": [_new(c8=-1.0), _new(c16=0.0), _new(c24=-5.0)],
             "G2_sharpe_above_every_base": [_new(sharpe=1.2), _new(sharpe=1.1)],
             "G3_clean_years_at_least_every_base": [_new(clean=5)]}
    for gate, news in cases.items():
        for new in news:
            g = nt.gates(new, BASES)
            assert not g[gate] and not g["carried_forward"], (gate, new)
            assert all(v for k, v in g.items() if k not in (gate, "carried_forward")), (gate, new)


def test_a_tie_on_clean_years_passes_and_every_base_must_be_beaten():
    assert nt.gates(_new(clean=6), BASES)["G3_clean_years_at_least_every_base"]
    assert not nt.gates(_new(sharpe=1.0), {"A": BASES["B"], "B": {"sharpe": 1.4, "clean_years_on_both": 0}})[
        "carried_forward"]


def test_the_bases_are_the_ones_the_rule_names():
    assert set(nt.BASES) == set(nr.SETTINGS)
    for mode in ("SAFE", "PRO"):
        assert nt.BASES[f"HYDRA-MAX-ALPHA-{mode}"] == (f"HYDRA-V2-{mode}",)
        assert nt.BASES[f"TITAN-CRISIS-V2-{mode}"] == (ULTRA, MAX)
        assert nt.BASES[f"COMBO-50/50-{mode}"] == (f"HYDRA-V2-{mode}", ULTRA, MAX)
        assert nt.BASES[f"SOVEREIGN-APEX-ONE-{mode}"] == (f"HYDRA-V2-{mode}", ULTRA, MAX)
    assert nt.LAST == "2026-11-27"
