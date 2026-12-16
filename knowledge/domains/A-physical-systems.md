# A. Physical Systems & Runtime

**Status:** initial canonical synthesis, 2026-12-16.

### A1 — Embodiment & actuation
Choose the task before choosing the body. Robot arms, mobile platforms, humanoids, vehicles and stationary plants have different reachable workspaces, degrees of freedom, payload, compliance, speed and energy budgets. Mechanisms, motors, transmissions, power and thermal design set physical limits which a learned policy cannot remove.

### A2 — Sensing
RGB gives semantic detail; depth/ToF and LiDAR measure range; radar complements vision under adverse conditions; IMUs and encoders measure internal motion/state; tactile and force/torque reveal slip and contact; audio, thermal, gas and environmental sensing cover nonvisual phenomena. Calibration, coordinate frames, timestamp alignment and noise models matter. Fusion addresses complementary blind spots. A camera cannot generally recover hidden forces reliably.

### A3 — Perception & spatial understanding
Sensing acquires signals; perception estimates objects, pose, geometry and state. Detection, segmentation, tracking, depth, SLAM and sensor fusion address distinct problems. VLMs connect visual and linguistic features: CLIP aligns embeddings; generative systems combine vision encoders with language generation. Correct semantics do not guarantee metric geometry or physically valid reasoning. Use calibrated geometric/state estimation for precision.

### A4 — Runtime world representation & prediction
Maps, object state and latent representations estimate the present world. A forward model predicts p(s_next | s,a); an inverse model estimates actions given transitions. Explicit predictors can roll out candidate actions and score outcomes; policies can also encode implicit dynamics. Uncertainty, occlusions and contact limit predictive reliability. See B5 for offline model construction.

### A5 — Intelligence & decision
An LLM processes language, a VLM adds visual grounding, a VLA outputs actions conditioned on observations, instruction and usually robot state. Action outputs can be joint targets, Cartesian deltas or chunks. Policy and high-level planner may be separate; hierarchical architectures partition slow reasoning and fast reactions. VLA alone does not establish safety or general autonomy. See C4–C5.

### A6 — Action & control
Forward/inverse kinematics map joint and Cartesian coordinates. Motion planning generates feasible trajectories; feedback tracks setpoints; actuator controllers regulate current/torque/position. Action chunks amortize inference but long open-loop execution risks accumulated error. Independent limits, collision checks, watchdogs and fallback are common assurance mechanisms. Multi-rate control is fundamental; exact rates are task-specific.

## Provenance
Course synthesis based on the [Engineering Guide](../../references/VLM-VLA-Physical-AI-Engineering-Guide-2026.md), [reference catalog](../../references/README.md), [prior lecture](../evidence/lecture-1-baseline.md) and expanded [taxonomy](../ECOSYSTEM_MAP.md). Named products are examples; historical claims have not been newly verified. See [sources](../SOURCES.md) and [research queue](../RESEARCH_QUEUE.md).
