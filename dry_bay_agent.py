"""Dry Bay Agent: manages BESS, grid/islanding, and LoRaWAN status."""

import tools

def run(state: dict) -> dict:
    if state["system_mode"] == "EVENT_MODE" and not state["dry_bay"]["grid_active"]:
        action = tools.allocate_bess_power("CRITICAL_ONLY")
        state["dry_bay"]["lorawan_status"] = "ONLINE"
        state["decision_log"].append(
            f"[Dry Bay Agent] Islanding initiated. {action} LoRaWAN prioritized."
        )
    else:
        state["dry_bay"]["lorawan_status"] = "STANDBY"
        state["decision_log"].append(
            "[Dry Bay Agent] Grid active. BESS syncing. LoRaWAN on standby."
        )
    return state
