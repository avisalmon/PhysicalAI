# B. Virtual Worlds & Simulation

**Status:** initial canonical synthesis, 2026-12-16.

### B1 — World construction & assets
Build geometry, coordinate frames, articulated bodies, joints, collision shapes, masses/inertia, materials, lighting and scenarios. CAD, URDF and OpenUSD serve different roles. Visual meshes are not necessarily valid collision models. Reconstruction from scans leaves unobserved dynamics to identify. Examples: Omniverse, Isaac Sim, Gazebo.

### B2 — Computational physics
A rigid/articulated dynamics model is M(q) q_ddot + C(q,q_dot) q_dot + g(q) = tau + J(q)^T f. Mass matrix M, velocity terms C, gravity g, applied generalized force tau and contact force f define accelerations subject to constraints. Numerical integration, timestep, solver, friction, impacts and compliance affect stability and fidelity. FEM and MPM address deformables; CFD addresses fluids. Differentiable simulation estimates gradients through dynamics for optimization and identification; discontinuities complicate gradients. Examples: MuJoCo, PhysX, Newton, Drake (different scopes).

### B3 — Graphics & sensor simulation
Rendering produces images; sensor models additionally reproduce intrinsics, distortion, sampling, noise, latency, occlusion and range returns as appropriate. IMU bias, tactile and contact signals may be essential. Known virtual state can generate labels. Photorealism is distinct from physical/sensor fidelity. Examples: Isaac Sim, CARLA, Gazebo.

### B4 — Digital twins & real-to-sim
A twin is a representation linked to a specific physical asset/system, often calibrated or synchronized with measurement. Generic simulation need not be a twin. Real-to-sim constructs/calibrates virtual scenes from physical observations. Twins serve design, monitoring, maintenance or what-if analysis; validate fidelity for the intended task.

### B5 — Learned & hybrid world models
A learned dynamics model f_theta(s,a) predicts next state/observation, potentially probabilistically. Dreamer-style latent imagination can support policy learning; Cosmos and Genie illustrate generative-world approaches. Visually plausible video need not preserve contact, friction, hidden forces, momentum or geometry. Hybrid methods combine explicit equations, learned priors/residuals, uncertainty and constraints. Separate B5 from A4 runtime use and C2 synthetic experience.

### B6 — Simulation orchestration
Parallel environments, resets and GPU batching can generate experience without physical wear. Measure valid experiences per unit time/cost, not just FPS; track seeds, asset/solver versions, randomization and scenario coverage. Trade fidelity against throughput. Isaac Lab is an example learning workflow built on simulation; a physics engine is not itself a learning algorithm.

## Provenance
Course synthesis based on the [Engineering Guide](../../references/VLM-VLA-Physical-AI-Engineering-Guide-2026.md), [reference catalog](../../references/README.md), [prior lecture](../evidence/lecture-1-baseline.md) and expanded [taxonomy](../ECOSYSTEM_MAP.md). Named products are examples; historical claims have not been newly verified. See [sources](../SOURCES.md) and [research queue](../RESEARCH_QUEUE.md).

## Verified product and market follow-up (2026-12-16)
Intel Robotics AI Suite 2026.3 integrates Gazebo Harmonic and MuJoCo, ROS 2 bridges, virtual sensors, headless execution and mock hardware. This is documented simulation capability, not ownership of the open engines or evidence of market share. See [primary documentation](https://developer.robotics.intel.com/2026.3/development-stack/components/simulation/index.html) and [B1–B6 market deep dive](../markets/simulation-market-deep-dive-2026-12-16.md).
