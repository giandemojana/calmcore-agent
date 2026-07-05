"""Community Mesh Agent: computes shareable surplus above protected reserve."""

def run(state: dict) -> dict:
    protected_threshold = 200

    if state["system_mode"] == "EVENT_MODE":
        available_c1 = state["wet_bay"]["c1_rainwater_L"]
        surplus = max(0, available_c1 - protected_threshold)
        state["mesh_surplus_L"] = surplus
        state["decision_log"].append(
            "[Mesh Agent] Scanning LoRaWAN. Community Virtual Basin shareable surplus "
            f"above protected reserve: {surplus}L."
        )
    else:
        state["decision_log"].append(
            "[Mesh Agent] Mesh sharing idle during non-event modes."
        )

    return state
