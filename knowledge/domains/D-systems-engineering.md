# D. Systems Engineering & Lifecycle

**Status:** initial canonical synthesis, 2026-12-16.

### D1 — Architecture & integration
Sense → model → decide → act → changed world → sense again. Specify task, operating envelope, interfaces, units, deadlines, error budgets and fallback. Partition perception, planning, policy, control and safety by timing/assurance. Learned and classical components can coexist; cloud links should not be indispensable to a local hard real-time safety loop.

### D2 — Emulation & co-simulation
Simulation models behavior; emulation reproduces execution or interfaces to specified fidelity. A virtual plant is distinct from a processor/controller emulator. MIL tests models; SIL runs software against a virtual plant; processor-in-the-loop exercises target code; HIL connects actual hardware to simulated I/O/plant. Co-simulation couples subsystems with explicit synchronization. QEMU, MathWorks, Siemens and dSPACE are illustrative families, not equivalent tools. Functional emulation does not prove cycle-accurate timing.

### D3 — Verification & validation
Verification checks requirements; validation checks intended use. Use unit/integration/regression tests, scenarios, rare events, fault injection, coverage, physical correlation and uncertainty. Measure task success, safety, recovery, latency and jitter separately. A selected demo, benchmark, pilot and paid deployment are different evidence. Under independent required steps with equal success p and no recovery, p^N: 0.98^50 ≈36.4%, 0.98^100 ≈13.3%. Real correlations and recovery change this model.

### D4 — Sim-to-real & calibration
Mismatch includes geometry, contact/friction, deformables, sensors, latency, actuators and environmental distribution. System identification estimates uncertain physical parameters; calibration aligns observations/actuation. Domain randomization, adaptation, residual learning and real fine-tuning can improve transfer but do not guarantee it. Stage real tests and measure held-out conditions. Physical measurements feed back into B4.

### D5 — Safety, security & assurance
Physical errors can be irreversible. Define hazards, operational envelope, independent supervision, safe state, emergency stops and fault responses. Secure update, access control, sensor spoofing and data integrity are relevant. No inference of certification from demos or simulator results. Regulatory requirements need separate domain-specific verification.

### D6 — Deployment & fleet operations
Release versioned models/firmware/configuration, monitor health, drift, timing, thermal state and failures; support rollback. Collect hard cases, recalibrate and retrain, then requalify. Fleet learning does not imply uncontrolled updates. Operations are distinct from model training.

## Provenance
Course synthesis based on the [Engineering Guide](../../references/VLM-VLA-Physical-AI-Engineering-Guide-2026.md), [reference catalog](../../references/README.md), [prior lecture](../evidence/lecture-1-baseline.md) and expanded [taxonomy](../ECOSYSTEM_MAP.md). Named products are examples; historical claims have not been newly verified. See [sources](../SOURCES.md) and [research queue](../RESEARCH_QUEUE.md).
