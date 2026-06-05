"""Regression tests guarding the prediction sanity invariants.

Core invariant: a clearly stronger nation must be favored over a clearly
weaker one (the original bug had Curacao beating Germany).
"""
import os
import random
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from DATA_COLLECTOR.api_service import build_match_prediction
from MODEL.team_base import team_factor
from MODEL.league_strength import league_strength_for_club
from MODEL.team_strength import get_team_strength

STRONG_VS_WEAK = [
    ("Germany", "Curacao"),
    ("Brazil", "Haiti"),
    ("Argentina", "New Zealand"),
    ("France", "Iraq"),
    ("Spain", "Qatar"),
]


@pytest.mark.parametrize("strong, weak", STRONG_VS_WEAK)
def test_strong_team_favored_over_weak(strong, weak):
    random.seed(0)
    # average probabilities over several runs to neutralize the small noise term
    wins_strong = wins_weak = 0
    for _ in range(50):
        r = build_match_prediction(strong, weak)
        wins_strong += r["probabilities"]["win_a"]
        wins_weak += r["probabilities"]["win_b"]
    assert wins_strong > wins_weak, f"{strong} should be favored over {weak}"


def test_germany_beats_curacao_every_time():
    random.seed(1)
    for _ in range(200):
        r = build_match_prediction("Germany", "Curacao")
        p = r["probabilities"]
        assert p["win_a"] > p["win_b"], "Germany must always be favored vs Curacao"


def test_prediction_is_symmetric_on_swap():
    random.seed(2)
    a = build_match_prediction("Germany", "Curacao")
    b = build_match_prediction("Curacao", "Germany")
    # Germany's win prob should be similar regardless of slot (within noise)
    assert abs(a["probabilities"]["win_a"] - b["probabilities"]["win_b"]) < 8


def test_team_factor_ordering():
    assert team_factor("Germany") > team_factor("Curacao")
    assert team_factor("Argentina") > team_factor("Iraq")
    assert 0.0 <= team_factor("Haiti") <= 1.0


def test_league_strength_ordering():
    assert league_strength_for_club("Bayern Munich") > league_strength_for_club("Terengganu FC")
    assert league_strength_for_club("Real Madrid") >= league_strength_for_club("Mamelodi Sundowns FC")
    # unknown club falls back to the weak/unknown default
    assert league_strength_for_club("Some Unknown FC") == pytest.approx(0.60)


def test_model_predictor_strength_ordering():
    assert get_team_strength("Germany") > get_team_strength("Curacao")
