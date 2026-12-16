# Physical AI Ecosystem Map

**Version:** 0.1 — 2026-12-16 (proposed course taxonomy)

The map describes the professional and technical domains needed to design, model, learn, validate, deploy and operate Physical AI systems. It extends rather than replaces the original eight-layer system stack. Domains are not a linear hierarchy: the same capability or company can span several domains. This is not an industry standard or a claim of market dominance.

## Domains and stable subdomain IDs

[A — domain knowledge](domains/A-physical-systems.md) · [B — domain knowledge](domains/B-virtual-worlds.md) · [C — domain knowledge](domains/C-data-learning.md) · [D — domain knowledge](domains/D-systems-engineering.md) · [E — domain knowledge](domains/E-infrastructure.md) · [F — domain knowledge](domains/F-applications.md)

### A. Physical Systems & Runtime

| ID | Subdomain | Scope |
|---|---|---|
| A1 | Embodiment & actuation | Mechanisms, robot bodies, drives, power and mechatronics. |
| A2 | Sensing | Cameras, ranging, tactile, proprioception and environmental sensors. |
| A3 | Perception & spatial understanding | Fusion, detection, SLAM, geometry, state estimation. |
| A4 | Runtime world representation & prediction | Maps, state, predictive dynamics and online planning models. |
| A5 | Intelligence & decision | Task planning, VLM/VLA inference and policy execution. |
| A6 | Action & control | Motion planning, dynamics, servo loops, real-time controllers. |

### B. Virtual Worlds & Simulation

| ID | Subdomain | Scope |
|---|---|---|
| B1 | World construction & assets | CAD, scene graphs, robot descriptions, reconstruction and scenario authoring. |
| B2 | Computational physics | Rigid and articulated dynamics, contact, friction, deformables, fluids, numerical solvers and differentiable simulation. |
| B3 | Graphics & sensor simulation | Rendering, optics, camera, LiDAR, radar, IMU and tactile observation models. |
| B4 | Digital twins & real-to-sim | Asset-linked representations calibrated from physical measurements; live synchronization where required. |
| B5 | Learned & hybrid world models | Action-conditioned dynamics, latent prediction, generative environments and combinations with explicit physics. |
| B6 | Simulation orchestration | Parallel environments, scenario scheduling, fidelity trade-offs and reproducibility. |

### C. Data & Intelligence Development

| ID | Subdomain | Scope |
|---|---|---|
| C1 | Physical data acquisition | Teleoperation, human demonstrations, instrumented fleets and experiments. |
| C2 | Synthetic experience generation | Simulated trajectories, labels, scripted demonstrations and generative augmentation. |
| C3 | Data engineering | Curation, annotation, dataset storage, quality, provenance and governance. |
| C4 | Model architectures & foundation models | VLMs, VLAs, learned dynamics and action representations. |
| C5 | Learning & training methods | Imitation, reinforcement learning, self-supervision, offline learning and fine-tuning. |
| C6 | Optimization & model delivery | Evaluation during training, compression, quantization, distillation and export. |

### D. Systems Engineering & Lifecycle

| ID | Subdomain | Scope |
|---|---|---|
| D1 | Architecture & integration | Requirements, interface contracts, hardware/software co-design and integration. |
| D2 | Emulation & co-simulation | Virtual compute platforms, controller emulation, software-, processor- and hardware-in-the-loop; timing and I/O models. |
| D3 | Verification & validation | Scenario coverage, regression tests, uncertainty, fault injection and physical correlation. |
| D4 | Sim-to-real & calibration | System identification, domain randomization, adaptation and transfer validation. |
| D5 | Safety, security & assurance | Hazard analysis, operational limits, cybersecurity, independent safety mechanisms and evidence. |
| D6 | Deployment & fleet operations | Release, observability, telemetry, update, rollback and lifecycle maintenance. |

### E. Enabling Infrastructure

| ID | Subdomain | Scope |
|---|---|---|
| E1 | Training compute | Datacenter accelerators, memory and distributed training systems. |
| E2 | Simulation compute | CPU/GPU/HPC resources for physics, rendering and parallel simulation. |
| E3 | Edge & real-time compute | CPU, GPU, NPU, MCU, FPGA and embedded platforms. |
| E4 | Connectivity & storage | Networks, field buses, data platforms and storage. |
| E5 | Software foundations & interoperability | Operating systems, middleware, runtimes, compilers, APIs, formats and standards. |

### F. Applications & Markets

| ID | Subdomain | Scope |
|---|---|---|
| F1 | Industrial & logistics | Manufacturing, inspection, warehouses and material handling. |
| F2 | Mobility & field systems | Vehicles, drones, agriculture, construction and aerospace. |
| F3 | Healthcare, science & services | Medical robotics, automated laboratories and service systems. |
| F4 | Infrastructure & environment | Buildings, energy, utilities and environmental monitoring. |

## Relationship to the original stack

| Original layer | Ecosystem domains |
|---|---|
| 1 Computing infrastructure | E (training, simulation, edge, connectivity and software) |
| 2 Development & learning infrastructure | B, C, D and E |
| 3 Sensing | A2; B3 models its virtual equivalent |
| 4 Perception & spatial understanding | A3; C develops models |
| 5 World modeling | A4 runtime prediction; B1–B5 virtual environments and learned dynamics; C4 model development |
| 6 Intelligence & decision-making | A5 at runtime; C4–C6 for training |
| 7 Action & control | A1, A6; D validation and assurance |
| 8 Systems & applications | F, integrated through A and D |

## How the domains interact

Physical interaction produces real observations and demonstrations (A → C). Virtual worlds generate synthetic observations, trajectories and scenarios (B → C). Learning produces models and policies (C → D). Verification, calibration and integration qualify these for deployment (D → A); fleet telemetry improves data, simulation and subsequent releases. Infrastructure E supports all stages; applications F define requirements and economic value.

### Important boundaries

- Explicit physics solves specified mathematical dynamics (e.g. rigid-body equations, contact constraints, PDEs for fluids or deformables). Learned world models approximate future states or observations from data; plausible images alone do not guarantee physical correctness. Hybrid methods combine both.
- A digital twin is a representation associated with a particular physical asset or system, often calibrated or synchronized with measurements; a generic simulation environment need not be a twin.
- Simulation describes the behavior of a modeled system; emulation reproduces a target interface or execution behavior sufficiently for specified tests. Software-in-the-loop, hardware-in-the-loop and co-simulation can combine these approaches.
- Data generation (C2) is the production of training experience; simulation (B) supplies environments and observations. Learning (C5) uses experience to improve a policy. Runtime prediction (A4) is distinct from offline model construction (B5/C4).
- Training, simulation and deployment are separate compute roles, not necessarily three separate physical machines.

## Market research framework (future work)

Use each stable ID as a segment, but distinguish enabling technologies from end-application markets and avoid summing overlapping revenues. Map products or capabilities rather than assigning an entire vendor to one exclusive category. For each segment record:

| Field | Definition |
|---|---|
| Market boundary | Included and excluded products, unit of measurement and geography |
| Market size and growth | Revenue or shipments, currency, year, source and methodology; unknown if unsupported |
| Participants | Vendor, product, role, open-source/proprietary status and business model |
| Leadership evidence | Comparable revenue/share, installed base, adoption or benchmark evidence, separately labeled |
| Maturity | Research, early commercial or deployed, with dated evidence |
| Barriers | Integration, standards, IP, compute, data, switching costs and safety/regulatory requirements |
| Overlap | Other subdomain IDs and double-counting risks |
| Confidence | Evidence quality and date, gaps and assumptions |

No market-share figures or leadership rankings have been assigned yet. For open-source projects, adoption can be more informative than revenue; do not treat GitHub stars as market share.

## Course sources

- [Course plan](../course/COURSE_PLAN.md) and [Lecture 1](../course/lecture-1-what-is-physical-ai/README.md).
- [Reference catalog](../references/README.md), including the existing Engineering Guide and taxonomy PDF.
- [Physical AI Platform Index](../references/PAPI/README.md) covers edge compute (E3), not the entire ecosystem.

The expanded categories are an original teaching and research proposal. Product-specific claims and market estimates require separate public-source verification.
