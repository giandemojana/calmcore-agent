def render_all(state: dict):
    print(f"\n{'='*50}\nSCENARIO {state['scenario_id']} EXECUTION\n{'='*50}")
    
    print("\n--- LANGGRAPH-INSPIRED DECISION LOG ---")
    for log in state["decision_log"]:
        print(log)
        
    print("\n--- RESIDENT VIEW (ZERO-UI) ---")
    if state["system_mode"] == "NORMAL_MODE":
        print("No intrusive notification.")
        print("A soft ambient reassurance cue confirms that comfort optimization is active.")
        print("Water and thermal comfort are optimized in the background.")
        print("Shower comfort is preserved through invisible optimization: Venturi modulation, DWHR and pressure stabilization.")
        print("The resident does not need to check an app.")
        print("RULE: The agent does not ration comfort. It preserves abundance through invisible optimization.")
    elif state["system_mode"] == "STRESS_MODE":
        print("Heat stress mode active.")
        print("CalmCORE has adjusted water routing in the background.")
        print("No household restriction is required. Comfort is preserved while reserves are protected.")
    elif state["system_mode"] == "EVENT_MODE":
        print("Protection mode active.")
        print("The building is preparing itself for wildfire conditions.")
        print("Emergency information is ready for authorized responders. Stay safe.")

    print("\n--- ADMIN / TECHNICAL VIEW ---")
    print(f"System Mode: {state['system_mode']}")
    print(f"Current domestic primary draw: {state['wet_bay']['primary_water_draw_L']}L")
    if state["system_mode"] == "EVENT_MODE":
        print("Pre-wet action: Active Misting enabled; domestic draw is reported separately from emergency water routing.")
    print(f"Valve Route: {state['wet_bay']['diverter_route']}")
    print(f"LoRaWAN Status: {state['dry_bay']['lorawan_status']}")
    print(f"C1 Rainwater Reserve: {state['wet_bay']['c1_rainwater_L']}L")
    print(f"C2 Treated Greywater Reserve: {state['wet_bay']['c2_greywater_L']}L")
    if state["system_mode"] == "NORMAL_MODE":
        print("Ambient cue: enabled (visual / acoustic / haptic depending on resident accessibility settings).")
    if state["system_mode"] == "EVENT_MODE":
        print(f"Mesh shareable surplus above protected reserve: {state['mesh_surplus_L']}L")
    if state["system_mode"] in ["NORMAL_MODE", "STRESS_MODE"]:
        print("Note: performance values are simulated placeholders for demonstration, not measured field data.")
    
    print("\n--- RESPONDER-READY VIEW ---")
    if state["system_mode"] == "EVENT_MODE":
        print("=== CALMCORE EMERGENCY READABILITY PACKET ===")
        print(f"MODE: {state['system_mode']}")
        print(f"WATER RESERVES (ON-SITE): C1={state['wet_bay']['c1_rainwater_L']}L, C2={state['wet_bay']['c2_greywater_L']}L")
        print(f"SHAREABLE MESH SURPLUS ABOVE PROTECTED RESERVE: {state['mesh_surplus_L']}L")
        print(f"ACCESS: {state['access_info']}")
        print("SYSTEM MAP PLACEHOLDERS: FDC / pump / shutoff / routing node locations to be configured by site owner.")
        print("RULE: The agent does not act as a firefighter. It makes the building readable to firefighters.")
        print("*DISCLAIMER: This data reflects automated on-site resilience measures. This system does not replace tactical Fire Department operations or assure fire suppression.*")
    else:
        print(f"STATUS: {state['system_mode']}. No external threats detected.")
    print("="*50 + "\n")
