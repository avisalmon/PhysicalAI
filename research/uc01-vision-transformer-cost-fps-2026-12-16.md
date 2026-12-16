# UC01 — Vision Transformer price/performance: research snapshot (2026-12-16)

## Workload and KPI
RT-DETRv2-L / R50, 42M parameters, 84 MB FP16 or 42 MB INT8 weight storage, 640×640, 136 GFLOPs per image, COCO reference AP 53.4. INT8 must preserve accuracy (proposed maximum 1 AP-point drop). Same graph, preprocessing and postprocessing; report batch 1 separately from saturated throughput. Cost/FPS = complete hardware acquisition USD / sustained images per second. Not lifetime cost per processed image. No composite scores.
Source: https://github.com/lyuwenyu/RT-DETR/blob/main/README.md

## Direct evidence, prices and scope
| Device | FP16 FPS | Price input USD | USD/FPS | Scope |
|---|---:|---:|---:|---|
| Jetson Orin Nano Super | 24.2 | 399 | 16.49 | dev kit list price, accessories extra |
| RTX 5070 Ti | 103.6 | 749.99 | 7.24 | card only; not equivalent to complete kit |
| RTX 5070 Ti + host | 103.6 | 1249.99 | 12.07 | $500 host budget assumption, not a tested system |
| Tesla T4 | 108 | TBD | TBD | original authors, batch 1; different harness |
| Raspberry Pi 5 CPU | 0.6 FP32 | 95 | 158.33 | board reference price only; rounded FPS; not FP16 |
Independent benchmark: https://www.visionanalysis.org/model/rtdetrv2-r50 (both NVIDIA devices same mini500 protocol and 55.7 AP; original author protocol is different).
Price sources: https://developer.nvidia.com/embedded/faq ; https://www.microcenter.com/search/search_results.aspx?fq=category%3ABoards%2FProjects%7C734%2Cbrand%3ANVIDIA (retailer Nano $349.99, equivalent $14.46/FPS if available); https://marketplace.nvidia.com/en-us/consumer/graphics-cards/gigabyte-nvidia-geforce-rtx-5070-ti-windforce/ ; https://www.raspberrypi.com/news/1gb-raspberry-pi-5-now-available-at-45-and-memory-driven-price-rises/

## INT8 scenario sensitivity — NOT measured predictions or rank
Assuming compatible dense INT8 throughput and matching operation convention (MAC=2 operations), F = TOPS × 1000 / 136 × utilization. 5%, 10%, 20% are arbitrary sensitivities, not calibrated per-device estimates. May be unattainable due to unsupported attention, deformable sampling, quantization, memory bandwidth or fallback. Do not use sparse/INT4 metrics, or sum CPU/GPU/NPU peaks. Price inputs may be reference or illustrative; host included only as specified. A previous estimated Qualcomm 74 FPS and Intel 35 FPS correspond to 10% scenarios, not benchmarks.
| Platform | advertised TOPS | USD price input | FPS 5% | FPS 10% | FPS 20% | USD/FPS at 10% | Price/evidence caveat | source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| Intel Arc B580 | 233 | 749 | 85.66 | 171.32 | 342.65 | 4.37 | system scenario: $249 card + $500 host | [source](https://www.intel.com/content/www/us/en/products/sku/241598/intel-arc-b580-graphics/specifications.html) |
| Qualcomm IQ-9075 100 dense | 100 | 999 | 36.76 | 73.53 | 147.06 | 13.59 | previous working price assumption; exact 100 TOPS kit price not independently confirmed | [source](https://docs.qualcomm.com/bundle/publicresource/topics/80-75286-1/?product=1601111740076079) |
| Qualcomm IQ-9075 50 dense | 50 | 999 | 18.38 | 36.76 | 73.53 | 27.17 | same illustrative cost, not a quotation | [source](https://www.qualcomm.com/internet-of-things/products/iq9-series/iq-9075) |
| Intel Core Ultra 5 325 NPU | 47 | 1060 | 17.28 | 34.56 | 69.12 | 30.67 | previous working assumptions; NPU-only; reverify SKU/price | Prior discussion only |
| AMD Ryzen AI Max+ 395 NPU | 50 | 1500 | 18.38 | 36.76 | 73.53 | 40.80 | illustrative complete system price; NPU only | [source](https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-max-plus-395.html) |
| Hailo-8 + Raspberry Pi | 26 | 230 | 9.56 | 19.12 | 38.24 | 12.03 | $110 accelerator + $95 Pi reference + $25 accessories | [source](https://www.raspberrypi.com/news/raspberry-pi-ai-hat/) |
| Hailo-10H + Raspberry Pi | 20 | 320 | 7.35 | 14.71 | 29.41 | 21.76 | $200 accelerator + $95 Pi + $25 accessories; 40 TOPS is INT4, not INT8 | [source](https://physicalailab.io/en/robot-ai-computer-tracker/) |
| Axelera Metis 110m + host | 214 | 500 | 78.68 | 157.35 | 314.71 | 3.18 | illustrative $500 total; card €264.95–277.95; host and currency not quoted | [source](https://store.axelera.ai/pages/pricing) |
| TI TDA4VH | 32 | TBD | 11.76 | 23.53 | 47.06 | TBD | validated exact model; kit price and throughput not established | [source](https://huggingface.co/TexasInstruments/RT-DETRv2-Detection) |
| AMD Versal VEK280 | 179.2 | 6995 | 65.88 | 131.76 | 263.53 | 53.09 | evaluation kit price, not production BOM | [source](https://docs.amd.com/r/en-US/ug1354-xilinx-ai-sdk/VEK280-Evaluation-Board) |
| Rockchip RK3588 | 6 | 216 | 2.21 | 4.41 | 8.82 | 48.96 | board listing; operator support unverified | [source](https://www.orangepi.net/shop.html) |

## Additional deployment targets / search backlog (not scored)
Intel Arc B570, A380, Arc Pro B50/B60, Core Ultra integrated GPU and CPU separately, Xeon AMX, Gaudi 2/3; NVIDIA RTX 4060/5060/5090, Orin NX, AGX Orin, AGX Thor, L4/L40S/H100/H200/B200/GB200/GB300; AMD Radeon RX 7600/9060 XT/9070 XT, Ryzen AI 300/400, Instinct MI300X/MI350; Qualcomm IQ8275/QCS8550/QCS6490; Hailo-8L; Axelera multi-chip; MemryX MX3/MX4; SiMa.ai MLSoC, DEEPX DX-M1, Ambarella CVflow, Kneron, Kinara, Blaize, Google Coral, Google TPU, AWS Inferentia, Apple M-series, MediaTek, Rockchip, Sophgo, Huawei Ascend, Cambricon, Horizon Robotics, Mobileye; FPGA Altera Agilex 5/7, AMD Kria KV260 ($249 MSRP), Zynq UltraScale+, Versal, Achronix, Lattice. Candidates are not asserted compatible. 
TI is especially relevant: vendor validated exact L model on TDA4VH. https://huggingface.co/TexasInstruments/RT-DETRv2-Detection
FPGA references: https://www.amd.com/en/products/system-on-modules/kria/k26/kv260-vision-starter-kit.html ; https://www.sinowaytech.com/xilinx-board-vek280.html
Data center cross-check: NVIDIA measured a different R50 warehouse RT-DETR model at peak batch size: B200 >=4170 FPS, H100 >=2310, L40S >=840, L4 >=270, AGX Thor >=300, AGX Orin >=120, compute-only, different graph/weights and protocol. Do not mix with UC01 measured ranking. https://docs.nvidia.com/vss/dev/system-components/models/rt-detr-2-d-warehouse-detection

## Custom silicon economics
At 20,000 FPS the operation demand is 2.72 peta-operations/s sustained (136 GFLOPs convention). A $13.50/FPS target gives $270k maximum system price, but the new RTX 5070 Ti + $500 assumed host baseline gives ~$241k parity, ~$193k at 20% discount. Card-only parity ~$145k is not a complete system comparison. A $5/FPS goal corresponds to $100k system price. Compare multistream capacity, latency SLA, cost of hosts, power, input IO (raw 640×640 RGB uint8 ~24.6 GB/s for 20k FPS), and actual customer demand. No assertion that a single chip can achieve this.
 
## Next test protocol
Export fixed checkpoint to ONNX, validate unsupported operators (especially deformable attention), quantize against identical calibration samples, publish COCO val2017 AP, 100 warmup/1000 timed frames, report batch 1 p50/p95 latency and max sustained FPS under an explicit latency cap, wall-power and system configuration. Use complete equivalent system prices dated by seller, plus card-only marginal cost in separate column. Prioritize Intel Arc B580 and Axelera, then Qualcomm and TI, then FPGA. Research snapshot, not exhaustive; no device experiments executed and not integrated into the site UI.
