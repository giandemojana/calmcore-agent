# CalmCORE Agent  
## A Zero-UI Resilience Layer for Water, Energy, Attention and Emergency Readability

CalmCORE Agent is a runnable multi-agent prototype developed for the Kaggle / Google AI Agents Capstone.

It is not a generic smart home assistant.  
It is a **zero-UI resilience layer** that helps a resilient home preserve water, energy, attention and safety under stress.

The project explores how agentic AI can support the built environment by reducing cognitive load, preserving perceived comfort, coordinating resources and making a building more readable during emergencies.

---

## Core Idea

Most smart home systems are app-centric: they rely on dashboards, alerts, notifications and manual decisions.

Under climate stress — heat, drought, wildfire risk, blackout or grid instability — this becomes a problem. People do not need more screens. They need systems that help them understand the next right action.

CalmCORE is based on a simple principle:

> **Resilience begins when a system helps people know what to do next.**

The prototype translates this principle into a small agentic workflow that classifies building conditions, routes simulated water and energy resources, preserves comfort and generates different views for different users.

---

## Guiding Principles

### 1. Strategic Abundance

> **The agent does not ration comfort. It preserves abundance through invisible optimization.**

In normal residential use, especially showering, the resident should not experience conservation as deprivation. The system preserves perceived shower comfort through a combined strategy:

- Venturi-enhanced flow perception;
- Drain Water Heat Recovery (DWHR);
- pressure stabilization;
- smart routing.

DWHR is important because CalmCORE does not only reduce primary water demand. It also recovers thermal energy from warm drain water before it is lost, helping precondition incoming water and reducing the thermal gap that the main water-heating system must cover.

Zero-UI does not mean zero feedback.  
In normal mode, the system provides a minimal **ambient reassurance cue** — visual, acoustic or haptic depending on accessibility needs — to confirm that comfort optimization is active without requiring the resident to check an app.

### 2. Emergency Readability

> **The agent does not act as a firefighter. It makes the building readable to firefighters.**

In emergency mode, CalmCORE does not claim to replace firefighters or emergency responders. Instead, it generates a responder-ready packet with the building state, water reserve status, access constraints and system map placeholders.

Its role is to reduce misunderstanding before responders arrive.

### 3. Distributed Resilience

> **A resilient home is not an isolated fortress. It is a reliable node in a trusted network.**

CalmCORE includes a simulated Community Mesh layer that calculates shareable surplus above a protected reserve threshold. No node is drained below its own emergency reserve.

---

## Prototype Status

This is a **deterministic, LangGraph-inspired multi-agent workflow**.

It does not require external LLM API keys, cloud services or live IoT connections. The goal is to provide a stable, reproducible prototype that can run locally or inside a Kaggle-style environment.

The workflow is agentic in structure, but deterministic in execution:

```text
Scenario input
→ shared system state
→ specialized agents
→ simulated physical tools
→ decision log
→ Resident / Admin / Responder views
```

This design keeps the demo reliable while making the agent architecture easy to inspect.

---

## Operating Modes

CalmCORE classifies the building into three operating states:

| Mode | Meaning |
|---|---|
| `NORMAL_MODE` | Ordinary residential use, comfort preservation and invisible optimization |
| `STRESS_MODE` | Heat, drought or resource pressure requiring adaptive routing |
| `EVENT_MODE` | Wildfire readiness, blackout or emergency conditions |

---

## Agent Architecture

The prototype includes six specialized agents.

### 1. Threshold / Safety Agent

Reads weak signals and converts them into an operational state.

Examples:

```text
high temperature + dry soil → STRESS_MODE
wildfire alert + grid down → EVENT_MODE
```

This agent represents the threshold logic of CalmCORE: when conditions become confusing or risky, the system translates them into a clear state of action.

### 2. Wet Bay Agent

Simulates water and thermal routing decisions through the Smart Diverter Valve / Routing Node.

Example routes:

```text
C2_TO_WC_AND_DWHR
C2_TO_SUBSURFACE
LOCK_C1_FOR_MISTING
```

In `NORMAL_MODE`, the Wet Bay Agent routes shower-related flow through the DWHR path to support thermal recovery while treated greywater logic supports non-potable reuse.

The prototype simplifies DWHR behavior as a simulated routing state. It does not calculate measured heat-transfer performance. Future versions may include temperature sensors, seasonal bypass logic and water-heater preconditioning control.

The prototype also simplifies pre-wet routing by prioritizing C1. Future versions may combine C1, C2 and shared reserve logic.

### 3. Dry Bay Agent

Manages simulated energy continuity.

In emergency mode, it shifts the system to critical-only power and prioritizes LoRaWAN / mesh communication.

### 4. Comfort Preservation Agent

Protects the resident’s everyday experience.

In normal use, it keeps shower comfort active through simulated Venturi modulation, Drain Water Heat Recovery (DWHR), pressure stabilization and the ambient reassurance cue.

### 5. Mesh Coordination Agent

Calculates shareable surplus above a protected reserve threshold.

This supports a Community Virtual Basin logic, where nearby nodes may coordinate resources without compromising local emergency reserves.

### 6. Emergency Readability Agent

Generates a responder-ready packet in emergency conditions.

The packet includes:

- building mode;
- water reserve status;
- shareable mesh surplus above protected reserve;
- access status;
- vehicle access constraints;
- system map placeholders;
- routing node / pump / shutoff placeholders;
- safety disclaimer.

---

## Simulated Physical Tools

Agents interact with deterministic Python functions that simulate physical APIs.

```python
set_diverter_valve(route: str)
allocate_bess_power(profile: str)
activate_active_misting(duration_mins: int)
```

This separation is intentional.  
The agentic workflow decides what should happen; deterministic tools execute predefined simulated actions.

This avoids pretending that an LLM directly controls critical physical infrastructure.

---

## Project Structure

```text
calmcore_agent_v3/
  main.py
  ontology.py
  tools.py
  requirements.txt
  README.md
  sample_output.txt

  agents/
    __init__.py
    safety_agent.py
    wet_bay_agent.py
    dry_bay_agent.py
    comfort_agent.py
    mesh_agent.py
    readability_agent.py

  interfaces/
    __init__.py
    views.py
```

---

## How to Run

Requirements:

- Python 3.9+
- No external dependencies

Run all scenarios:

```bash
python3 main.py --scenario all
```

Run one scenario:

```bash
python3 main.py --scenario 1
python3 main.py --scenario 2
python3 main.py --scenario 3
```

Expected output:

```text
SCENARIO 1 EXECUTION
SCENARIO 2 EXECUTION
SCENARIO 3 EXECUTION
```

Each scenario prints:

- LangGraph-inspired decision log;
- Resident View;
- Admin / Technical View;
- Responder-Ready View.

---

## Demo Scenarios

### Scenario 1 — Normal Comfort / Strategic Abundance

The resident is taking a shower. There is no emergency.

The system enters `NORMAL_MODE`.

The Comfort Preservation Agent activates:

- Venturi modulation;
- Drain Water Heat Recovery (DWHR);
- pressure stabilization;
- ambient reassurance cue.

The Wet Bay Agent routes the system through `C2_TO_WC_AND_DWHR`, demonstrating that everyday comfort is preserved through both water-flow optimization and thermal recovery.

The resident receives no intrusive notification and does not need to check an app.

This scenario demonstrates that conservation should not feel like punishment. It should feel like comfort preserved in the background.

---

### Scenario 2 — Drought / Heat Stress

The system detects:

- high temperature;
- dry soil;
- low rainwater reserve;
- high demand.

The system enters `STRESS_MODE`.

The Wet Bay Agent routes water toward subsurface irrigation while the Comfort Preservation Agent prevents indoor flow reduction.

This scenario demonstrates adaptive water routing without transferring stress to the resident.

---

### Scenario 3 — Wildfire Readiness / Emergency Readability

The system detects:

- wildfire alert;
- grid down;
- resident away;
- limited vehicle access;
- LoRaWAN available.

The system enters `EVENT_MODE`.

The agents perform the following actions:

- shift BESS to critical-only power;
- prioritize LoRaWAN;
- activate Active Misting;
- calculate shareable mesh surplus above protected reserve;
- generate an Emergency Readability Packet.

The Responder-Ready View includes:

- on-site C1/C2 water reserves;
- shareable mesh surplus;
- access status;
- vehicle access constraints;
- system map placeholders;
- safety disclaimer.

The agent does not claim to suppress fire.  
It makes the building more readable under emergency conditions.

---

## Guardrails

CalmCORE includes strict safety and UX guardrails.

- The agent does not replace firefighters or emergency responders.
- The system does not assure fire suppression.
- Direct firefighting use would depend on local code, water quality, access and Fire Department requirements.
- No household node is drained below its protected emergency reserve.
- Water savings are not achieved through punitive shutoff.
- Comfort degradation is not used as a conservation strategy.
- Resident-facing communication remains calm and minimal.
- Performance values are simulated placeholders, not measured field data.
- No ROI, payback or financial performance claims are included.

---

## What Is Simulated

This prototype is not a deployed building control system.

The following elements are simulated:

- sensor telemetry;
- C1 / C2 reserve levels;
- soil moisture;
- wildfire alert;
- BESS and grid status;
- LoRaWAN status;
- physical valve actuation;
- Active Misting;
- mesh surplus;
- ambient reassurance cue;
- DWHR heat-transfer performance and seasonal bypass logic;
- performance values.

The goal is to demonstrate an extensible agent architecture for resilient building behavior, not to claim a finished product.

---

## Kaggle / Google AI Agent Concepts Demonstrated

This prototype demonstrates several agentic design concepts.

### 1. Multi-Agent Workflow

Specialized agents process a shared system state in sequence:

```text
Threshold → Dry Bay → Wet Bay → Comfort → Mesh → Readability
```

### 2. Tool Use / Simulated Physical APIs

Agents call deterministic tool functions instead of directly controlling hardware.

### 3. Shared Ontology / State

The building is represented as a structured system state containing water, energy, environmental and emergency signals.

### 4. Guardrails

The workflow encodes safety and UX constraints:

- no firefighter replacement;
- no punitive water shutoff;
- no comfort deprivation;
- no reserve depletion below protected threshold.

### 5. Human-Centered AI

The prototype creates different outputs for different users:

- Resident View: calm, minimal and low-cognitive-load;
- Admin View: technical telemetry;
- Responder-Ready View: operational readability.

---

## Why It Matters

CalmCORE shows how agentic AI can move beyond chatbots and productivity tools into the built environment.

The goal is not to make a home more complicated.  
The goal is to reduce entropy.

In normal life, CalmCORE preserves comfort while saving water invisibly.  
Under climate stress, it routes resources without overwhelming the resident.  
In wildfire readiness mode, it makes the building legible for people who may need to act fast.

A resilient home should not be another dashboard.  
It should be a calm, readable and trusted node in a wider resilience network.
