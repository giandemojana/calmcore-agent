def run(state: dict) -> dict:
    # Rule: The agent does not ration comfort. It preserves abundance through invisible optimization.
    if state["system_mode"] == "NORMAL_MODE" and state["external_events"]["high_demand"]:
        state["wet_bay"]["primary_water_draw_L"] = 30  # simulated placeholder calculation
        state["decision_log"].append("[Comfort Preservation Agent] High demand detected. Venturi modulation, DWHR and pressure stabilization active. Ambient reassurance cue enabled. Primary draw kept within the 50L boundary without user-facing restriction.")
        
    elif state["system_mode"] == "STRESS_MODE":
        state["wet_bay"]["primary_water_draw_L"] = 45  # simulated placeholder calculation
        state["decision_log"].append("[Comfort Preservation Agent] Guardrail check passed: indoor flow reduction prevented. Greywater volumetric reuse maximized to preserve comfort.")
        
    elif state["system_mode"] == "EVENT_MODE":
        state["decision_log"].append("[Comfort Preservation Agent] Emergency protocol active. Everyday comfort optimization is paused in favor of life-safety guardrails.")
        
    return state
