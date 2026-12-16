# UC01 — Image inference: approximately 80 MB vision transformer

2026-12-16 · User goal: fastest image inference with optimal acquisition cost, performance and power. This supersedes the initial YOLO-only interpretation. Use a transformer-based object detector; model weight size alone does not define compute demand. Assumption: approximately 80 decimal MB of weights at FP16, not 80 million parameters or an 80 MB INT8 model. Keep the same checkpoint in both precision tracks.

## Reference workload

RT-DETRv2-L (ResNet-50vd backbone, transformer encoder/decoder) has 42 million parameters, reported 136 GFLOPs per 640 × 640 image, and reference COCO mAP 53.4. Raw weights are approximately 84 MB at FP16 and 42 MB at INT8; activations, runtime workspace and serialized engine size are additional. The original model repository reports 108 FPS on an NVIDIA T4 with TensorRT FP16 (about 9.26 ms reciprocal); this is a reference accelerator benchmark, NOT an edge-platform comparison. [Official model and benchmark](https://github.com/lyuwenyu/RT-DETR) · [TI model adaptation](https://huggingface.co/TexasInstruments/RT-DETRv2-Detection).

## Candidate platforms (not ranked)

| Platform | Execution path to test | Price evidence | Power evidence | Matched RT-DETRv2-L latency/FPS |
|---|---|---|---|---|
| Intel Core Ultra 5 325 Lenovo Yoga Mini 16 GB | OpenVINO NPU, iGPU, CPU individually | $599.99 archived PAPI system | Full-system measurement needed | Pending |
| Intel Core Ultra 9 386H MSI Cubi NUC AI+ 16 GB | OpenVINO NPU, iGPU, CPU individually | $1,269 archived PAPI system | Full-system measurement needed | Pending |
| NVIDIA Jetson Orin Nano Super 8 GB | TensorRT GPU | $249 manufacturer launch kit price, storage extra | Measure wall power, not power-mode rating | Pending |
| NVIDIA Jetson AGX Orin 64 GB | TensorRT GPU | $3,149.99 archived PAPI kit | Measure wall power | Pending |
| NVIDIA Jetson AGX Thor 128 GB | TensorRT GPU | $4,999.99 archived PAPI kit, conflicting alternate quote | Measure wall power | Pending |
| Qualcomm Dragonwing IQ-9075 EVK 36 GB | QNN / Hexagon; check operator support and fallback | $999 archived PAPI EVK price | Measure wall power | Pending |
| AMD Ryzen AI Max+ 395 GMKtec EVO-X2 128 GB | GPU or NPU supported runtime; verify exact export | $3,649.99 archived PAPI system | Measure wall power | Pending |
| TI TDA4VH | TIDL model adaptation, precision and accuracy validation | Comparable complete kit price pending | Measure wall power | Pending |

Price basis: [PAPI archived dataset](../../references/PAPI/PAPI_master_dataset.csv) and [NVIDIA launch announcement](https://developer.nvidia.com/blog/nvidia-jetson-orin-nano-developer-kit-gets-a-super-boost/). No live price or exact comparable BOM established. All candidate rows are proposed tests, not claims of successful execution.

## Evidence and limits

- Intel lists DETR ResNet50 as a verified FP16/INT8 OpenVINO model on supported CPU/GPU/NPU targets; it is **not** proof of RT-DETRv2-L speed or exact operator support. [OpenVINO model compatibility](https://docs.openvino.ai/2026/documentation/compatibility-and-support/supported-models.html).
- Qualcomm publishes DETR-family deployments, but specific graph/operator support and IQ-9075 performance require validation. [Qualcomm AI Hub DETR](https://aihub.qualcomm.com/models/detr_resnet101).
- NVIDIA DeepStream publishes RT-DETR FP16 640×640 throughput of 208 FPS on AGX Thor and 96 FPS on AGX Orin in its own pipeline. Check exact model variant and configuration before using these values as UC01 results. [DeepStream performance](https://docs.nvidia.com/metropolis/deepstream/9.1/text/DS_Performance.html). These are separate contextual evidence, not matched benchmark entries.
- TI validates an RT-DETRv2-L adaptation on TDA4VH. Verify graph modifications, precision and mAP. [TI model card](https://huggingface.co/TexasInstruments/RT-DETRv2-Detection).
- Prior YOLO measurements are separate evidence and are not used to score this transformer case.

## Common benchmark protocol

1. Freeze exact model revision, weights hash, image resize/normalization, COCO val2017 dataset and postprocessing. Input 640 × 640; batch 1 for latency, separate batch/streams for throughput. FP16 and calibrated INT8 (report actual weight/activation precision and any fallback) are separate tracks.
2. Measure end-to-end image-to-detections latency p50/p95/p99 after warm-up; sustained FPS separately; log engine-only latency as a diagnostic. Record runtime, compiler, driver, power mode, cooling, memory peak and actual CPU/GPU/NPU execution.
3. Use same detection accuracy gate, provisionally within 1 absolute mAP point of a common FP16 reference; adjust only explicitly. Report mAP and any graph changes. Exclude unsupported runs.
4. Measure full platform DC input or AC wall power consistently at idle and under sustained workload, including CPU/accelerator/memory/cooling. Report absolute W and J/image = average workload W / sustained FPS. Peak chip TDP is not actual wall power.
5. Price comparable runnable system in USD, including required RAM, storage, power supply, cooler, carrier and software fees. Camera external and identical. Date and availability required.

## Decision metrics

- Performance: sustained FPS, p95 latency (lower is better), accuracy gate.
- Cost efficiency: FPS / system USD (or FPS per $1,000).
- Energy efficiency: FPS / W = images/J; also J/image.
- Optional TCO per million images = amortized acquisition + electricity + specified maintenance, using explicit utilization/lifetime/electricity assumptions.
- Show Pareto frontier: maximize FPS while minimizing price and energy per image under the accuracy/latency gates. Only after matched data exists, an optional single score with explicit weights: 40% FPS, 30% FPS/$, 30% FPS/W, normalized against fixed reference values. Weights are provisional; don't impute absent measurements or declare a winner from peak TOPS or unrelated models.

Next work: collect matched same-checkpoint measurements (FP16 and INT8 separately) and complete cost/power evidence. Intel's NPU versus GPU/CPU execution is particularly important; a vendor can win a particular workload even if its generic TOPS score is lower.

## Preliminary engineering estimate — INT8 scenario, not measured

A common 10% effective peak utilization is a deliberately transparent what-if assumption, not a vendor-specific fitted efficiency. Sensitivity: 5–15%. FPS = peak INT8 TOPS × utilization / 0.136 TOP/image, assuming the published 136 GFLOPs count uses the same operation convention as TOPS; if it counts MACs differently the absolute estimates scale accordingly. Assumes supported graph, no significant host fallback, comparable accuracy, and negligible overhead beyond the assumed utilization. Real throughput could fall outside the sensitivity band. Intel advertised peak density is unspecified; do not interpret the comparison as certified dense-to-dense. Power is an illustrative full-system budgeting assumption, not measured or a vendor specification. Prices are historical estimates or launch prices, not verified comparable complete BOMs.

| Platform | Engine | Peak INT8 TOPS | USD | Scenario FPS at 10% | FPS at 5–15% | Assumed W | FPS per $1k | FPS/W | Evidence caveat |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Jetson Orin Nano Super | GPU | 33 | $249.00 | 24 | 12–36 | 30 | 97.4 | 0.81 | Dense INT8; kit launch price, storage extra |
| Intel Core Ultra 5 325 | NPU | 47 | $599.99 | 35 | 17–52 | 35 | 57.6 | 0.99 | Advertised INT8; density not established |
| Intel Core Ultra 9 386H | NPU | 50 | $1269.00 | 37 | 18–55 | 45 | 29.0 | 0.82 | Advertised INT8; density not established |
| Qualcomm IQ-9075 EVK | NPU | 100 | $999.00 | 74 | 37–110 | 35 | 73.6 | 2.10 | Dense INT8; archived EVK price |
| Intel Core Ultra X7 358H | Arc B390 GPU | 122 | Unknown | 90 | 45–135 | 55 | N/A | 1.63 | Advertised INT8; density not established; complete system price pending |

### Published FP16 reference points (separate, not INT8 estimates)

- [Vision Analysis RT-DETRv2-R50](https://www.visionanalysis.org/model/rtdetrv2-r50): Jetson Orin Nano Super, TensorRT FP16, 24.2 FPS / 41.3 ms, mini500 dataset. At the $249 launch kit price this is about 97 FPS per $1k, excluding required extras. No measured watts available here.
- [NVIDIA DeepStream 9.1](https://docs.nvidia.com/metropolis/deepstream/9.1/text/DS_Performance.html): RT-DETR 640×640 FP16, 96 FPS AGX Orin and 208 FPS AGX Thor (no tracker). At historical PAPI prices, about 30.5 and 41.6 FPS per $1k respectively; model revision/pipeline not matched to the Nano measurement. Do not rank as identical tests.

Sources for scenario peaks: [Intel 325](https://www.intel.com/content/www/us/en/products/sku/245720/intel-core-ultra-5-processor-325-12m-cache-up-to-4-50-ghz/specifications.html), [Intel 386H](https://www.intel.com/content/www/us/en/products/sku/245529/intel-core-ultra-9-processor-386h-18m-cache-up-to-4-90-ghz/specifications.html), [Lenovo specifications including X7 358H](https://psref.lenovo.com/syspool/Sys/PDF/Yoga/Yoga_Mini_01IPH11/Yoga_Mini_01IPH11_Spec.html), [Qualcomm IQ-9075](https://www.qualcomm.com/internet-of-things/products/iq9-series/iq-9075), [NVIDIA Nano launch](https://developer.nvidia.com/blog/nvidia-jetson-orin-nano-developer-kit-gets-a-super-boost/), [RT-DETR model](https://github.com/lyuwenyu/RT-DETR). 

Decision: Nano leads modeled price efficiency among priced rows, Qualcomm leads modeled energy efficiency at the assumed watts, and Intel X7 358H GPU merits testing because its peak is substantially higher than the NPU-only comparisons. These are scenario outcomes, not measured winners. At equal effective utilization, the $600 Intel 325 must sustain about 58 FPS to equal Nano's observed 24.2 FPS at $249. This threshold is conditional on the historic prices and comparable accuracy and pipeline.
