from .models import Direction, SignalState

NORTH_SOUTH = (Direction.NORTH, Direction.SOUTH)
EAST_WEST = (Direction.EAST, Direction.WEST)


def validate_signals(signals):


    #if both combo is unsafe
    if set(signals) != set(Direction):
        raise ValueError("all four directions are required")


    ns_active = False
    ew_active = False

    for i in NORTH_SOUTH:
        if signals[i] != SignalState.RED:
            ns_active = True
            break

    for i in EAST_WEST:
        if signals[i] != SignalState.RED:
            ew_active = True
            break

    if ns_active and ew_active:
        raise ValueError("Conflict: North+South and East+West both are active")