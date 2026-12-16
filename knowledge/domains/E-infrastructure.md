# E. Enabling Infrastructure

**Status:** initial canonical synthesis, 2026-12-16.

### E1 — Training compute
Training needs aggregate accelerator throughput, memory capacity/bandwidth, interconnect, storage and distributed software. Activations, gradients and optimizer state add memory overhead. Input pipelines and communication can dominate utilization. DGX/CUDA and other accelerator ecosystems are examples, not measured leaders.

### E2 — Simulation compute
Physics, rendering, sensor synthesis and batched rollouts have distinct CPU/GPU/memory needs. Simulation can use dedicated servers, shared training accelerators or workstations. Evaluate fidelity and cost/energy per valid sample. Training, simulation and deployment are three logical compute roles, not necessarily three separate machines.

### E3 — Edge & real-time compute
Power, accessible bandwidth, memory capacity, latency/jitter, I/O, thermal limits and safety constrain CPU/GPU/NPU/MCU/FPGA design. TOPS with different precision and sparsity are not directly comparable. For batch-one autoregressive decoding dominated by one weight read per token, ideal tokens/s ≈ effective bandwidth / weight bytes. A 3B INT4 model has ~1.5 GB decimal raw weights before scales, KV cache and activations; 50 GB/s implies ideal ~33 tokens/s, not a guaranteed action rate. The existing 0.4 tokens/s per GB/s heuristic is illustrative. Batching, caching, action chunks and compute-bound phases change it. See [historical edge evidence](../evidence/edge-platforms.md).

### E4 — Connectivity & storage
Datacenter interconnect/storage support distributed learning; field buses, Ethernet and time synchronization support runtime. Assess bandwidth, latency/jitter, fault tolerance, retention and access control. Track model/dataset versions and lineage.

### E5 — Software foundations & interoperability
OS, RTOS, middleware (ROS 2), drivers, compilers, runtimes, APIs and formats connect layers. URDF and OpenUSD have different scopes; ONNX portability depends on operators and backends. CUDA, TensorRT, OpenVINO, PyTorch, Isaac and LeRobot span different roles. Integration, switching costs and actual portability require evidence.

## Provenance
Course synthesis based on the [Engineering Guide](../../references/VLM-VLA-Physical-AI-Engineering-Guide-2026.md), [reference catalog](../../references/README.md), [prior lecture](../evidence/lecture-1-baseline.md) and expanded [taxonomy](../ECOSYSTEM_MAP.md). Named products are examples; historical claims have not been newly verified. See [sources](../SOURCES.md) and [research queue](../RESEARCH_QUEUE.md).
