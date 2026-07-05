"""Wet Bay Agent: routes water through the simulated Smart Diverter Valve."""

import tools

def run(state: dict) -> dict:
    if state["system_mode"] == "NORMAL_MODE":
        action = tools.set_diverter_valve("C2_TO_WC_AND_DWHR")
        state["wet_bay"]["diverter_route"] = "C2_TO_WC_AND_DWHR"
        state["decision_log"].append(f"[Wet Bay Agent] {action}")

    elif state["system_mode"] == "STRESS_MODE":
        action = tools.set_diverter_valve("C2_TO_SUBSURFACE")
        state["wet_bay"]["diverter_route"] = "C2_TO_SUBSURFACE"
        state["decision_log"].append(
            f"[Wet Bay Agent] Halting surface irrigation. {action}"
        )

    elif state["system_mode"] == "EVENT_MODE":
        # Prototype simplification: C1 is prioritized for pre-wet / active misting.
        # Future versions may combine C1/C2 and shared reserve logic.
        action1 = tools.set_diverter_valve("LOCK_C1_FOR_MISTING")
        action2 = tools.activate_active_misting(120)
        state["wet_bay"]["diverter_route"] = "LOCKED"
        state["decision_log"].append(f"[Wet Bay Agent] {action1} {action2}")

    return state
