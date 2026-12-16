# Lecture 1 — What is Physical AI? From tokens to torque

**Format:** ~60 min, slides only (no lab). **Audience:** mixed general technical audience / managers.
**Slides:** [`index.html`](./index.html) (reveal.js, 48 slides plus two vertical backups, under slide 2 and under the Helix clip, press ↓ or `DOWN`; press `S` for speaker notes, `T` to switch light / dark, `H` or the ⌂ button to jump back to the first slide). Live: <https://avisalmon.github.io/PhysicalAI/course/lecture-1-what-is-physical-ai/>.
**Needs internet** for the seven embedded YouTube clips and the CDN assets; everything else (images, chart) is local.

## Knowledge source

This lecture derives from the [canonical knowledge base](../../knowledge/README.md), [foundations](../../knowledge/FOUNDATIONS.md), [ecosystem](../../knowledge/ECOSYSTEM_MAP.md) and domain chapters A–F. Update knowledge first, then the deck and notes. Dated claims remain in the lecture evidence ledger pending primary-source review.

## Learning goals

By the end of the session the audience should be able to:

1. Say what is **genuinely different** about Physical AI versus digital AI, and what is merely "the same, only more"
   (more inputs/outputs, data collected not harvested, world-speed time **vs.** actions change the input, physical cost of mistakes, time-bounded planning).
2. List sensing modalities **beyond vision** (range, touch, force, proprioception, sound, chemistry, environment) and say why fusion is necessary.
3. Argue that Physical AI is **not only robotics** (AVs, drones, agriculture, factories, earth observation, self-driving labs, simulators).
4. Draw the **six-domain Physical AI Ecosystem Map** and relate it to the original **eight-layer system stack**; distinguish example players from evidenced market leaders.
5. Ask the right calibration question of any demo: *benchmark, selected demo, pilot, or paid deployment?*

## Run of show (60 min)

| Min | Section | Slides |
|----:|---------|--------|
| 0–8 | Title, one-line story (↓ backup: digital vs. physical AI timelines on one scale), four circles (AI ⊃ Physical ⊃ Embodied ⊃ Robotics) with examples, "is it Physical AI?" quiz, Helix 02 clip (↓ backup: the S2 / S1 / S0 architecture and the demo) | 1–5 |
| 8–22 | **#1 What is different**: same-only-more vs. genuinely new, detail table (backup), LLM / VLM / VLA in one slide, compound-error chart, the loop, try-it-at-home examples, loop in a box vs. through the world, three clocks one body (human nervous system vs. robot), DeepRacer sim-to-real, capability ladder, training data, π0 clip (optional) | 6–17 |
| 22–29 | **#2 Sensing is not only vision**: sensor zoo, why one sense is never enough | 18–20 |
| 29–35 | **#3 Not only robotics**: application map, photo grid, same loop different bodies, LaserWeeding clip (optional) | 21–25 |
| 35–42 | **The ecosystem and stack**: six-domain map, original eight layers, hierarchy inside a robot, Atlas hybrid-control clip | 26–29 |
| 42–51 | **#4 Where is Intel**: five strategies, Intel on the stack, strengths/gaps/opening, one token through a transformer (why decoding streams the whole model), the game of AI on the edge (roofline: memory, bandwidth, TOPS, price & power), head to head Orin Nano Super vs Core Ultra 258V on the same workloads, edge compute side by side, the price-vs-bandwidth map, OpenVINO Physical AI clip (optional) | 30–39 |
| 51–56 | **2026 reality check**: maturity table, frontier in one line each, Gemini Robotics 2 clip (optional), Israel note (optional) | 40–44 |
| 56–60 | Take-homes, course roadmap, Q&A on the sources slide | 45–47 |

**Pacing lesson from the dry run:** a discussion-heavy audience spent the whole hour on the first ten slides. If the room is
talkative, run the **core path** only: 1–5, 7, 9–12, 16, 19–20, 22, 27–28, 31–33, 36, 38, 41, 45. Everything else is backup or a second session.

If short on time, drop: the optional clips, the detail table (slide 8), the Israel slide and "same loop, different bodies".

Phrases to avoid on stage (dry-run feedback): "new problem space" (sounds philosophical; say *what is the same, what is bigger, what is new*),
"data must be generated" (say *harvested* for digital, *collected* for physical), and engineering-only analogies; use the bottle / shoelace / mandarin / thermostat examples.

## Ecosystem map

The new overview replaces the original stack section-divider slide without adding a horizontal slide. The eight-layer architecture slide remains immediately after it. See [the canonical taxonomy](../../knowledge/ECOSYSTEM_MAP.md) for domain and subdomain IDs, boundaries, links to the original stack, and the market research method. The map is a proposed teaching taxonomy, not a measured market ranking. Keep the existing pacing: in a short session show the map first and use the detailed system stack as backup.

## Embedded videos (official channels, YouTube)

| Slide | Clip | Why |
|------:|------|-----|
| 5 | Figure, *Introducing Helix 02* | Hook: everything in the lecture is inside this clip |
| 15 | Physical Intelligence, *Autonomous laundry folding* (π0) | Long-horizon manipulation, recovery (optional) |
| 23 | Carbon Robotics, *High Density LaserWeeding* | Physical AI with no humanoid (optional) |
| 27 | Boston Dynamics, *Atlas on a Roll: classical motor controls and whole-body RL* | The hybrid learned + classical stack |
| 34 | Intel Software, *OpenVINO Physical AI* | Intel's public inference-in-the-robot story (optional) |
| 37 | Google DeepMind, *Gemini Robotics 2 brings whole body intelligence* | Frontier demo; apply the maturity question (optional) |

Clips are lazy-loaded `youtube-nocookie.com` embeds. Pre-open the deck on the venue Wi-Fi, or skip them if offline.

## Images

Photos in [`img/`](./img/) are from Wikimedia Commons under CC BY / CC BY-SA / CC0 / public domain; see [`img/CREDITS.md`](./img/CREDITS.md) for authors and licence links (attribution is also printed on the slides).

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
