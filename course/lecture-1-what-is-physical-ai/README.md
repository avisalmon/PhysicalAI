# Lecture 1 — What is Physical AI? From tokens to torque

**Format:** ~60 min, slides only (no lab). **Audience:** mixed general technical audience / managers.
**Slides:** [`index.html`](./index.html) (reveal.js, works offline once the CDN assets are cached; press `S` for speaker notes).

## Learning goals

By the end of the session the audience should be able to:

1. Explain why Physical AI is a **new problem space** compared with text/image AI
   (generated vs. scraped data, irreversible mistakes, hard real-time, multi-sensor, power budgets).
2. List sensing modalities **beyond vision** (range, touch, force, proprioception, sound, chemistry, environment) and say why fusion is necessary.
3. Argue that Physical AI is **not only robotics** (AVs, drones, agriculture, factories, earth observation, self-driving labs, simulators).
4. Draw the **eight-layer stack**, place the major players on it, and describe **Intel's public footprint** and gaps.
5. Ask the right calibration question of any demo: *benchmark, selected demo, pilot, or paid deployment?*

## Run of show (60 min)

| Min | Section | Slides |
|----:|---------|--------|
| 0–5 | Title, one-line story, three circles (Physical ⊃ Embodied ⊃ Robotics) | 1–3 |
| 5–18 | **#1 New problem space**: comparison table, cost of mistakes, compound error, the loop, capability ladder, what training data looks like | 4–10 |
| 18–26 | **#2 Sensing is not only vision**: sensor zoo, why one sense is never enough | 11–13 |
| 26–32 | **#3 Not only robotics**: application map, same loop different bodies | 14–16 |
| 32–40 | **The stack**: eight layers, hierarchy inside a robot, what learned models replace | 17–20 |
| 40–48 | **#4 Where is Intel**: five strategies, Intel on the stack, strengths/gaps/opening | 21–24 |
| 48–55 | **2026 reality check**: maturity table, frontier in one line each, Israel note (optional) | 25–28 |
| 55–60 | Take-homes, course roadmap, Q&A on the sources slide | 29–31 |

If short on time, drop: the Israel slide, "same loop, different bodies", and the "what learned models replace" table.

## Key numbers used (all public)

- Compound error: 0.98^50 ≈ 36 %, 0.98^100 ≈ 13 %.
- Open X-Embodiment: > 1 M trajectories, 22 embodiments, 60 datasets, 34 labs.
- DROID: 76 k trajectories, 350 h, 564 scenes, 50 operators, 13 institutions.
- GR00T 1.7: ~3 B params, ~32 k h real + ~8 k h simulated data (NVIDIA-reported).
- Mobileye–Mentee: ~$900 M (Jan 2026). Enigma: $71 M seed (Jul 2026, reported).
- RealSense spun out of Intel in July 2025 (Intel Capital participated in the $50 M round).

## Reading list

Start here (public):

- **Course references:** [`references/`](../../references/) — the *VLM/VLA/Physical AI Engineering Guide 2026*, the *Physical AI Taxonomy & Stack* PDF, and the *PAPI* edge-platform survey.
- Intel: [OpenVINO Physical AI](https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/physical-ai.html) · [Core Ultra Series 3 for edge AI & robotics](https://newsroom.intel.com/artificial-intelligence/intel-core-ultra-series-3-for-edge-ai-robotics)
- NVIDIA: [Cosmos 3](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai) · [Isaac GR00T](https://nvidianews.nvidia.com/news/nvidia-isaac-gr00t-n1-open-humanoid-robot-foundation-model-simulation-frameworks)
- Google DeepMind: [RT-2](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/) · [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) · [Genie](https://deepmind.google/research/publications/60474/)
- Physical Intelligence: [π0](https://www.physicalintelligence.company/blog/pi0) · [openpi](https://github.com/Physical-Intelligence/openpi)
- Data: [Open X-Embodiment](https://robotic-transformer-x.github.io/) · [DROID](https://droid-dataset.github.io/) · [Octo](https://octo-models.github.io/)
- Tooling: [LeRobot](https://github.com/huggingface/lerobot) · [OpenVLA](https://github.com/openvla/openvla)
- Papers first: CLIP, Flamingo, BLIP-2, LLaVA, PaLM-E, SayCan, RT-1, ACT/ALOHA, Diffusion Policy, RT-2, Open X-Embodiment, π0, Genie.

## Content rule

This repository is public. Everything in the slides comes from public sources; Intel-related statements are limited to intel.com / newsroom.intel.com pages and independent public analysis, cited on the slide.
