# C. Data & Intelligence Development

**Status:** initial canonical synthesis, 2026-12-16.

### C1 — Physical data acquisition
Teleoperation, kinesthetic teaching, human egocentric video, experiments and deployed fleet logs yield complementary experience. A trajectory contains synchronized observations, instruction, state, actions, termination and calibration. Collection costs include equipment, operator time, safety and resets. Human video has an embodiment/action-label gap. Open X-Embodiment, DROID and Octo are examples; historical numbers remain in the evidence ledger.

### C2 — Synthetic experience generation
Simulators generate randomized scenes, scripted/expert trajectories, rollouts, failure cases and labels. Generative models can augment visual observations or propose experience, but valid actions/rewards require checking. Mix real and synthetic data and measure transfer. Randomize lighting, camera pose, mass, friction and disturbances; see D4.

### C3 — Data engineering
Record dataset version, license, embodiment, task, coordinate frames, action units, provenance, calibration, timestamps and splits. Align sensor streams, handle missing data and avoid leakage across repeated scenes. Pooling embodiments may yield positive transfer, but not automatically. Fleet deploy–collect–train loops need privacy and safety safeguards.

### C4 — Model architectures & foundation models
Representation learning and policy learning differ. Vision encoders produce features, language encoders/decoders handle goals/responses and multimodal fusion conditions an action head. VLA describes an interface/architecture; diffusion or flow matching parameterizes action distributions; RL describes a learning signal. Examples: CLIP, Flamingo, BLIP-2, LLaVA; RT-1, RT-2, ACT/ALOHA, OpenVLA, Octo, pi0, GR00T, Gemini Robotics, Helix, SmolVLA. Model versions, availability and maturity are dated claims, not stable properties.

### C5 — Learning & training methods
Behavior cloning fits demonstrated actions (e.g., minimize -log pi_theta(a|o,g)). RL maximizes expected discounted return E[sum gamma^t r_t]; PPO is one optimization method. Offline RL uses fixed experience, online RL uses interaction. Reward misspecification and covariate shift matter. Pretraining, imitation, fine-tuning and RL post-training may be combined. DeepRacer is the course example of reward-based virtual training then physical deployment. Model-based RL uses numerical or learned dynamics for imagined experience.

### C6 — Optimization & model delivery
Quantization, distillation, compression, export and action chunking reduce resource requirements under assumptions. Recheck accuracy, latency and control stability after transformations. Version the observation/action contract, preprocessing and calibration. PyTorch, ONNX, LeRobot and OpenVINO play different roles; compatibility is empirical.

## Provenance
Course synthesis based on the [Engineering Guide](../../references/VLM-VLA-Physical-AI-Engineering-Guide-2026.md), [reference catalog](../../references/README.md), [prior lecture](../evidence/lecture-1-baseline.md) and expanded [taxonomy](../ECOSYSTEM_MAP.md). Named products are examples; historical claims have not been newly verified. See [sources](../SOURCES.md) and [research queue](../RESEARCH_QUEUE.md).
