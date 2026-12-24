import numpy as np

from speed_profile import fit, simulate_player, time_to


def test_recovers_a_known_player():
    p = fit(simulate_player(7.8, 9.4, 10, np.random.default_rng(3)))
    assert abs(p["a0"] - 7.8) < 0.4 and abs(p["s0"] - 9.4) < 0.4


def test_too_few_sessions_gives_no_profile():
    assert fit(simulate_player(7.8, 9.4, 3, np.random.default_rng(3))) is None


def test_more_speed_or_acceleration_is_faster_over_20_m():
    base = time_to(20, 7.5, 9.0)
    assert time_to(20, 8.5, 9.0) < base and time_to(20, 7.5, 10.0) < base
