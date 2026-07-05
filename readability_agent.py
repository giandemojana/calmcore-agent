def run(state: dict) -> dict:
    if state["system_mode"] == "EVENT_MODE":
        state["decision_log"].append("[Readability Agent] Emergency Readability Packet generated and ready to be shared through authorized channels.")
    else:
        state["decision_log"].append("[Readability Agent] System state is readable. Emergency packet remains on standby.")
    return state
