# Compute and silicon opportunity map — all 33 ecosystem cells

2026-12-16 · Strategic screening, not an audited Intel TAM. Keep chips, modules/platforms and downstream applications separate. The four horizontal monetization buckets E1–E4 are the primary ledger; A–D/F are workload and vertical views that cross-reference those buckets. E5 enables adoption. A multifunction processor may execute multiple workloads but its sales must be attributed once. Chip revenue and module/system revenue must never be added along the same supply chain. Market anchors use different scopes; no total is asserted. Intel direct business and controlled affiliates are separate.

## Market anchors

| ID | Measured scope | Annual USD estimate | Limit | Source |
|---|---|---|---|---|
| E3 | Edge AI chips (all device types) | $27.3bn (2025); $36.2bn (2026 forecast) | Direct broad chip market; includes phones and PCs, not Physical AI only. | [Source](https://www.grandviewresearch.com/industry-analysis/edge-artificial-intelligence-chips-market) |
| E3 | Edge AI hardware | $25.08bn (2025); $30.74bn (2026 forecast) | Alternative broader market with different methodology; not additive to chip estimate. | [Source](https://www.mordorintelligence.com/industry-reports/edge-ai-hardware-market) |
| A6 → E3 | PC-based multi-axis motion controllers | $1.133bn (2025) | Controller/platform revenue, not processor revenue; narrower A6 proxy. | [Source](https://www.marketresearch.com/LP-Information-Inc-v4134/Global-PC-Based-Multi-Axis-43357869/) |
| A6 → E3 | Real-time industrial processor modules | $15.258bn (2025) | Broad module estimate includes CNC and industrial applications, single commercial source; not motion-only. | [Source](https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Real-time-Industrial-Processor-46028438/) |
| E2 | HPC and AI for science spending | ~$70bn (2025) | Servers, storage, software, services and cloud; contextual only, not simulation silicon. | [Source](https://www.hpcwire.com/2026/06/23/slicing-and-dicing-the-hpc-ai-market-with-hyperion-research/) |
| E1 | Data-center AI chips | $196.4bn (2025) | Commercial analyst estimate, all AI training and inference; no Physical AI allocation. | [Source](https://www.emergenresearch.com/industry-report/data-center-ai-chips-market) |
| E4 | Ethernet controller chips | $5.11bn (2025); $5.83bn (2026 forecast) | Broad chip market, not all networking hardware or Physical AI-specific. | [Source](https://www.emergenresearch.com/industry-report/ethernet-controller-chip-market) |
| F2 → E3 | ADAS/autonomous-driving processing semiconductors | ~$5.6bn (2025) | McKinsey estimate specifically for processing chips; excludes full ADAS systems; overlaps edge chips. | [Source](https://www.mckinsey.com/industries/automotive-and-assembly/our-insights/reinventing-autonomous-driving-in-the-age-of-generative-ai) |

## All 33 cells — compute extraction

| ID / domain | Compute component to isolate | Revenue attribution | Intel relevance |
|---|---|---|---|
| A1 Embodiment & actuation | Embedded motor/drive controller MCU, DSP, FPGA and compute modules; exclude motors, power stages and robot mechanics. | E3 | Adjacent; mainstream motor-control MCUs not an established Intel leadership area. |
| A2 Sensing | Sensor-side ISP, DSP, vision SoC and FPGA; exclude sensor transducers, optics and sensing elements. | E3 | Selective; Intel's opportunity is processing, not sensor manufacturing. |
| A3 Perception & spatial understanding | Vision inference CPU/GPU/NPU, FPGA and industrial vision PC; exclude cameras and vision software. | E3 | High; Core Ultra, OpenVINO and edge platforms. |
| A4 Runtime world representation & prediction | Onboard SLAM, predictive state and world-model inference processors. | E3 | High but workload, not an additional chip market. |
| A5 Intelligence & decision | Onboard VLM/VLA inference CPU/GPU/NPU and memory-rich modules. | E3 | High; compare against Jetson and Dragonwing. |
| A6 Action & control | Real-time motion controller processor, industrial PC or FPGA; exclude motors, servo drives and software-only revenue. | E3 | High in PC-based control; direct silicon size unknown. |
| B1 World construction & assets | CAD workstation CPU/GPU and asset generation compute; exclude CAD licenses. | E2 | Demand channel. |
| B2 Computational physics | CPU/GPU/HPC for physics solvers; exclude CAE software revenue. | E2 | High demand channel; Xeon and GPU ecosystem. |
| B3 Graphics & sensor simulation | Rendering and virtual sensor simulation GPUs/CPUs; exclude graphics software revenue. | E2 | High demand channel, GPU competition. |
| B4 Digital twins & real-to-sim | Twin simulation servers and edge gateways; exclude twin software and consulting. | E2/E3 | Demand channel; separate cloud and edge. |
| B5 Learned & hybrid world models | Model-training accelerators and simulation/inference compute; exclude model licensing. | E1/E2 | Demand channel, not separately additive. |
| B6 Simulation orchestration | Parallel simulation clusters and server processors; exclude orchestration software. | E2 | High demand channel. |
| C1 Physical data acquisition | On-robot logging and teleoperation edge processors; exclude labor and data sales. | E3 | Demand channel. |
| C2 Synthetic experience generation | Synthetic-data generation CPU/GPU and storage/network hardware; exclude synthetic dataset revenue. | E2/E4 | Demand channel. |
| C3 Data engineering | Data processing servers and storage/network hardware; exclude data curation services. | E1/E4 | Adjacent, generic infrastructure. |
| C4 Model architectures & foundation models | Foundation-model training and deployment accelerators; exclude model IP and license revenue. | E1/E3 | High demand channel. |
| C5 Learning & training methods | Training accelerator and host CPU systems; exclude algorithms/framework licensing. | E1 | High demand channel. |
| C6 Optimization & model delivery | Build/test compute and target inference devices; exclude optimization software licenses. | E1/E3 | High demand channel. |
| D1 Architecture & integration | Industrial PC, embedded modules and integration boards; exclude integration labor/services. | E3 | High demand channel. |
| D2 Emulation & co-simulation | HIL real-time processors, FPGAs and emulation platforms; exclude instruments/I/O and software where separable. | E2/E3 | High specialist opportunity; quantify HIL compute content separately. |
| D3 Verification & validation | Verification servers, test accelerators and real-time test targets; exclude verification services. | E2/E3 | Demand channel. |
| D4 Sim-to-real & calibration | Simulation and deployment platforms used for transfer/calibration; exclude method/service revenue. | E2/E3 | Demand channel. |
| D5 Safety, security & assurance | Security processors, TPM, trusted execution and safety MCUs; exclude cybersecurity software, consulting and safety certification. | E3/E4 | Selective; safety-certified MCU market not assumed Intel share. |
| D6 Deployment & fleet operations | Fleet edge gateways and server compute; exclude fleet-management SaaS. | E3/E4 | Demand channel. |
| E1 Training compute | Data-center AI accelerators and host CPUs; distinguish training and inference usage, chip and system revenue. | E1 | Direct core silicon market; Physical AI training-only size unknown. |
| E2 Simulation compute | HPC/server and workstation CPUs/GPUs for simulation; distinguish physics/rendering and cloud services. | E2 | Direct compute market; simulation-only denominator unknown. |
| E3 Edge & real-time compute | Edge CPU/GPU/NPU/MCU/FPGA, compute modules and complete edge PCs; split vision, planning, control and general edge without double-counting multipurpose SoCs. | E3 | Direct primary focus; existing product drill-down and PAPI. |
| E4 Connectivity & storage | Ethernet controllers, NICs, IPUs/DPUs, network ASICs and storage controllers; exclude switches/appliances and memory media unless explicitly scoped. | E4 | Direct adjacent silicon opportunity; not all networking or storage is Intel-addressable. |
| E5 Software foundations & interoperability | Compilers, runtimes, OS and middleware enable silicon adoption; no independent compute-hardware sale. | — | Software enabler; exclude from hardware TAM. |
| F1 Industrial & logistics | Robot/industrial compute modules and controllers, vision accelerators; exclude complete robots, warehouses and integration. | E3 | Vertical demand channel. |
| F2 Mobility & field systems | ADAS/autonomy SoCs, vehicle compute platforms and agricultural/drone processors; exclude vehicle and complete robot revenue. | E3 | Vertical opportunity; Mobileye separately identified, not Intel direct sales. |
| F3 Healthcare, science & services | Medical/scientific embedded compute and imaging accelerators; exclude surgical systems and services. | E3/E2 | Vertical demand channel; qualification constraints. |
| F4 Infrastructure & environment | Building/utility gateways and environmental compute; exclude BMS equipment/services. | E3/E4 | Vertical demand channel. |

## Research priority

1. E3: refine broad edge market into Physical AI processors and compute platforms; use PAPI for exact products and prices.
2. E1/E2: quantify workload allocation for physical-AI training and simulation, distinguishing data-center accelerators, host CPUs, workstation GPUs and cloud services. The same hardware can serve both workloads.
3. E4: size controller silicon and network cards separately, then isolate industrial/robotics and AI-cluster demand.
4. A3/A6/D2: split vision-processing, real-time control and HIL compute from finished equipment/software; attribute silicon sales to E3/E2.
5. F2: compare automotive processors, including Mobileye separately; do not treat full ADAS revenue as chip revenue.

For every narrow segment, collect units × semiconductor ASP, module shipments × module ASP, comparable supplier shares and dates. Unknown is not zero. All other rows remain demand tags until independently measured. Preserve original ecosystem taxonomy and market view.
