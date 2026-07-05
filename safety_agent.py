def run(state: dict) -> dict:
    if state["external_events"]["wildfire_alert"]:
        state["system_mode"] = "EVENT_MODE"
    elif state["external_events"]["temperature_c"] > 35 and state["wet_bay"]["soil_moisture_index"] < 0.4:
        state["system_mode"] = "STRESS_MODE"
    else:
        state["system_mode"] = "NORMAL_MODE"
    
    state["decision_log"].append(f"[Threshold/Safety Agent] Evaluated weak signals and action thresholds. system_mode = {state['system_mode']}.")
    return state
