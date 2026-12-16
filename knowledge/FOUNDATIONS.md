# Foundations and cross-domain principles

## K1 — Working definition
Physical AI is the course umbrella for intelligence that perceives, reasons about or acts on the physical world and the development tools supporting it. Embodied AI closes the perception/action loop; robotics is one subset. This is a pedagogical convention, not a formal universal definition.

## K2 — Same, more, genuinely different
Digital and Physical AI share learning and inference foundations. Physical AI adds heterogeneous sensors, continuous outputs, data collection cost, power and time constraints. Distinctive challenge: actions change future inputs; physical errors can be irreversible; planning is time-bounded. Data can be collected physically or generated virtually.

## K3 — Two complementary maps
The original eight-layer stack is an architectural view: compute, development, sensing, perception, world modeling, intelligence, control, applications. The six-domain [ecosystem](ECOSYSTEM_MAP.md) expands it into professional fields, not a single stack.

## K4 — Development flywheel
Physical world A and virtual world B generate experience C. Training produces models/policies; engineering D integrates, qualifies and transfers them. Deployment/telemetry feeds evidence back. Infrastructure E supports every stage, and applications F define requirements and value. Training, simulation, deployment are logical compute roles. Simulator, digital twin, learned predictor and emulator are distinct.

## K5 — Core mathematics
Closed-loop state: s_(t+1)=f(s_t,a_t,w_t); observations o_t=h(s_t,v_t); policy a_t sampled from pi_theta(a|observation history, goal). Disturbance and observation noise matter. See B2 for rigid-body dynamics/numerical integration; B5 for learned predictors; C5 for imitation/RL objectives; D3 for independent-step reliability; E3 for weight-streaming bandwidth assumptions.

## K6 — Evidence maturity
Distinguish selected demo, benchmark, pilot and deployed product. Record who reported each result, scope, version, operating conditions and date. Do not infer general autonomy or safety from narrow success. LLM → VLM → VLA → predictive model → persistent agent is a teaching progression, not a required architecture or maturity ordering.

## K7 — Teaching cases
Grasping (force, slip), shoelaces (deformables), mandarin peeling (contact), thermostat (feedback, not necessarily AI), DeepRacer (virtual RL and transfer), factory twin (asset-linked modeling), drone (power), AV (fusion and safety), humanoid (multi-rate control). See lecture evidence for original examples, clips and figures.

Provenance: course-authored synthesis of existing lecture, speaker notes, Engineering Guide and expanded ecosystem discussion.
