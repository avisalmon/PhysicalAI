# Competitive position: NVIDIA vs Intel — 2026-12-16

**Evidence-based qualitative assessment, not a market-share ranking.** The question is whether Intel is a peer across the Physical AI ecosystem, or a challenger with narrower strengths. The preliminary answer is that NVIDIA has a materially stronger integrated AI-development stack; Intel is a meaningful participant in edge execution, heterogeneous computing and deployment, without demonstrated ecosystem-wide parity. Neither company leads every physical-AI application or engineering-software market.

## Financial anchors

- NVIDIA Q3 FY2027 (ended October 25, 2026): Data Center revenue $107.6bn, Edge Computing $8.2bn. [Earnings release, November 17, 2026](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx).
- NVIDIA management stated on the November 17 call that Physical AI revenue was on track to exceed $25bn for FY2027 and had almost tripled year-on-year in Q3. This is management's forecast/classification, not an independently audited standalone segment, and includes a broader set of activities than robotics alone. [Call transcript](https://www.marketbeat.com/earnings/reports/2026-11-17-nvidia-co-stock/).
- Intel Q3 2026 (ended September 26): DCAI $7.318bn; CCPG $8.097bn, including $6.9bn notebook/desktop client revenue and $1.2bn other CCPG. The latter is not a standalone Physical AI figure. [Intel 10-Q](https://www.sec.gov/Archives/edgar/data/50863/000005086326000191/intc-20260926.htm).
- NVIDIA's quarterly Data Center revenue is about 14.7 times Intel DCAI revenue. Both include dissimilar products and workloads, so this is a segment-scale comparison, not accelerator market share, Physical AI market share, or a performance comparison. Do not divide NVIDIA's annual forecast by Intel's quarterly residual.

## Position by ecosystem domain

| Domain | NVIDIA position | Intel position | Assessment |
|---|---|---|---|
| A Runtime | Jetson, Isaac ROS, GR00T deployment | Core/Core Ultra, OpenVINO, industrial computing | Real competition in edge runtime; no comparable robotics installed-base denominator. Hardware and task-specific benchmarks required. |
| B Virtual worlds | Isaac Sim, Omniverse, Newton collaboration, Cosmos | Documented Gazebo/MuJoCo integration in Robotics AI Suite, plus compute; no comparable integrated world-model portfolio | Clear NVIDIA breadth advantage over Intel in robot simulation/world models; Siemens, Synopsys/Ansys and Dassault are independent competitors in broader industrial/physics software. No robot simulation share percentage established. |
| C Data and learning | Isaac Lab 3.0, Cosmos, GR00T, synthetic experience pipelines, DGX/CUDA | Robotics AI Suite, Physical AI Studio, remote training, dataset preparation, OpenVINO | Intel has genuine capabilities; evidence does not establish parity in model creation, training infrastructure, or developer adoption. Google DeepMind and Physical Intelligence are independent model competitors. |
| D Engineering and lifecycle | Isaac workflows for development, test and deployment | Open Edge Platform, integration and deployment tools | Neither shown to dominate all HIL, V&V, functional safety or lifecycle software. MathWorks, dSPACE, Siemens and other specialists matter. |
| E Infrastructure | Strong AI accelerator scale, CUDA, networking, Jetson | Xeon CPUs, heterogeneous edge CPUs/GPUs/NPUs, OpenVINO | NVIDIA materially ahead in AI accelerator/training ecosystem; Intel is established in x86 and a credible edge challenger. No comparable robotics-specific shares. |
| F Applications | Enables many robot and automotive OEMs | Direct enabling products plus separately identified controlled affiliate Mobileye | Neither company is a universal robot OEM or application-market leader. Attribute subsidiary revenue separately. |

## Primary product evidence

- [NVIDIA Isaac expansion, October 21, 2026](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Advances-Isaac-Platform-for-General-Purpose-Robotics-With-New-Reference-Humanoid-Frameworks-Simulation-Pipelines-and-Data/default.aspx): Isaac OS, Lab 3.0, simulation/data workflows and reference humanoid. Vendor announcement; verify actual adoption separately.
- [NVIDIA robotics partners, March 16, 2026](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-Global-Robotics-Leaders-Take-Physical-AI-to-the-Real-World/): named examples of use/partnership; not market-share data.
- [Intel Robotics AI Suite](https://builders.intel.com/intel-technologies/software/edge-ai-suites/robotics-ai-suite): release 2026.3 documents setup, remote training, dataset preparation and Cosmos3 policy variants. Supporting a model does not imply ownership of its IP or of the complete training/simulation stack.
- [OECD competition in AI infrastructure](https://www.oecd.org/en/publications/competition-in-artificial-intelligence-infrastructure_623d1874-en/full-report/component-5.html): historical estimate of NVIDIA above 80% of AI GPU chips; not a 2026 robotics-specific share.

## Research priorities

Continue both tracks: establish size for the nine unsized segments where possible, and establish vendor leadership/share on consistent denominators across all 33 segments. Prioritize B2–B6 simulation, C4/C5 learning, E1/E3 compute, and A3/A6 runtime. Separate proven revenue share from documented deployments, adoption, benchmark performance and portfolio coverage. No fabricated share or numeric score where data are missing. This brief is a preliminary strategic synthesis, not completion of the market study.

## Important refinement

The [second-pass market evidence](market-evidence-supplement-2026-12-16.md) provides a broad Edge AI 2025 estimate of Intel 8.8%, NVIDIA 9.3%, Qualcomm 15.6%. This is near parity between Intel and NVIDIA in that particular broad market, not robotics-only share. In conventional CAE/HIL/industrial hardware, specialist firms lead; NVIDIA's integrated robotics stack advantage must not be generalized to all markets. RealSense was acquired by Cognex on Dec 2, 2026 (SEC filing linked in supplement), superseding the spinout-only description.

## Simulation evidence correction
Intel's [versioned simulation documentation](https://developer.robotics.intel.com/2026.3/development-stack/components/simulation/index.html) establishes actual simulator integration, including physics and synthetic sensors, not merely hardware enablement. See [Simulation market deep dive (B1–B6)](simulation-market-deep-dive-2026-12-16.md). No comparable Intel/NVIDIA share established; mature CAE and digital-twin leadership must be considered separately.
