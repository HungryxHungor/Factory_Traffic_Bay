from .models import JunctionPhase


ALLOWED_TRANSITIONS = {

    JunctionPhase.GREEN: JunctionPhase.YELLOW,
    JunctionPhase.YELLOW: JunctionPhase.ALL_RED,
    JunctionPhase.ALL_RED: JunctionPhase.GREEN,

}


def can_transition(current_phase, next_phase):

    return ALLOWED_TRANSITIONS.get(current_phase) == next_phase


def validate_transition(current_phase, next_phase):

    if not can_transition(current_phase, next_phase):
        
        raise ValueError(
            f"Invalid transition: {current_phase} -> {next_phase}"
        )

    return True