"""CalmCORE Agent prototype entry point."""

import argparse

import ontology
from agents import (
    comfort_agent,
    dry_bay_agent,
    mesh_agent,
    readability_agent,
    safety_agent,
    wet_bay_agent,
)
from interfaces import views

def execute_graph(scenario_id: int) -> None:
    # 1. Initialize State
    state = ontology.get_initial_state(scenario_id)

    # 2. Execute deterministic agent workflow (state machine)
    state = safety_agent.run(state)
    state = dry_bay_agent.run(state)
    state = wet_bay_agent.run(state)
    state = comfort_agent.run(state)
    state = mesh_agent.run(state)
    state = readability_agent.run(state)

    # 3. Render outputs
    views.render_all(state)

def parse_scenarios(value: str) -> list[int]:
    if value.lower() == "all":
        return [1, 2, 3]

    try:
        scenario_id = int(value)
    except ValueError as exc:
        raise SystemExit("Scenario must be 1, 2, 3, or all.") from exc

    if scenario_id not in {1, 2, 3}:
        raise SystemExit("Scenario must be 1, 2, 3, or all.")

    return [scenario_id]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CalmCORE Agent Prototype")
    parser.add_argument(
        "--scenario",
        type=str,
        required=True,
        help="Scenario to run (1, 2, 3, or all)",
    )
    args = parser.parse_args()

    for scenario_id in parse_scenarios(args.scenario):
        execute_graph(scenario_id)
