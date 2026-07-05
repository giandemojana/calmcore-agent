"""Deterministic simulated physical APIs for the CalmCORE prototype."""

def set_diverter_valve(route: str) -> str:
    return f"PHYSICAL API EXECUTION: Smart Diverter Valve set to '{route}'."

def allocate_bess_power(profile: str) -> str:
    return f"PHYSICAL API EXECUTION: BESS load profile adjusted to '{profile}'."

def activate_active_misting(duration_mins: int) -> str:
    return f"PHYSICAL API EXECUTION: Active Misting initiated for {duration_mins} minutes."
