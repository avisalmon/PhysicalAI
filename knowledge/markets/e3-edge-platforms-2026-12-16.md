# E3 — Edge & real-time compute: platform drill-down

Research date: 2026-12-16. Public manufacturer specifications, not independent benchmark results. This is a selected product inventory, not a revenue ranking of individual SKUs.

## Financial context

The market map uses the broad Edge AI estimate of $25.2bn in 2025 (GMI): Qualcomm 15.6% (~$3.93bn), NVIDIA 9.3% (~$2.34bn), Intel 8.8% (~$2.22bn), remainder 66.3%. These dollar amounts are derived from the analyst estimates, not reported vendor sales. This is **not** a robotics-only or chip-only market. No product-level revenue breakdown is established. The 2026 edge-chip estimates use different definitions and must not be combined with these percentages. [Market estimate](https://www.gminsights.com/industry-analysis/edge-ai-market).

## Three leading vendors identified in the broad estimate

### Qualcomm — 15.6% (2025 broad Edge AI estimate)

| Platform / product | Compute & AI specification | Target and differentiator | Source |
|---|---|---|---|
| Dragonwing IQ10 | 18 Oryon CPU cores, GPU and multicore NPUs; up to 350 dense INT8 TOPS (700 advertised peak) | Advanced robotics, humanoids, local foundation models; announced reference design, availability by configuration not independently verified | [IQ10](https://www.qualcomm.com/internet-of-things/products/iq10-series) · [Reference design](https://www.qualcomm.com/news/onq/2026/06/dragonwing-iq10-robotics-reference-design) |
| Dragonwing IQ-9075 | Kryo CPU, Adreno GPU, Hexagon accelerators; up to 100 dense INT8 TOPS | AMRs, industrial automation, multi-camera perception and sensor fusion | [IQ-9075](https://www.qualcomm.com/internet-of-things/products/iq9-series/iq-9075) |
| Dragonwing IQ-8275 | Kryo, Adreno and Hexagon; up to 40 dense TOPS; 20-TOPS configuration also offered | Compact robots, industrial gateways, machine vision | [IQ8](https://www.qualcomm.com/internet-of-things/products/iq8-series/iq-8275) |
| Dragonwing IQ6 | Up to 1.1 TOPS (family tier) | Cost-sensitive HMI and industrial controllers | [Portfolio](https://www.qualcomm.com/news/onq/2026/08/edge-ai-next-industrial-revolution) |
| Robotics RB5 / QRB5165 | Kryo 585, Adreno 650, Hexagon DSP, Spectra ISP | Earlier robotics development platform, sensing and connectivity | [RB5 hardware](https://docs.qualcomm.com/bundle/publicresource/topics/80-88500-5/platform_hardware_overview.html) |
| Snapdragon X Elite / X2 Elite family | X Elite up to 45 NPU TOPS; X2 family advertises up to 80 NPU TOPS | AI PCs; adjacent broad edge market, not robotics-specific | [PC portfolio](https://www.qualcomm.com/laptops/products) |

Software: Qualcomm AI Engine / Hexagon, AI Hub and industrial Linux/Ubuntu/Yocto ecosystem; specific SDK compatibility varies by SoC. The IQ10 reference design emphasizes perception, reasoning and control integration. Real-time deadlines and safety must be validated at system level.

### NVIDIA — 9.3% (2025 broad Edge AI estimate)

| Platform / product | Compute & AI specification | Target and differentiator | Source |
|---|---|---|---|
| Jetson AGX Thor / T5000 | Blackwell GPU, up to 2,070 sparse FP4 TFLOPS, 128GB memory; configurable 40–130W | Humanoids, VLA inference, large local models | [Jetson modules](https://developer.nvidia.com/embedded/jetson-modules) |
| Jetson T4000 | Up to 1,200 sparse FP4 TFLOPS | Lower tier Thor module for advanced robotics | [Module comparison](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/) |
| Jetson AGX Orin 64GB | Up to 275 advertised TOPS; Ampere GPU | Multi-sensor robots and demanding edge vision | [Orin](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) |
| Jetson Orin NX 16GB | Up to 157 advertised TOPS | Compact AMRs, autonomous machines | [Orin](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) |
| Jetson Orin Nano Super dev kit | Up to 67 advertised TOPS | Entry-level robotics, local vision and generative AI | [Orin](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) |
| IGX Thor | Industrial Blackwell edge platform, safety-oriented hardware and enterprise software | Medical and industrial systems with long-term support; certification and safety case depend on configuration | [IGX](https://www.nvidia.com/en-us/edge-computing/products/igx/) |

Software: JetPack, CUDA, TensorRT, Isaac ROS; IGX adds enterprise software/support. GPU-first architecture and substantial local memory benefit large model inference. GPU throughput is not a hard real-time control guarantee.

### Intel — 8.8% (2025 broad Edge AI estimate)

| Platform / product | Compute & AI specification | Target and differentiator | Source |
|---|---|---|---|
| Core Ultra Series 3 for Edge (e.g. X9 388H family) | Up to 16 CPU cores, integrated Arc GPU and NPU; up to 180 aggregate platform TOPS, up to 50 NPU TOPS on top SKUs | Industrial and robotic heterogeneous compute; selected embedded SKUs and reference platforms | [Edge portfolio](https://www.intel.com/content/www/us/en/edge-computing/overview.html) · [Series 3 launch](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/ces-2026-intel-core-ultra-series-3-debut-first-built-on-intel-18a.html) |
| Core Ultra 200V (Core Ultra 7 258V) | 115 aggregate INT8 TOPS, of which NPU peak 47 TOPS | Low-power x86 edge/AI PCs; representative chip, qualification depends on system | [258V ARK](https://www.intel.com/content/www/us/en/products/sku/240957/intel-core-ultra-7-processor-258v-12m-cache-up-to-4-80-ghz/specifications.html) |
| Core Ultra 200S / other edge Core families | x86 CPU and SKU-dependent integrated AI acceleration | Industrial PCs with varied compute and I/O requirements; do not assume all support identical real-time features | [Edge Core Ultra portfolio](https://www.intel.com/content/www/us/en/products/details/processors/core-ultra/edge.html) |
| Core Ultra Series 3 verified robotics systems | CPU/GPU/NPU platform, e.g. AAEON CEXD-INTRBL | System-level development and deployment, combines perception, decision and control | [Verified robotics platform](https://www.intel.com/content/www/us/en/products/details/robotics.html) |

Software: OpenVINO, Robotics AI Suite 2026.3, ROS 2 integration and Intel TCC on supported platforms. [Robotics AI Suite](https://builders.intel.com/intel-technologies/software/edge-ai-suites/robotics-ai-suite) · [Industrial and robotics Series 3](https://builders.intel.com/solutionslibrary/industrial-and-robotics-innovation-with-intel-core-ultra-processors-series-3). Key differentiator is the x86 host/control ecosystem combined with integrated inference; assess specific latency, jitter and workload benchmarks.

## Additional ecosystem participants (individual financial shares unknown)

| Vendor / platform | Architecture / performance | Primary fit | Source |
|---|---|---|---|
| AMD Ryzen AI Embedded P100 | x86 CPU + Radeon GPU + NPU; up to 50 NPU TOPS on listed SKUs | Automotive displays, industrial and embedded AI | [AMD embedded](https://www.amd.com/en/products/embedded/ryzen-ai.html) · [Specifications](https://www.amd.com/en/products/specifications/embedded.html) |
| AMD Ryzen AI Embedded X100 | Up to 16 CPU cores and 126 system TOPS | Robotics and real-time industrial compute; production was expected Q4 2026, actual availability not confirmed here | [AMD X100](https://newsroom.amd.com/news/aai-2026-ryzen-ai-embedded-x100/) |
| AMD Versal AI Edge Gen 2 / Kria | Adaptive logic and AI Engines; device-specific performance | Deterministic pipelines, machine vision and low-latency I/O | [Versal](https://www.amd.com/en/products/adaptive-socs-and-fpgas/versal/gen2/ai-edge-series.html) · [Robotics](https://www.amd.com/en/solutions/robotics.html) |
| MediaTek Genio 720 / 520 | Up to 10 system TOPS; Arm CPU and integrated NPU | Low-power vision, embedded IoT and local GenAI | [Genio 720](https://www.mediatek.com/products/iot/genio-iot/genio-720) · [520](https://www.mediatek.com/products/iot/genio-iot/genio-520) |
| MediaTek Genio 1200 | Arm CPU, Mali GPU, 4.8 TOPS NPU | Embedded vision and multimedia | [Genio 1200](https://www.mediatek.com/products/iot/genio-iot/genio-1200) |
| NXP i.MX 95 / MR-NavQ95 | Cortex-A55 application cores, Cortex-M7 real-time core, Neutron NPU | Industrial safety-aware edge, split application/control tasks | [i.MX 95](https://www.nxp.com/products/i.MX95) · [MR-NavQ95](https://www.nxp.com/document/guide/getting-started-with-mr-navq95%3AGS-MR-NAVQ95) |
| Apple M5 / A19 | CPU/GPU, Neural Engine and GPU neural acceleration | Consumer on-device AI; not a general industrial robotics module | [Apple silicon ML](https://developer.apple.com/videos/play/tech-talks/111432/) |

## How to compare real robot platforms

- Separate dense INT8, sparse INT8, FP4 TFLOPS and aggregate CPU/GPU/NPU TOPS. These figures cannot be ranked directly.
- For actual model execution, use same VLA/VLM model, quantization, batch, resolution and runtime; report tokens/s, action rate, p95/p99 latency, memory capacity/bandwidth, and watts at workload.
- For real-time motion control, specify the loop period and worst-case jitter, RTOS or real-time Linux, safety partition, actuator bus and measured behavior during concurrent AI workloads.
- For commercial fit, distinguish SoC vs module vs development kit vs production system, availability, power envelope, software stack, industrial temperature and lifecycle. Pricing and SKU-level revenues remain to be researched.
- Broad Edge AI revenue near parity does not imply robot-specific parity or equal performance. Product families can be strong in different markets.

## Proposed PAPI Value Score v0.1 — transparent, adjustable

This is a new proposed composite, not a recovered historical PAPI score. Default weights: 50% dense single-engine INT8 compute per USD, 25% system RAM capacity per USD, 25% documented shared-memory peak bandwidth per USD. Normalize each to a fixed illustrative reference target (0.1 TOPS/USD, 0.04 GB/USD, 0.1 GB/s/USD) and cap each component at 1. Score = 100 × weighted sum of the three capped ratios, divided by total weights. These targets and weights are design choices, not industry standards. Missing or incomparable components contribute an uncertainty interval from zero to their maximum possible contribution, not a zero score. A complete score requires all weighted fields; do not rank incomplete intervals as measured scores. Prices are dated kit/system examples, not chip prices or verified live full-BOM quotes; RAM and bandwidth are system-level proxies, not necessarily usable by the AI engine. The score is an indicative hardware value measure, not measured model performance, software maturity, industrial qualification, or hard real-time capability. Workload and deployment requirements are separate eligibility gates. Data and prices: [PAPI source dataset](../../references/PAPI/PAPI_master_dataset.csv), [NVIDIA Orin specifications](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/), [Nano kit launch price](https://developer.nvidia.com/blog/nvidia-jetson-orin-nano-developer-kit-gets-a-super-boost/), [Qualcomm IQ-9075](https://www.qualcomm.com/internet-of-things/products/iq9-series/iq-9075). The interactive table is on the E3 website.

## PAPI Value Score v0.2 — single indicative score

The web table displays one rounded point estimate instead of an interval. Missing or incomparable normalized components are assigned 0.5 (neutral midpoint of their possible capped 0–1 contribution). This is an explicit imputation assumption, not a measured performance value or statistical estimate. Weighted evidence coverage is reported beside every score; below 75% is flagged as low coverage. The mathematical bounds remain available in the score tooltip. Do not treat provisional scores as reliable rankings. The default weights and targets are unchanged. IQ-9075 theoretical shared-memory bandwidth is calculated as 6 × 16 bits × 6,400 MT/s ÷ 8 = 76.8 GB/s, based on [Qualcomm device description](https://docs.qualcomm.com/bundle/publicresource/topics/80-73417-1) and [IQ9 product brief](https://docs.qualcomm.com/doc/87-83840-1/87-83840-1_REV_E_Qualcomm_Dragonwing_IQ9_Series_Platform_Product_Brief.pdf). Intel NPU density remains unverified; [Core Ultra 5 325 ARK](https://www.intel.com/content/www/us/en/products/sku/245720/intel-core-ultra-5-processor-325-12m-cache-up-to-4-50-ghz/specifications.html) specifies 47 INT8 peak TOPS without resolving this. Do not silently substitute an aggregate platform figure.
