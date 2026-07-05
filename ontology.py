"""CalmCORE ontology: simulated building state for the three demo scenarios."""

def get_initial_state(scenario_id: int) -> dict:
    base_state = {
        "scenario_id": scenario_id,
        "system_mode": "UNKNOWN",
        "decision_log": [],
        "wet_bay": {
            "primary_water_draw_L": 0,
            "c1_rainwater_L": 450,
            "c2_greywater_L": 120,
            "soil_moisture_index": 0.8,
            "diverter_route": "STANDARD",
        },
        "dry_bay": {
            "bess_charge_pct": 95,
            "grid_active": True,
            "lorawan_status": "OFFLINE",
        },
        "external_events": {
            "wildfire_alert": False,
            "temperature_c": 24,
            "high_demand": False,
            "owner_away": False,
        },
        "mesh_surplus_L": 0,
        "access_info": (
            "Access status: gate locked/unlocked; "
            "lockbox or authorized access instructions available."
        ),
    }

    if scenario_id == 1:
        base_state["external_events"]["high_demand"] = True

    elif scenario_id == 2:
        base_state["wet_bay"]["c1_rainwater_L"] = 100
        base_state["wet_bay"]["soil_moisture_index"] = 0.3
        base_state["external_events"]["temperature_c"] = 38
        base_state["external_events"]["high_demand"] = True

    elif scenario_id == 3:
        base_state["external_events"]["wildfire_alert"] = True
        base_state["external_events"]["owner_away"] = True
        base_state["dry_bay"]["grid_active"] = False
        base_state["access_info"] += (
            " Vehicle access: limited driveway width; "
            "responder packet flags constraint."
        )

    else:
        raise ValueError("scenario_id must be 1, 2, or 3")

    return base_state
