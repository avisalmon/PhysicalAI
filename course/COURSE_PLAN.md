# Physical AI — Course Plan

**Status:** draft v0.3 (2026-12-16)
**Audience:** mixed technical audience and managers. Comfortable with software/hardware concepts; no robotics or ML background assumed.
**Format:** short lecture series, 5 lectures × ~60 min. Lecture-only: slides, speaker notes, reading list. No labs.
**Delivery:** web slides (Markdown → reveal.js), published on GitHub Pages from this repo.
**Knowledge source:** [`knowledge/`](../knowledge/README.md) is canonical. Public input material remains in [`references/`](../references/README.md). The syllabus and all teaching products are downstream derivatives.

---

## Course goals

After the series, a participant can:

1. Define Physical AI and explain how it differs from "AI that outputs text" and from classical robotics.
2. Describe the original eight-layer system stack and the broader [Physical AI Ecosystem Map](../knowledge/ECOSYSTEM_MAP.md): physical runtime, virtual worlds, data and learning, systems engineering, enabling infrastructure, and application markets. Explain how the domains interact.
3. Explain what VLMs, VLAs, world models, and foundation policies are and what they can and cannot do today.
4. Explain why robot data is the binding constraint and the main strategies to work around it.
5. Read the 2026 industry landscape critically: who does what, what is production-ready vs. research, and what the hard open problems are.
6. Make informed decisions about compute: training vs. edge, hierarchical architecture, safety envelopes.

## Design principles

- **Spine, then layers.** Lecture 1 sets a mental model (the stack); every later lecture plugs into it.
- **Honest maturity labels.** Every capability is tagged *deployed / early-commercial / research* with evidence.
- **One memorable number per section.** E.g. 50 steps × 98 % = 36 %; >1 M trajectories in Open X-Embodiment.
- **Managers can follow, engineers aren't bored.** Core slides are concept-level; "deeper dive" slides are marked and optional.
- **Cite everything.** Each lecture ends with a reading list; claims link to public sources.

---

## Lecture outline

### Lecture 1 — What is Physical AI? From tokens to torque
*Why now, what it is, and the mental model for the rest of the course.*

- Definition: AI systems that perceive, reason about, and act in the physical world.
- The paradigm shift: language AI went narrow → foundation models; robotics is attempting the same transition.
- The critical difference: a wrong token is deleted; a wrong action breaks a glass, hurts a person, or reaches an unrecoverable state.
- Classical robotics vs. learned robotics — where each wins.
- **The Physical AI Ecosystem Map** (taxonomy spine): six professional and market domains — A Physical Systems & Runtime; B Virtual Worlds & Simulation; C Data & Intelligence Development; D Systems Engineering & Lifecycle; E Enabling Infrastructure; F Applications & Markets. See [ECOSYSTEM_MAP.md](../knowledge/ECOSYSTEM_MAP.md) for stable subdomain IDs and the market research framework.
- Preserve the original eight-layer system stack as a complementary architecture view. Show the loop from virtual world and physical data to training, validation, deployment and feedback.
- Capability ladder: VLM → VLA → world model → autonomous agent.
- Where we are in 2026: open-vocabulary perception (deployed), tabletop manipulation (early-commercial), household autonomy (research).

**Learning goals:** define Physical AI; sketch the stack; state why physical errors change the engineering problem.

**Format note (after the first dry run):** a talkative room spends the full hour on the framing alone. Plan Lecture 1 as
a 60-minute core (four circles with examples, "same-only-more vs. genuinely new", the loop, everyday examples) plus an
optional second hour for the stack, Intel, and the maturity check. A half-day variant adds a safety / security /
real-time module and a hands-on lab.
**Reading:** Engineering Guide §Executive overview; Taxonomy Part 1 (intro).

### Lecture 2 — Sensing, perception, and world models
*How a machine builds a picture of the world it can act on.*

- Sensors and what they output: cameras, depth/ToF, LiDAR, radar, IMU, tactile, force/torque, audio. Strengths, failure modes, sensor fusion.
- Perception tasks: detection, tracking, localization, SLAM, semantic mapping, 3D/4D representations, state estimation.
- Vision-Language Models: CLIP → generative VLMs (Flamingo, BLIP-2, LLaVA, Gemini/GPT-class). Grounding, open-vocabulary detection, spatial reasoning.
- Limits: a VLM "reasoning about an image" does not guarantee Euclidean geometry, object permanence, or Newtonian physics. Hallucination.
- World models: predicting consequences before acting (Genie, Cosmos, DreamGen). Why prediction matters for safe action. Distinguish learned prediction from explicit numerical physics, calibrated digital twins and virtual sensor observations.

**Learning goals:** name sensors and their outputs; explain SLAM in one sentence; explain what a VLM gives a robot and what it doesn't.
**Reading:** Taxonomy §Sensing, §Perception, §World Modeling; Engineering Guide §Foundations.

### Lecture 3 — Decision and action: VLAs and foundation policies
*From "describe what to do" to "do it."*

- Decision layer: task planning, LLM-as-planner, hierarchical reasoning (Gemini Robotics-ER style).
- Action layer: controllers, motion planning, IK, servo loops. What stays classical and why.
- Policy learning primer: behavior cloning, ACT, Diffusion Policy. Representation learning vs. policy learning.
- Vision-Language-Action models: RT-1 → RT-2 → OpenVLA → π0 family → GR00T → Gemini Robotics 2 → Helix 02. Actions as tokens vs. continuous action chunks.
- Architecture debate: end-to-end monolith (Figure) vs. hierarchical split-brain (Google DeepMind). The emerging consensus: *foundation model around a hard real-time robotic kernel.*
- Hard problems: compound error (50 steps at 98 % → ~36 %), long-horizon tasks, embodiment transfer, dexterity, contact physics.

**Learning goals:** explain VLM vs. VLA; describe the hierarchical stack and why safety lives at the bottom; quote the compound-error math.
**Reading:** Engineering Guide §Foundations, §Architectures, §High-horizon challenges; Taxonomy §Intelligence & Decision-Making, §Action & Control.

### Lecture 4 — The data bottleneck
*Why robot data is the real constraint, and the strategies around it.*

- Internet text is free to copy; robot trajectories need robots, teleoperators, safety supervisors, calibration, and time.
- Collection channels: teleoperation (leader arms, VR), kinesthetic teaching, simulation + domain randomization, egocentric human video, synthetic trajectories from world models.
- Virtual development overview: world construction, numerical physics, sensor simulation, synthetic trajectories, parallel training, emulation and co-simulation, verification and sim-to-real. Cross-reference domains B, C and D of the ecosystem map; decide later whether a dedicated lecture is needed.
- Pooling and positive transfer: Open X-Embodiment (>1 M trajectories, 22 embodiments, 60 datasets), DROID (76 k trajectories, 13 institutions), Octo (~100 demos to adapt).
- The embodiment gap: what human video can and cannot teach.
- The data flywheel: deploy → collect → train → deploy more tasks. Who owns the flywheel (fleet operators) and why that matters strategically.
- Open ecosystem: LeRobot, SmolVLA, open datasets.

**Learning goals:** explain why data, not architecture, is the bottleneck; list five data channels with their trade-offs; explain positive transfer.
**Reading:** Engineering Guide §Data; Taxonomy §Development & Learning Infrastructure.

### Lecture 5 — Compute, industry landscape, and the road to 2030
*Silicon, players, maturity, and what to watch.*

- Training vs. simulation vs. edge compute: distinguish the three logical compute roles, which can share physical hardware. Map the industry using the stable ecosystem subdomains rather than edge silicon alone.
- Training vs. edge compute: datacenter accelerators (FLOPS, memory bandwidth) vs. on-robot SoCs (power envelope, latency, determinism, safety).
- The hierarchical runtime: slow reasoning (cloud/SoC) vs. fast real-time safety and motor loops on-device. Action shields, fallback controllers.
- Edge platform landscape: Jetson-class modules, x86 mini-PCs with NPUs, AI accelerators and HATs — using the PAPI survey as a public, evidence-based map. Vendor positioning (NVIDIA vertical stack; x86/OpenVINO alternatives) from public sources only.
- The 2026 players and their strategies: Google DeepMind, NVIDIA, Physical Intelligence, Figure, Hugging Face; hardware makers (Boston Dynamics, Agility, Apptronik); regional ecosystems (Israel case study: strong upstream AI/semis, weak downstream fleet scaling).
- Maturity reality check: deployed vs. early-commercial vs. research, with evidence.
- 2026–2030 outlook: learned hierarchy, safety architectures, embodiment transfer, what would change the picture.
- What to learn next (for engineers) and what to watch (for managers).

**Learning goals:** contrast training and edge requirements; explain the hierarchical safety runtime; place major players on the stack; give a calibrated maturity judgment.
**Reading:** Engineering Guide §Hardware, §Landscape, §Israel, §Road ahead; PAPI report; Taxonomy §Computing Infrastructure, §Systems & Applications.

---

## Per-lecture deliverables

Each lecture lives in `course/lecture-N-slug/` and contains:

| File | Purpose |
|------|---------|
| `slides.md` | Markdown slide source (reveal.js); speaker notes inline via `Note:` blocks |
| `notes.md` | Expanded speaker notes / lecture script |
| `reading.md` | Annotated reading list with public links |
| `assets/` | Images and diagrams (own or openly licensed; credit in `reading.md`) |

Target: 25–35 slides per lecture, ~60 min with Q&A.

## Site structure (GitHub Pages)

```
/                       landing page: course description, audience, how to use
/course/                syllabus (this plan, rendered)
/course/lecture-1/      slides (reveal.js) + notes + reading
...
/course/lecture-5/
/references/            annotated bibliography; links to reference material in the repo
/about/                 licensing, contributing, public-content policy
```

Tooling (proposed, to confirm): reveal.js with Markdown slide sources; GitHub Actions builds and deploys `main` to Pages. Decide between plain reveal.js + Markdown plugin and a Marp/Slidev-style tool at the start of implementation.

## Phased plan

| Phase | Output | Notes |
|-------|--------|-------|
| 0 | This plan approved | — |
| 1 | Site skeleton + Pages deploy + Lecture 1 slides | Proves the toolchain end to end |
| 2 | Lectures 2–3 | Core technical content |
| 3 | Lectures 4–5 | Data, compute, landscape |
| 4 | Speaker notes, reading lists, polish, licensing | Choose license (e.g. CC BY 4.0 for content) |

## Open questions

- License for content (CC BY 4.0 suggested) and code (MIT suggested).
- Language: English only, or English + Hebrew?
- Exact slide tooling (reveal.js + Markdown vs. Marp vs. Slidev).
- Should each lecture also ship a 1-page PDF summary?
