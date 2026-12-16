# Virtual worlds & simulation — market deep dive (B1–B6)
Date: 2026-12-16. Global unless stated. This is a scoped evidence update, not a completed audit of all 33 cells. Public market-report summaries are commercial estimates, not audited industry revenue. No aggregation across overlapping markets.

## Market evidence
| ID | Measured market | Value / year | Leadership evidence | Intel position |
|---|---|---|---|---|
| B1 | 3D CAD software (proxy for world assets) | 12.03–13.79bn USD (2026) | No comparable individual shares; CAD is not all scene assets | Compute supplier; Gazebo environment integration, not CAD ownership |
| B2 | Computer-aided engineering (CAE; broader than robot physics) | 11.2bn USD (2025) | Douglas Insights 2025 estimates: 24.5%, 15%, 8.5%, 5.5%, 3.5% respectively; not robotics-physics shares; M&A affects attribution | CPU/GPU supplier; integrates Gazebo/DART and MuJoCo, not owner of these engines |
| B3 | 3D rendering/visualization (broader than virtual sensors) | 4.64–5.7bn USD (2026) | GMI: first five collectively 31.94% of 2025 broad rendering market; virtual sensor share unknown | Graphics compute; documented RGB-D/LiDAR/IMU simulation through Gazebo |
| B4 | Digital twin software/services (broad enterprise) | 35.2bn / 41.6bn USD (2026) | GMI 2025 $32bn denominator: Siemens 10%, Dassault 9.5%, Microsoft 5%; top five including PTC/NVIDIA 31.5% combined | Compute/edge enablement and Gazebo virtual testing; no enterprise-twin revenue share confirmed |
| B5 | Learned/hybrid world models | Unknown (2026) | No revenue shares; adoption or downloads separately measured | Cosmos3 policy support in Robotics AI Suite does not establish Intel-owned world foundation model |
| B6 | Robot simulation software/services; wider robot simulation ecosystem | 2.25bn USD narrow / 2.5–3.5bn USD wide (2026) | No comparable revenue shares; NVIDIA names four industrial OEM integrations (combined installed base >2m; not Isaac installations); research adoption is separate | Gazebo Harmonic + MuJoCo + ROS 2 integration and virtual sensors, headless and mock hardware modes; no proven commercial share parity |

### B2 — a mature engineering software market, not NVIDIA's monopoly
Douglas Insights estimates broad CAE at $11.2bn in 2025. Its vendor estimates: Synopsys/Ansys 24.5% ($2.74bn); Siemens/Altair 15% ($1.68bn); Dassault 8.5% ($0.952bn); Cadence 5.5% ($0.616bn); MathWorks 3.5% ($0.392bn). These are one analyst's estimates, not independently audited comparable segment revenues. The 2025 attribution includes acquisitions; Cadence acquired Hexagon's design and engineering business in 2026. Do not use these numbers as shares of robot physics or 2026 shares. NVIDIA and Intel are not among the separately quantified leading CAE vendors in this source. GPU/CPU sales into CAE are distinct from CAE software sales.

### B4 — enterprise twins
GMI estimates $32bn in 2025, $41.6bn in 2026. On its own 2025 denominator Siemens 10% implies $3.2bn, Dassault 9.5% implies $3.04bn and Microsoft 5% implies $1.6bn (derived, not vendor-disclosed). PTC and NVIDIA complete the five named leaders; their combined residual is 7 percentage points, not individual shares. Grand View's earlier $35.2bn estimate is a different 2026 estimate, not a denominator for GMI shares. 

### B6 — direct robot simulation and adoption
TBRC estimates software and services at $1.94bn (2025), $2.25bn (2026), $4.11bn (2030 forecast). Meticulous estimates the wider ecosystem at $2.5–3.5bn (2026), including relevant compute, synthetic data and learned worlds. These are alternatives with different boundaries, not additive. NVIDIA's March 2026 release names FANUC, ABB Robotics, Yaskawa and KUKA as integrating its simulation technology; their >2 million combined installed robots are not a count of NVIDIA installations, paid seats or market share. A 2026 literature review of 27 legged-robot DRL studies reported MuJoCo 12, PyBullet 7, Isaac Gym 5, other 3. This is a small, domain-limited literature sample, not current market share. It shows that a credible simulator landscape is not NVIDIA alone. Isaac Gym is distinct from the current Isaac Sim/Lab stack.

### Intel correction: product footprint, not parity
Intel's versioned Robotics AI Suite documentation explicitly supports Gazebo Harmonic and MuJoCo, ROS 2 Jazzy integration, simulated sensors, simulation-clock synchronization, headless testing and mock hardware. Intel is a real participant in robotics simulation integration (B1–B3/B6 and D2/D3), not just a compute supplier. Its CARLA research contribution is documented by the Computer Vision Center and belongs to the historical autonomous-driving simulation record. Gazebo and MuJoCo are third-party open-source projects; Intel integration does not imply ownership, exclusive adoption or commercial leadership. NVIDIA's product breadth, cross-stage integration and named industrial partners provide evidence of a stronger robotics AI development ecosystem. No directly comparable Intel/NVIDIA robot simulation revenue, installed base or share is established.

## Next evidence
Find supplier-reported simulation-specific revenue or active paid users on consistent definitions; investigate automotive simulation separately (Applied Intuition, dSPACE, Vector, CARLA, NVIDIA); quantify virtual sensor and orchestration submarkets only if separable. For learned world models, record model capabilities, licensed deployments and downloads separately. Do not substitute total company revenue for a cell's revenue.

## Sources
- CAD2: https://www.thebusinessresearchcompany.com/report/3d-cad-software-global-market-report
- CAD3: https://straitsresearch.com/report/3d-cad-software-market
- CAD4: https://www.mordorintelligence.com/industry-reports/3d-cad-software-market
- CAD5: https://www.researchandmarkets.com/reports/5767420/3d-cad-software-market-report
- CAE: https://www.douglasinsights.com/computer-aided-engineering-cae-market/
- TWIN2: https://www.gminsights.com/industry-analysis/digital-twin-market
- RENDER3: https://www.gminsights.com/industry-analysis/3d-rendering-market
- SIM2: https://www.thebusinessresearchcompany.com/report/robot-simulation-software-market-report
- SIM: https://www.meticulousresearch.com/meticulous-next/robot-simulation-outlook-2026-2035
- INTELSIM: https://developer.robotics.intel.com/2026.3/development-stack/components/simulation/index.html
- INTELSUITE: https://builders.intel.com/intel-technologies/software/edge-ai-suites/robotics-ai-suite
- NVPARTNERS: https://nvidianews.nvidia.com/news/nvidia-and-global-robotics-leaders-take-physical-ai-to-the-real-world
- LOCOMOTION: https://www.mdpi.com/2410-390x/10/1/8
- NVCOSMOS: https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai
- CARLA: https://www.cvc.uab.es/blog/2017/11/22/carla-an-open-source-simulator-for-autonomous-driving-research/
- Earlier rendering and digital-twin estimates: see [baseline matrix](market-landscape-2026-12-16.md).
