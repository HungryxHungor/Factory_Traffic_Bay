import pytest
from domain.safety import validate_signals


def lights(n="RED", s="RED", e="RED", w="RED"):
    return {"NORTH": n, "SOUTH": s, "EAST": e, "WEST": w}


def test_north_south_green_is_allowed():
    assert validate_signals(
        lights(n="GREEN", s="GREEN")
    ) is True


@pytest.mark.parametrize("east", ["GREEN", "YELLOW"])
def test_cross_traffic_is_rejected(east):
    with pytest.raises(ValueError):
        validate_signals(lights(n="GREEN", e=east))