import pytest

from domain.models import JunctionPhase
from domain.state_machine import validate_transition


def test_green_to_yellow():
    assert validate_transition(
        JunctionPhase.GREEN,
        JunctionPhase.YELLOW
    )


def test_yellow_to_all_red():
    assert validate_transition(
        JunctionPhase.YELLOW,
        JunctionPhase.ALL_RED
    )


def test_all_red_to_green():
    assert validate_transition(
        JunctionPhase.ALL_RED,
        JunctionPhase.GREEN
    )


def test_green_to_green_rejected():
    with pytest.raises(ValueError):
        validate_transition(
            JunctionPhase.GREEN,
            JunctionPhase.GREEN
        )