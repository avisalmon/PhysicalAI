# Lecture 1 — prior knowledge evidence

[Immutable original HTML](https://github.com/avisalmon/PhysicalAI/blob/3e4b2762f6c611fdf60b89cd02b65c22a7a9eb7b/course/lecture-1-what-is-physical-ai/index.html). Text and speaker notes migrated for provenance; historical numbers, vendor claims and source references are not newly validated. Original chart geometry, images and code remain in the immutable snapshot. Use canonical chapters for conceptual knowledge, this ledger to trace prior claims.

## L1-01 — What is Physical AI ?

Physical AI · Lecture 1 of 5

What is Physical AI ?

From tokens to torque 

Avi Salmon · An open course · github.com/avisalmon/PhysicalAI 

Background: what a robot “sees”, a LiDAR point cloud (Ouster OS1-64). Daniel L. Lu, CC BY 4.0, via Wikimedia Commons.

What you will take home today 

What is genuinely different about Physical AI, and what is just “more”

Sensing is far more than vision 

Physical AI is not only robotics 

The technology stack , and where Intel sits in it

Welcome. This is the first of five ~1-hour sessions. Today is deliberately big-picture: no equations, no code. The goal is a shared vocabulary and a mental model (the stack) that every later lecture plugs into.
Four things I want you to remember, in this order: what is different (same-but-more vs. genuinely new); sensing beyond vision; not only robots; the stack and Intel's place in it.
Everything in this deck is built from public sources; links are at the bottom of slides and in the final reading list.

## L1-02 — For 70 years, AI lived in a box. Now it is coming out .

The one-line story

For 70 years, AI lived in a box. Now it is coming out .

Digital AI
Reads the internet. Writes text, code, images. Inputs and outputs are symbols on a screen . The world does not change when it is wrong.

→

Physical AI
Perceives, understands and acts in the physical world : robots, vehicles, machines, factories, farms, satellites. The world does change when it is wrong.

Same AI idea, two spaces. Digital AI is already excellent. Physical AI is in kindergarten. Physical AI = AI that reasons about and acts on atoms , not only bits . 

Framing follows the public taxonomy in course references : “Digital AI” vs. “Physical AI”, and NVIDIA’s use of the term ( nvidia.com glossary ).

Start with the contrast, and start by saying it is ONE field. Everything we learned in digital AI (train on data, build a model, run it) carries over. Digital AI reached a level where it is a genuinely good conversation partner; that journey took ~70 years and the last 10 were explosive. Physical AI is the same journey, in a bigger and harder space, and it is near the beginning: roughly where language models were around 2012-2017, before anyone imagined today's chat assistants.
Two warnings for the room: (1) when people say "Physical AI" each one means something different; (2) the common shortcut "a CPU with an NPU plus some sensors" is a part of a part. We'll draw the real picture on the next slide.
Key phrase to land: atoms vs. bits.
If someone asks "why 70 years?" or says "Physical AI is nothing new", press DOWN: the backup slide puts both timelines on one scale.

## L1-03 — Physical AI is not new . Its take-off is.

Backup · two timelines, one scale

Physical AI is not new . Its take-off is.

Same axis for both. Above: digital AI, from the first artificial neuron to the chat assistant. Below: physical AI, from the first factory robot to today's robot foundation models.

Digital AI

Physical AI

digital take-off · 14 yrs

physical take-off · 4 yrs →

1950
1970
1990
2010

2026 

1943 neuron as logic (McCulloch & Pitts) 

1950 Turing: “can machines think?” 

1956 Dartmouth: “AI” coined 

1958 Perceptron 

1986 backprop 

2012 AlexNet 

2017 Transformer 

2022 ChatGPT 

1961 Unimate, first factory robot 

1966 Shakey, first reasoning mobile robot 

1979 Stanford Cart crosses a room 

1997 Sojourner drives on Mars 

2005 DARPA Grand Challenge 

2016 robots learn to grasp (arm farm) 

2022 RT-1 

2023 RT-2, first VLA 

2024 π0 

Both fields are ~70 years old. Digital AI's explosive phase started in 2012 ; Physical AI's started around 2022 . Ten years behind on the same curve, and that is where the opportunity is.

Digital: McCulloch & Pitts 1943 · Turing 1950 · Dartmouth 1956 · Rosenblatt 1958 · Rumelhart, Hinton & Williams 1986 · AlexNet 2012 · Vaswani et al. 2017 · ChatGPT Nov 2022. Physical: Unimate at GM 1961 · SRI Shakey 1966 · Moravec's Stanford Cart 1979 · NASA Sojourner 1997 · DARPA Grand Challenge (Stanley) 2005 · Levine et al. arm farm 2016 · RT-1 2022 · RT-2 2023 · π0 2024. See History of AI , History of robots .

Backup only. Use it when someone says "Physical AI is nothing new" or challenges the "70 years" line. Both are right: robotics is as old as AI (Unimate 1961, Shakey 1966, only a few years after Dartmouth). The point of the slide is the two coloured bands. Digital AI's take-off, when data, compute and the right architecture lined up, started in 2012 and has had fourteen years. Physical AI's equivalent moment, large learned policies that transfer across tasks and robots, started around 2022 with RT-1 and the first VLA, and has had about four. Same curve, ten years behind. The "70 years" in the headline counts from Dartmouth 1956, the standard birth date of the field; count from 1943 and it is eighty, from backprop and it is forty. The number does not matter; the shape does.

## L1-04 — Four circles, one field AI ⊃ Physical AI ⊃ Embodied AI ⊃ Robotics (and more)

A working definition

Four circles, one field AI ⊃ Physical AI ⊃ Embodied AI ⊃ Robotics (and more) 

Artificial Intelligence · learn from data, build a model, act 

Physical AI · the data is the physical world 

Embodied AI · it also acts back on that world 

Robotics · arms, humanoids, drones 

Vehicles · lane-keeping, braking 

Buildings · HVAC, irrigation, grid 

…more · medical, wearables 

Digital AI (outside the cyan ring) Chatbots, code assistants, image generators, real-time voice chat . The world is not touched.

Physical AI, not embodied Odour / breath diagnostics from gas sensors, grid-load forecasting, satellite-imagery analysis, digital twins. Senses the world, no actuation .

Embodied, not a robot Underfloor-heating thermostat, irrigation valve, a car’s lane-keeping, a building’s HVAC. A body, a loop, no arms .

Robotics: one slice of embodied Arms, humanoids, vacuum robots, warehouse carts, drones. The most visible slice, not the whole : vehicles, buildings, medical devices sit beside it.

Convention for this course: we say Physical AI as the umbrella term, including embodied systems. The embodied, closed-loop case is where the course is heading, and where the field's hard problems are.

Definitions: course reference “Physical AI — Taxonomy, Technology Stack, and Ecosystem Mapping” and the “VLM/VLA/Physical AI Engineering Guide 2026” glossary (both in references/ ).

Walk the rings from the outside in, each with one example from the right-hand column. The outer ring is all of AI: the recipe is always learn from data, build a model, act on new data. Physical AI is the subset where the data comes from the physical world through sensors. Embodied AI is the subset that also acts back on the world, so its own action changes what it senses next. Robotics is one of the machines that implement that; important, but one slice. Point at the row inside the violet ring: vehicles, buildings and farms, medical devices and wearables are embodied AI too, and most of them are not robots.
Where does pharma / medical sensing go? A startup that reads gas sensors in a toilet and gives a diagnosis is Physical AI (physical data) but not embodied (no actuation), so cyan ring, not violet.
Where does a car go? Mobileye-style driver assistance is embodied: rich sensing, and actuation that is simple (steer, brake, accelerate). That simplicity is one reason cars matured before dexterous robots.
Terminology caveat: in the literature "embodied AI" usually means an agent with a body that learns through interaction (Brooks, Pfeifer), and some sources use embodied AI and Physical AI interchangeably. Our nesting is a course convention. To avoid the argument, we use Physical AI as the umbrella word throughout, and we aim at the embodied loop.

## L1-05 — Quick calls: is it Physical AI? · ask the room

Quick calls: is it Physical AI? · ask the room 

Case | Call | Why | 

Real-time voice assistant that you can interrupt mid-sentence | Digital | Audio in, audio out, nothing in the world changes. Interrupting it changes the input, not the world. | 

Toilet-mounted gas sensors that flag a health condition | Physical AI | Learns from physical-world data. No actuation, so not embodied and not robotics. | 

Lane-keeping and emergency braking in a car | Embodied | Senses the road, acts on it, and its action changes the next frame. Simple action space: steer, brake, accelerate. | 

Vacuum robot | Robotics | All four rings. Narrow task, mature because the task is narrow. | 

An LLM that answers questions from a physics textbook | Digital | Text about the physical world is still text. | 

A laptop CPU with an NPU running a vision model on a webcam | A component | Useful hardware for the Sense and Model boxes; by itself it is a part of a part, not the field. | 

The test, as a flowchart

Does the model learn from the physical world ?

yes 

Does its output change that world?

yes 

Embodied AI

no 

no 

Digital AI

Physical AI

From here on, “Physical AI” covers both right-hand branches; the embodied loop is the target.

Run this as a 2-minute quiz; each click reveals the next case, the click after it reveals the call and the reason. The voice-assistant case is the one people argue about: the answer is that interrupting it changes what you say, not the world it learned from.

## L1-06 — One neural network, one humanoid, hours of housework

See it before we define it

One neural network, one humanoid, hours of housework

Video: Figure AI, “Introducing Helix 02” (official YouTube channel). A vision-language-action model controlling the whole body. Requires internet. ↓ for what is inside. 

Play ~60-90 seconds. Ask the room: what has to be true for this to work? Perception of cluttered scenes, language understanding, whole-body balance, force control, recovery when a grasp slips. Everything we discuss today is hiding inside this clip.
If no internet: skip, describe it, and move on. Press DOWN for the backup slide with the architecture, if the room asks how it works.

## L1-07 — Pixels to torque, on three clocks

Backup · what is inside Helix 02

Pixels to torque, on three clocks

S2 System 2 · reasons slowly (a few Hz) Vision-language model: reads the scene, understands “carry the bowls to the counter”, emits latent goals. Does not plan footsteps. 

S1 System 1 · acts fast (200 Hz) Transformer policy. All sensors in: head cameras, palm cameras, fingertip touch, joint state. All joints out: legs, torso, arms, fingers. 

S0 System 0 · reflexes (1 kHz) 10M-parameter whole-body controller: balance, contact, coordination. Trained on 1,000+ h of human motion, then sim-to-real RL in 200k parallel sims. 

S0 replaced 109,504 lines of hand-written C++ control code with one learned prior.

Lineage Helix (Feb 2025): one network, upper body only, from pixels. Figure 03 (late 2025): palm cameras, fingertips that feel ~3 g. Helix 02 (Jan 2026): the same idea for the whole body.

The hard problem it attacks Loco-manipulation. Lift something and your balance changes; step and your reach changes. Classical stacks stitch walk / stop / stabilise / reach / grasp with state machines. Here one system reasons over the whole body.

The demo A 4-minute dishwasher cycle across a full kitchen: walk, unload, carry, stack, reload, start. Fully autonomous, no teleoperation, no resets. Also: single pills, syringe volumes, small objects from clutter.

Source: Figure AI, “Introducing Helix 02: Full-Body Autonomy”, 27 Jan 2026 ( figure.ai/news/helix-02 ). Figures are the company’s own claims.

Only if asked. The three clocks are the point: slow semantic reasoning, a fast visuomotor policy, and a kHz reflex layer. We will meet exactly this structure again in "Three clocks, one body" and in the capability ladder (VLM describes, VLA acts). Everything here is vendor-reported; no independent benchmark yet.

## L1-08 — What is actually different ?

Take-home #1

What is actually different ?

Same AI recipe: learn from data, build a model, act on new data. Part of Physical AI is the same, only more . Part of it is genuinely new .

Section divider. Spend ~12 minutes on this section; it is the intellectual core. Avoid the phrase "new problem space": it sounds philosophical and loses people. Say instead: what is the same, what is bigger, what is new.

## L1-09 — Same, only more · vs. · genuinely new

Same, only more · vs. · genuinely new

Same recipe, bigger numbers

More inputs Not one text stream: hundreds of sensor channels, continuous and noisy, plus the body’s own state.

More outputs Not one token per step: dozens of joint / motor commands per step, at 50–1000 Hz.

Data is not free Digital data was harvested from the internet. Physical data must be collected with instrumented hardware, in real time. No “all of the internet” for peeling an orange.

Time runs at world speed You can read a transcript in a second. A live sensor stream arrives as fast as the world does, no faster.

New: the loop closes through the world

1 · Your action changes your input Summarising an article does not change the article. Unloading a dishwasher changes the dishwasher after every move. The “dataset” rewrites itself as you act.

2 · Mistakes are physical A wrong answer about Paris is a shrug. A wrong grip breaks the glass; a wrong brake hurts someone. Irreversible, so safety is part of the design, not a filter at the end.

3 · Planning is time-bounded How far ahead can you plan before the world has moved on? Too short: clumsy. Too long: planning on stale state. Short and long loops have to coexist.

Left column: expensive but familiar. Right column: new . The rest of this lecture is mostly about the right column.

Engineering Guide 2026 (“The robot-data bottleneck”, “Closed-loop control is non-negotiable”, “Failure modes”); Taxonomy reference (Sense–Model–Decide–Act).

This slide replaces the dense table as the main message; the table is now backup detail.
Left: think about how an LLM was trained: take every sentence on the internet, hide the next word, let the model guess, correct it, repeat for months on thousands of GPUs. Now replace "sentence" with "sequence of motor states" and "next word" with "next action". Same recipe, at least the same scale, except nobody has the dataset, and the input and output are hundreds of channels instead of one.
Right: three things that have no equivalent in digital AI. (1) Acting changes the world you are sensing. (2) The cost of a mistake is in atoms. (3) Because of (1), how far ahead you plan is bounded by how fast the world changes under you.
Reinforcement learning note if asked: RL in the digital world (chess, Go) also closes a loop, but the board is discrete, fully observed and waits for you. Riding a bicycle is continuous, partly observed, and does not pause while you think. That is the difference between a loop in a box and a loop through the world.

## L1-10 — Digital AI space vs. Physical AI space (the detail behind the previous slide)

Digital AI space vs. Physical AI space (the detail behind the previous slide) 

| Digital AI space (LLMs, diffusion) | Physical AI space | | 

Where the data comes from | Harvested : the internet, already digitized, free to copy | Must be collected by instrumented hardware moving through the world, or by simulation | more | 

Data scale | Trillions of tokens | Largest open robot dataset: ~1M trajectories (Open X-Embodiment, 22 robot types) | more | 

Inputs | One or two modalities, discrete | Dozens of continuous, noisy, asynchronous sensor streams + the body’s own state | more | 

Outputs | Symbols, one token at a time | Forces and motions , many channels per step, at 50–1000 Hz, under physics | more | 

Power budget | Plugged into the wall: a server rack draws kilowatts , and the model never has to care | Runs on a battery: the whole robot or drone, motors included, gets tens of watts , so the AI must fit in a few of them | more | 

How you test it | Run a benchmark of a million questions tonight, same answers tomorrow, anyone can repeat it | Put a real robot in a real room and try the task again and again: slow, costly, hard to repeat , and most results stay inside the company | more | 

Does acting change the input? | No. The article you summarise stays the same | Yes. Every action rewrites the scene you sense next | new | 

Cost of a mistake | Delete the token, regenerate | Broken glass, a damaged part, an injured person. Irreversible | new | 

Time | Batch; latency is a UX issue | Hard real-time : a 300 ms-old scene may already be wrong; planning horizon is bounded by how fast the world moves | new | 

Sources: Engineering Guide 2026 (“The robot-data bottleneck”, “Failure modes”, “Evaluation”); Open X-Embodiment ; Taxonomy reference (edge latency, power).

Backup detail; do not read every row. Point at the right-hand tag: six rows are "more", three rows are "new". The two rows to emphasise if you stop here: data (collected, not harvested) and "acting changes the input".
Mention that LLMs got a free lunch: humanity spent 30 years digitising text. Nobody digitised "how to tie a shoelace" as motor commands.

## L1-11 — Three acronyms, one letter apart · vocabulary for the hour

Three acronyms, one letter apart · vocabulary for the hour 

Same recipe each time: a big transformer trained on data. What changes is what goes in and what comes out.

LLM 
Large Language Model 
words → words 
Reads and writes text. ChatGPT, Claude, Gemini in a chat window. 
Knows a lot. Cannot see the room. 

VLM 
Vision-Language Model 
pixels + words → words 
Looks at an image or video and answers in text: “the mug is left of the laptop”, boxes, points. 
Describes. Still no hands. 

VLA 
Vision-Language-Action model 
pixels + words + body state → actions 
Same kind of network, but the output is motor commands: joint targets, gripper, wheel speeds. Helix, π0, RT-2, GR00T. 
Acts. The model is now inside the physical loop. 

One letter, M → A, moves the model from talking about the world to changing it. Everything hard in this course lives in that letter. One more term you will hear: a world model predicts what happens next if you act. Describe, predict, act. 

Define before use: VLM and VLA appear on the next slides and are only fully placed on the capability ladder later. Build one card per click. The Helix video from the opening is a VLA (its S2 is a VLM, its S1 is the action model). Two more words will come up: "policy" means any function from observation to action, learned or not; "world model" means a model that predicts what happens next, covered in Lecture 2.

## L1-12 — The loop that defines the field

The loop that defines the field

Sense → Model → Decide → Act ↺ the world changed because of you ↺ a million loops later, Learn : the model changed too 

Sense The real world, in real time : cameras, LiDAR, radar, touch, IMU, microphones, gas sensors… raw, noisy, asynchronous.

Model Where am I, what is around me, what will happen next (state estimation, maps). A learned predictor of “what happens next” is called a world model .

Decide Task planning and policy: from “pick the red screwdriver” to a trajectory, for a horizon the world allows.

Act Motors, grippers, wheels, valves, heaters, at hundreds to thousands of Hz, with safety limits.

Option A, modular: a VLM sees and describes the scene

…and hands over to classical planning and motor control

Option B, end to end: a VLA (a VLM with an action head): camera + instruction + joint state in, actions out

Motor servo loops stay classical

Closed loop is non-negotiable: observe → act → observe again . Your action changes your next observation.

Taxonomy reference (Sense–Model–Decide–Act); Engineering Guide 2026 (“Closed-loop control is non-negotiable”).

This loop is the organising principle. Simplest instance: underfloor heating. Sense the room is cold, model how fast it warms, decide to heat, act, and the room you sense next is a different room. Same four boxes in a humanoid, with many more channels.
Every later lecture is one or two boxes in it: Lecture 2 = Sense + Model, Lecture 3 = Decide + Act, Lecture 4 = the data that trains the boxes, Lecture 5 = the compute that runs them.
Two feedback arrows, two speeds. The fast one: your action changes the next observation, within milliseconds. The slow one: run the loop enough times with a reward or a teacher and the Model and Decide boxes themselves change. That slow arrow is learning, and it is the top rung of the capability ladder later on.
One click adds the bars: a VLM covers the first two boxes (it perceives and describes); a VLA takes the same pixels plus instruction and joint state and emits action targets, so it absorbs Model and Decide and the top of Act. The kHz servo loop under Act stays classical (Helix: S1 is the VLA, S0 is the controller). The two rows are two architectures, not two things running at once; a VLA is built by taking a pretrained VLM and adding an action head (RT-2, OpenVLA, pi0 all start that way). Hierarchical systems such as Helix do run a slow VLM and a fast action model concurrently, which is the "Three clocks, one body" slide. If asked why not "World Language Model": the V is literal, the model's only window on the world is pixels; "world model" is a different, established term for a model that predicts what happens next.

## L1-13 — Try it at home · everyday tasks that are still research problems

Try it at home · everyday tasks that are still research problems 

🍾 Lift a bottle You guess its weight, grip, and correct within milliseconds when it is lighter than expected. Estimate → act → feel → re-estimate, at reflex speed. Robots today: fingertips that feel ~3 g (Figure 03) or 1 mN (Meta Digit 360). Sensors are near human; the millisecond grip correction on unknown objects is not. 

🍊 Peel a mandarin Pressure, texture, temperature at the fingertips; the fruit changes shape after every move. There is no internet of “how it feels”. Robots today: a dual-arm robot peeled a banana end to end (Univ. of Tokyo, T-RO 2024), after many human demos, slowly. Nobody peels a mandarin yet. 

👟 Tie a shoelace Deformable object, two hands, occluded by your own fingers, dozens of micro-corrections. A VLM can describe it; acting on it is another discipline. Robots today: ALOHA Unleashed (DeepMind 2024) ties a bow on a shoe, two arms, from large-scale demos. One shoe, one lace type, one skill. 

🗑️ Close a trash bag Gather a thin, slippery rim with two hands, twist, tie a knot that holds: deformable, occluded, and every grab reshapes the bag. Robots today: π0.5 (2025) cleans kitchens and bedrooms in homes it never saw; knotting a bag closed is still slow and unreliable, no published score. 

🌡️ Underfloor heating Sense cold → model the room → decide → heat → the room is now different. The whole loop, with one sensor and one actuator. Robots today: the mature one. RL cooling control saved 9–13% energy in two live Google/Trane facilities (2022). Deployed, narrow, and cooling rather than heating. 

🚗 Drive a car Rich sensing, but actuation is only steer, brake, accelerate . One reason driver assistance matured years before dexterous hands. Robots today: Waymo, 271M rider-only miles by mid-2026, fewer injury crashes per mile than human benchmarks. Geofenced to mapped cities. 

Ask of each: where would the training data come from, and what happens when the first attempt is slightly wrong?

Best-in-class: Figure 03 , Digit 360 ; Kim et al., banana peeling ; ALOHA Unleashed ; π0.5 ; DeepMind/Trane cooling RL ; Waymo safety hub . Company figures are self-reported.

Use two or three of these live, not all six. The bottle is the best one: everybody has lifted a bottle they thought was full. Your brain mis-estimated, your hand jerked, and a correction happened faster than conscious thought. That correction is a fast loop running under a slow plan.
The car is the counter-example that explains the industry: sensing is as rich as any robot, but the action space is tiny, so the problem got tractable earlier.
The thermostat shows that the loop itself is simple; what makes a humanoid hard is hundreds of channels, deformable objects, and the cost of being wrong.
One click reveals "Robots today" on all six: the honest state of the art. Pattern to point out: sensors are close to human (3 g fingertips), single skills exist after heavy per-task training (banana, shoelace), the two mature ones are the ones with a tiny action space (heating, driving). The bag has no published result at all.

## L1-14 — A loop in a box vs. a loop through the world

A loop in a box vs. a loop through the world

♟ Chess
Discrete, fully observed, and the board waits while you think. Reinforcement learning solved it in the digital space, with millions of self-played games.

vs

🚲 Bicycle
Continuous, partly observed, and it does not pause . Think too long and you are on the ground. Every trial costs time, and sometimes skin.

Both close a loop. Only one closes it through physics, in real time.

A chess engine can take 30 s per move. A braking decision cannot. So a body cannot run on one clock. Next slide: how many clocks, and where they live.

Engineering Guide 2026 (“Does VLA replace the classical robotics stack?”); classical hierarchical control (servo loop / supervisor / planner).

Answers the usual question "but reinforcement learning already closes a loop". Yes, in a box. Chess waits for you; the bicycle does not.
Four clicks: chess, bicycle, the one-liner, the takeaway. Do not explain the loops here; the next slide draws them on a body.

## L1-15 — Three clocks, one body · the nervous system already solved the layout

Three clocks, one body · the nervous system already solved the layout 

1 

2 

3 

human 

1 · Reflex 
Spinal cord. Hand off the flame in ~30 ms , before the brain is told. Tiny circuit, right next to the muscle. 
Joint servo, 1 kHz , plus torque limits and the e-stop. Classical code on a microcontroller at the motor. Simple on purpose, and allowed to override everything above it. 

2 · Skill 
Brainstem and cerebellum. Balance, grip force, the shape of a reach, ~100 ms . Learned, mostly unconscious. 
Action model (VLA), 10–200 Hz . Small network on the robot’s computer. Pixels and joint state in, motion targets out. 

3 · Think 
Cortex. “Is the stove on? Grab a towel first.” Seconds . Slow, flexible, uses language. 
Planner (VLM / LLM), ~1 Hz or slower. Big model, may run in the datacenter. Writes the next instruction for tier 2. The “agentic AI” layer: it decides what should happen; the tiers below make it happen. 

Lower tier, faster and dumber, closer to the sensors. Each tier only sets goals for the one below it; it never waits for the one above.

1 

2 

3 

robot 

Latencies are order-of-magnitude: withdrawal reflex via spinal cord tens of ms; cerebellar / brainstem corrections ~100 ms; deliberate choice ≥ 1 s. Robot rates as in Helix (S1 200 Hz, S0 7–9 Hz) and typical 1 kHz joint servos. Analogy, not neuroanatomy.

Build in three clicks, one tier at a time, both figures together. Tier 1: your hand is off the flame before your cortex hears about it; the robot's joint controller does the same at 1 kHz with no neural network at all. Tier 2: the cerebellum shapes the movement, balance, grip; on the robot that is the small action model, the VLA, at tens to hundreds of Hz. Tier 3: the cortex thinks in words and seconds; that is the big VLM / LLM planner, which may not even be in the body.
Fourth click, the rule: lower is faster and simpler and sits closer to sensors and motors; higher is slower and smarter. Each tier hands goals downward and never blocks on the tier above. That is why the datacenter model can be slow and the robot still does not fall over.
If asked whether the brain really works like this: it is an analogy for the engineering layout, latencies are order-of-magnitude, do not teach it as neuroscience.

## L1-16 — Learn in a simulator, race on the floor · AWS DeepRacer

Chess-style learning, bicycle-style test

Learn in a simulator, race on the floor · AWS DeepRacer 

1 Write a reward. A few lines: stay near the centre line, keep speed, do not leave the track. No driving data at all. 

2 Learn in the box. PPO in a Gazebo simulator; the virtual car crashes thousands of times, free of charge, and converges in minutes to an hour. 

3 Copy the model to a 1/18-scale car. One camera, 160 × 120 grey pixels at 15 fps , inference on board (Intel Atom, OpenVINO). Same input the simulator produced. 

4 Race through the world. Lighting, carpet texture, battery level, tyre grip: none of it was in the box. AWS calls the mismatch the sim2real performance gap . 

560,000+ participants 150+ countries finals live at re:Invent one model, 18–22 s real lap vs ~35 s in sim 

Video: AWS, “DeepRacer League Championship Cup Final 2019”, official channel. Requires internet.

The simulator gives you a million free mistakes. The floor gives you the truth. The working rule across the industry: simulation builds the baseline, data from the real floor finishes the job. 

Balaji et al., arXiv:1911.01562 (lap times, domain randomisation); AWS DeepRacer FAQ and developer guide (hardware, 160×120 @ 15 fps, “sim2real performance gap”); AWS ML blog, Aug 2024 (560,000 participants, 150+ countries). League ended 2024, console closed Dec 2025, stack now open source: github.com/aws-solutions/deepracer-on-aws.

Concrete, cheap, and many people in the room may have raced one. Four clicks for the pipeline, then the pills, then the takeaway.
The point to land: steps 1–2 are the chess slide, a loop in a box, where reinforcement learning is comfortable. Steps 3–4 are the bicycle. The network was never shown a real photo, yet it drives, because the simulator reproduced the exact sensor (same resolution, same frame rate) and because training randomised what it could not reproduce exactly. The paper reports real laps of 18–22 s against about 35 s in simulation, so the gap works in both directions; the real car is not simply worse, it is different.
Why it matters for the rest of the course: every serious Physical AI effort today has a simulator in the loop (Isaac, MuJoCo, Genesis) for exactly this reason, and the sim2real gap is the recurring villain. Mention Intel: the car's inference ran on an Atom with OpenVINO; the same toolkit shows up later in the Intel section.
Play 30–60 s of the final if time allows; the crowd reaction is the pedagogical content.

## L1-17 — The capability ladder · where the field stands in 2026

The capability ladder · where the field stands in 2026 

Each rung adds one thing the model is now responsible for, and one new way to fail.

LLM words → words Fails by: making things up. 

VLM + pixels Fails by: mis-seeing the room. 

VLA + a body: body state in, actions out Fails by: wrong force, wrong moment. Ships in 2026. π0, Helix, GR00T, Gemini Robotics. 

World model + prediction: imagines the outcome before acting Fails by: confident wrong prediction. Research, 2026. Genie, Cosmos, Dreamer. 

Embodied agent + memory and learning on the job: comes back tomorrow better Fails by: drifting, forgetting. Nobody has it. The goal of the field. 

▲ you are here

Every rung keeps the ones below. Products ship at rung 3 . Papers live at rung 4 . Rung 5 is what “Physical AI” is actually promising.

Engineering Guide 2026, “What changes at each level”. Papers: RT-2 , OpenVLA , π0 , Genie . “Ships” means paid pilots or products with the model in the loop, not benchmarks.

One click: the two rungs the room already knows, greyed. Second click: VLA, with the "you are here" marker; this is what ships in 2026 and what Lecture 3 is about. Third: world model, the model imagines the consequence before it moves; research today, Lecture 2. Fourth: embodied agent, the thing that remembers yesterday and is better tomorrow; nobody has it, and it is the promise behind the phrase Physical AI. Fifth: the takeaway.
The failure column is the point: each rung inherits all the failure modes below it and adds one. A VLA can still hallucinate.

## L1-18 — Where does a VLA’s training data come from?

Where does a VLA’s training data come from?

episode_id: kitchen_004918
instruction: "open the upper drawer and put the spoon inside"
t = 12.400 s
external_rgb: H x W x 3
wrist_rgb: H x W x 3
joint_pos: [q1 ... q7]
joint_vel: [dq1 ... dq7]
ee_pose: [x y z qx qy qz qw]
gripper: 0.034 m
action: [dx dy dz dRx dRy dRz gripper_cmd]
calibration: camera intrinsics/extrinsics 
One frame of one episode. Someone teleoperated a robot to produce it.

Open X-Embodiment · >1M trajectories, 22 embodiments, 60 datasets, 34 labs

DROID · 76k trajectories, 350 hours, 564 scenes, 50 operators, 13 institutions

GR00T 1.7 (NVIDIA, 2026) · ~32k h real + ~8k h simulated

Compare: an LLM’s training set is measured in trillions of tokens that already existed.

Data, not architecture, is the bottleneck. (Lecture 4) 

Open X-Embodiment · DROID · NVIDIA GR00T · schema per Engineering Guide 2026.

Show what one training example physically is. The point is not the fields; it's that every one of these rows cost real robot time. That is why companies talk about fleet size and data in the same breath, and why simulation and human video matter.

## L1-19 — π0: one generalist policy, folding laundry end to end

What that data buys you

π0: one generalist policy, folding laundry end to end

Video: Physical Intelligence, “Autonomous laundry folding” (official channel), demonstrating the π0 vision-language-action model. Requires internet. Optional if short on time.

Optional, ~45 seconds. Laundry is a classic "impossible" robotics benchmark: deformable objects, no two states alike, long horizon. Point out the recovery moments, that is the long-horizon problem from the chart in action.

## L1-20 — Sensing is not only vision

Take-home #2

Sensing is not only vision 

The physical world arrives through every channel physics offers, including smell.

Section divider. ~8 minutes.

## L1-21 — The sensor zoo

The sensor zoo

👁 Light RGB cameras · stereo & depth / ToF · event cameras (µs latency) · thermal / IR · hyperspectral · structured light

📡 Range & radio LiDAR (millions of points/s) · radar (sees through fog, dust, rain) · ultrasonic · UWB · GNSS / GPS

✋ Touch Tactile skins · fingertip sensors (GelSight-style) · force / torque at wrist & joints · slip detection · pressure mats

🦴 Body (proprioception) IMU (accel + gyro) · joint encoders · motor current = torque · temperature of motors · battery state

👂 Sound & vibration Microphone arrays (where is the voice, the breaking glass?) · ultrasound · accelerometers on machines (bearing wear)

👃 Smell & chemistry Electronic noses (gas sensor arrays, MOX / spectrometry) · gas leak & smoke · VOCs in agriculture & food · “e-tongue” for liquids

🌡 Environment Temperature · humidity · barometric pressure · air quality · soil moisture · radiation · magnetometer

🔗 Fusion None of these is enough alone. Calibrate, time-align and fuse into one state estimate.

Humans have ~5 senses. A robot can have 50. The hard part is turning them into one coherent picture of the world, fast.

Taxonomy reference (Sensing layer: cameras, LiDAR, radar, depth/ToF, IMU, tactile, force/torque, audio, fusion) extended with chemical, thermal and environmental sensing used in agriculture, industrial safety and inspection.

Go around the zoo quickly, then dwell on the two that surprise people: smell (gas leaks, food ripeness, industrial safety, search-and-rescue) and proprioception (the robot's own body is a sensor; motor current tells you torque; this is the "state" input in every VLA).
Event cameras: pixels that fire on change, microsecond latency, no motion blur. Radar: the reason AVs still drive in fog.

## L1-22 — Why one sense is never enough

Why one sense is never enough

🌫️ Cameras fail predictably Fog, glare, darkness, reflections, transparent objects, occlusion. Radar and LiDAR fill the gaps; thermal sees people at night.

🤏 You cannot see a slip Grasp stability lives in contact forces and tactile signals, not pixels. Dexterous manipulation is a touch problem as much as a vision problem.

🧪 Some things have no image A methane leak, a ripe fruit, overheating bearings, a change in air pressure. Chemistry, vibration and thermal sensing detect what no camera can.

Perception ≠ sensing Sensing gives signals; perception gives meaning : objects, geometry, pose (where things are, including yourself), maps built on the move ( SLAM : Simultaneous Localization And Mapping, map the room while working out where you are in it, as a robot vacuum does on its first run), and ultimately a world model that predicts what happens next. (Lecture 2) 

Frontier: learned multi-sensor fusion Modern VLMs are camera-centric. Bringing touch, force, audio and proprioception into foundation models is an open and very active area.

Taxonomy reference (“Sensor limitations”, “Perception & Spatial Understanding”); Engineering Guide 2026 (“Robot state matters as much as camera input”).

Message: the field is currently vision-heavy because the internet gave us images for free. The physical world is not. Expect the next wave of progress to come from non-visual modalities and from fusion.

## L1-23 — It is not only “robotics”

Take-home #3

It is not only “robotics” 

Humanoids get the headlines. The market is everywhere atoms move.

Section divider. ~6 minutes.

## L1-24 — Where Physical AI shows up

Where Physical AI shows up

🚗 Autonomous vehicles Cars, trucks, shuttles (Mobileye, Waymo). The most deployed Physical AI today.

🚁 Drones & UAVs Inspection, delivery, mapping, defense. Tens-of-watts compute budgets.

🏭 Smart factories Industrial arms, AMRs, quality inspection, digital twins of whole plants.

📦 Logistics Warehouse picking, palletizing, sorting: the first commercial home of learned manipulation.

🌾 Agriculture Weeding, harvesting, soil and crop sensing, livestock monitoring.

🛰️ Earth observation & space Satellite imagery AI, planetary rovers, on-orbit servicing: Physical AI with no arms on the ground.

🏥 Healthcare Surgical robotics, rehabilitation, exoskeletons, hospital logistics.

🏙️ Infrastructure & buildings Façade cleaning, pipe and bridge inspection, smart-building control, energy systems.

🧍 Humanoids & service robots Figure, Agility, Apptronik, Unitree, Mentee… the general-purpose bet.

🧪 Self-driving labs Automated chemistry and biology: AI plans the experiment, robots run it.

🎮 Simulators & world models Isaac Sim, MuJoCo, CARLA, Cosmos, Genie: physical AI that lives in software and generates the data.

🛡️ Defense & public safety Autonomous ground / air / sea systems, search and rescue.

Taxonomy reference (“Systems & Applications”); Engineering Guide 2026 (company examples). Company names are illustrative, from public sources.

Make the point visually: 12 cells, one of them is humanoids. The AV industry has been doing Physical AI at scale for a decade and the vocabulary (perception, planning, control, sensor fusion, safety cases) came from there.
Also note the "no body" cells: earth observation and simulators. Physical AI includes reasoning about the physical world without touching it.

## L1-25 — Everywhere atoms move · one humanoid in ten pictures

Everywhere atoms move · one humanoid in ten pictures 

Robotaxi Waymo, San Francisco 
Consumer AV Zeekr 001, Mobileye SuperVision 
Delivery drone Zipline, medical logistics 
Off-world Ingenuity on Mars, NASA 
Agriculture XAG field robot 
Factory Robotic welding line 
Surgery da Vinci system 
Inspection Boston Dynamics Spot 
No body at all LiDAR point cloud, perception 
Humanoid Unitree G1 

Photos via Wikimedia Commons, CC BY / CC BY-SA / CC0 / public domain. Authors: Dllu, Matti Blume, Roksenhorn, NASA/JPL-Caltech, MB-one, Phasmatisnox, Alvarogarciamd, Jonte, Daniel L. Lu, Sayanesy. Full credits and licences: img/CREDITS.md .

Let the pictures do the talking for 20 seconds. Then: count the humanoids. One. Everything else is already deployed, making money or saving lives, and uses the same sense-model-decide-act loop.

## L1-26 — Same loop, different bodies

Same loop, different bodies

| Sense | Model | Decide | Act | Hard constraint | 

Self-driving car | Cameras, radar, LiDAR, GNSS, IMU | HD map + dynamic scene | Trajectory planning | Steering, throttle, brake | Safety case, <50 ms | 

Harvesting robot | RGB + hyperspectral, touch, soil & VOC sensors | Plant & fruit state | Ripe? reachable? grasp how? | Soft gripper, vehicle | Outdoor variability | 

Factory digital twin | Thousands of PLC & vibration sensors | Simulated plant | Schedule, maintenance | Line speed, robot programs | Fidelity to reality | 

Humanoid | Cameras, IMU, joint encoders, tactile hands | Whole-body + scene | VLA policy | 30–50 actuators, 50–1000 Hz | Balance + contact | 

Inspection drone | Camera, thermal, LiDAR, gas sensor | 3D map + anomaly model | Coverage path | Rotors | Watts, wind, GNSS loss | 

Learn the loop once; apply it to any embodiment. Corollary: pick the job first, then the body. Most paid deployments today are arms, carts and cars, not humanoids.

Reinforce the universality of the loop. Ask the audience to pick their own domain and fill the row mentally.
"Utility before embodiment": the humanoid gets the headlines, but the question that decides a project is which loop must close, at what speed, with what sensors. The body follows from the answer. That is also why this course covers cars, farms and factories, not only humanoids.

## L1-27 — Physical AI on a farm: lasers instead of weed-killer spray

No humanoid in sight

Physical AI on a farm: lasers instead of weed-killer spray

Video: Carbon Robotics, “High Density LaserWeeding” (official channel). Cameras + per-plant classification + millimetre targeting at tractor speed. Requires internet. Optional.

Optional, ~30 seconds. A tractor-pulled implement that classifies every plant and zaps weeds with lasers. Nothing humanoid, and still: perception, real-time decision, precise actuation under motion. Great example of "not only robotics" and of sensing driving the product.

## L1-28 — Physical AI: the complete ecosystem

The spine of this course · ecosystem map v0.1

Physical AI: the complete ecosystem

F. Applications & Markets Robotics · mobility · industry · agriculture · healthcare · science · infrastructure

A. Physical Systems & Runtime Embodiment & actuation · Sensing · Perception · Runtime world models · Decision · Control

B. Virtual Worlds & Simulation World construction · Computational physics · Graphics & sensor simulation · Digital twins · Learned world models · Parallel simulation

C. Data & Intelligence Development Physical data · Synthetic experience · Data engineering · Foundation models · Robot learning · Optimization

D. Systems Engineering & Lifecycle Architecture & integration · Emulation / co-simulation · Verification · Sim-to-real · Safety & security · Fleet operations

E. Enabling Infrastructure Training compute · simulation compute · edge compute · connectivity & storage · software foundations & interoperability

Build a virtual world → generate experience → train → validate → deploy → collect real data → improve.

Course-authored proposed taxonomy: full taxonomy and market research framework . Not a formal standard or a market-share ranking.

The earlier eight-layer stack is a useful system view, but it compresses an entire virtual-development ecosystem into layers 2 and 5. Use this map first. A is what runs in the world; B is how we represent and simulate it; C is how we create data and learn; D connects design, verification and deployment; E supplies all four domains; F is where they create value. Distinguish a numerical physics engine from a learned world model and from a digital twin of a specific asset. The same product can span domains, and simulation is not the same as processor or controller emulation. No ranking of companies yet. The next slide preserves the original stack as a complementary system view.

## L1-29 — The original system stack, bottom to top

The original system stack, bottom to top

8 Systems & applications AVs, humanoids, drones, farms, factories, satellites, labs 

7 Action & control Motion planning, whole-body control, servo loops, safety envelopes, actuators 

6 Intelligence & decision-making VLAs, foundation policies, task planners, RL, LLM “brains” 

5 World modeling World models, digital twins, predictive simulation (Cosmos, Genie, Dreamer) 

4 Perception & spatial understanding Detection, segmentation, depth, SLAM, VLMs, sensor fusion 

3 Sensing Cameras, LiDAR, radar, tactile, IMU, audio, chemical, environmental 

2 Development & learning infrastructure Simulators, datasets, teleoperation, training frameworks (Isaac, MuJoCo, LeRobot, OXE) 

1 Computing infrastructure Edge SoCs (CPU+GPU+NPU), real-time MCUs/FPGAs, datacenter accelerators, networking 

Terms: AV autonomous vehicle · RL reinforcement learning, learn by trial, error and reward · SLAM Simultaneous Localization And Mapping, build the map while working out where you are in it · IMU inertial measurement unit, the accelerometer + gyroscope that senses motion and tilt · OXE Open X-Embodiment, a shared dataset of robot demonstrations · SoC system on chip · NPU neural processing unit · MCU microcontroller · FPGA field-programmable gate array, reconfigurable hardware for hard real-time loops

Layering follows the course taxonomy reference (“Physical AI — Taxonomy, Technology Stack, and Ecosystem Mapping”).

Read the original system stack bottom-up: silicon, tools to build and train, sense-model-decide-act, applications. The ecosystem map on the preceding slide expands the development layers into dedicated professional domains. Lectures 2 through 5 each take a slice.
Foreshadow: on the Intel slide we will light up specific layers.

## L1-30 — Inside one robot: a hierarchy, not a chip

Inside one robot: a hierarchy, not a chip

Datacenter / fleet cloud · training, replay, world-model generation, fleet analytics

↓ models, logs ↑

Central robot SoC · VLM / VLA, planning, perception (CPU + GPU + NPU)

↓

Real-time safety computer · state estimation, limits, supervision, e-stop

↓

Distributed motor controllers · current / torque / position loops, kHz

↓ ↑

Sensors & actuators

The best chip to train a VLA is not the best chip to put inside a robot. 

Training wants aggregate FLOPS, HBM, scale-out networking.

A robot wants performance per watt , predictable latency, sensor I/O, thermal headroom, functional safety, and the ability to keep working when the network drops.

Consensus 2026 architecture: a foundation model wrapped around a hard real-time robotic kernel .

Engineering Guide 2026, “The semiconductor view” and “Does VLA replace the classical robotics stack?”.

This is the slide that connects AI to semiconductors. It is the hardware version of "Three clocks, one body": reflex = motor controllers and the safety computer, plan = the central SoC and the cloud. Two different markets: training (datacenter) and inference-in-a-body (edge). Classical robotics is not going away: safety, servo loops and geometry stay deterministic; the learned model sits above them.

## L1-31 — Classical motor control + whole-body reinforcement learning

Hybrid stack, in motion

Classical motor control + whole-body reinforcement learning

Video: Boston Dynamics, “Atlas on a Roll | Classical Motor Controls and Whole-Body RL” (official channel). Requires internet.

~60 seconds. Boston Dynamics explains their own split: deterministic motor control at the bottom, learned whole-body policies above. This is the "foundation model wrapped around a real-time kernel" picture, told by the people who build it.

## L1-32 — Where is Intel in the stack?

Take-home #4

Where is Intel in the stack?

Public sources only. An honest map: strengths, gaps, and the opening.

Section divider. ~8 minutes. Everything here is from public pages: intel.com, newsroom.intel.com, the public Engineering Guide and the PAPI platform survey in references.

## L1-33 — Five strategies on the original stack · who ships what, at which layer

Five strategies on the original stack · who ships what, at which layer 

| 
NVIDIA Full vertical platform | 
Google DeepMind Multimodal brain | 
Physical Intelligence General robot models | 
Figure & humanoid makers Body + brain + data fleet | 
Intel Open, low-power edge inference | 

8 Systems & apps | 
| 
via Apptronik, Boston Dynamics | 
| 
Figure 02 / 03 at BMW; Agility, Unitree, Mentee | 
Mobileye (AVs), majority-owned | 

7 Action & control | 
Isaac Lab policies | 
on-device model | 
action head only | 
whole-body control, own actuators | 
x86 host controller | 

6 Intelligence | 
GR00T | 
Gemini Robotics 2 | 
π0 → π0.7, openpi | 
Helix 02 | 
OpenVINO Physical AI runs others’ models | 

5 World modeling | 
Cosmos, Omniverse | 
Genie | 
| 
| 
| 

4 Perception & spatial | 
Isaac ROS, Metropolis | 
Gemini VLM | 
inside the VLA | 
inside Helix | 
OpenVINO CV / VLM inference | 

3 Sensing | 
| 
| 
| 
own sensor suite | 
RealSense, spun out 2025 | 

2 Dev & learning infra | 
Isaac Sim, Isaac Lab | 
MuJoCo | 
openpi, own data collection | 
own teleop data fleet | 
Robotics AI Suite, OpenVINO tooling, LeRobot / ROS 2 hooks | 

1 Compute | 
Jetson Thor, DGX | 
TPU, datacenter only | 
| 
| 
Core Ultra (CPU+GPU+NPU), Gaudi | 

shipping product at this layer · partial, or through partners · also in the market: Hugging Face LeRobot (open tooling), Qualcomm, Hailo, AMD (edge silicon), Waymo, Tesla (AV stacks), ROS 2 (middleware).

Read the columns, not the rows. NVIDIA goes wide. Figure goes deep: body, brain and data. DeepMind and PI bet on the brain alone. Intel sits where the model runs : the bottom of the stack and the inference layers.
Engineering Guide 2026 (“Google, NVIDIA, PI and Figure represent four different strategies”; “Intel’s opportunity”). NVIDIA Cosmos 3 · Gemini Robotics 2 · PI · Helix 02 .

Frame Intel's position against the others' strategies rather than as "NVIDIA competitor". NVIDIA owns the training + simulation + developer funnel. Intel's public story is about where the model runs: inside the robot, on an integrated SoC, with an open deployment stack.

## L1-34 — Intel on the stack (public footprint, 2025–2026)

Intel on the stack (public footprint, 2025–2026) 

8 Systems & applications Mobileye (Intel majority-owned, public company): ADAS / AV at scale; acquired Mentee Robotics humanoids (~$900M, Jan 2026) 

7 Action & control x86 as industrial / robot host controller; FPGA-class deterministic control (historically Intel PSG, now Altera) 

6 Intelligence & decision-making OpenVINO Physical AI : open-source runtime for robot policies / VLAs across CPU + GPU + NPU; camera, SO-101 & WidowX integrations, ONNX backends. Gap: no public Intel frontier robot foundation model. 

5 World modeling Gap: no Omniverse / Cosmos equivalent. Intel Labs co-created the open CARLA AV simulator (with CMU / Barcelona). 

4 Perception & spatial understanding OpenVINO for CV / VLM inference (mature, widely deployed). Movidius VPU lineage. 

3 Sensing RealSense depth cameras: spun out of Intel in July 2025 (Intel Capital invested in its $50M round), now independent. 

2 Dev & learning infra Robotics AI Suite (open source: ROS 2 samples, perception & manipulation libraries, benchmarks); OpenVINO model zoo & tooling; LeRobot / ROS 2 hooks via OpenVINO Physical AI 

1 Computing infrastructure Core Ultra Series 3 edge SoC (CPU + GPU + NPU) positioned for robotics; Gaudi 3 datacenter accelerator (128 GB HBM2e); Ethernet / networking; foundry & advanced packaging 

OpenVINO Physical AI · Core Ultra Series 3 for edge AI & robotics · Gaudi 3 · Robotics AI Suite · RealSense spin-out · Mobileye–Mentee · CARLA .

Highlighted layers (blue outline) are where Intel has a concrete public product today: silicon (Core Ultra, Gaudi), perception inference (OpenVINO) and now the policy runtime (OpenVINO Physical AI).
Be straight about the gaps: no frontier robot foundation model, no end-to-end simulation ecosystem, RealSense is no longer Intel. Mobileye is the biggest Intel-adjacent Physical AI asset and it sits at the application layer.
Reminder: this course is public; keep to public sources when you add commentary.

## L1-35 — Strengths, gaps, and the opening (analyst view, public Engineering Guide 2026)

Strengths, gaps, and the opening (analyst view, public Engineering Guide 2026) 

Strong 
• x86 robot / industrial host compute: huge software ecosystem, control + AI coexist 
• OpenVINO: mature deployment stack, now extends into a policy runtime 
• Integrated CPU + GPU + NPU: power-conscious heterogeneous execution fits service & industrial robots

Gaps 
• No public frontier robot foundation model (vs. Gemini Robotics, GR00T, π-family) 
• No Isaac / Omniverse-style simulation ecosystem 
• Developer mindshare: CUDA + Jetson + Isaac + GR00T is a tight funnel 
• Sensor ownership weaker since RealSense spin-out

The opening 
• Make open, heterogeneous, low-power robot inference trivially easy: ONNX / PyTorch export, ROS 2 + LeRobot, common camera APIs 
• A vendor-neutral safety runtime : deterministic action limits, observability, fallback 
• Reference designs running useful 0.5B–7B VLAs inside robot thermal envelopes 
• Foundry + packaging for heterogeneous robot SoCs

If VLA inference splits into a compact on-device action model + an occasionally-invoked large reasoner (as Google’s ER + VLA split suggests), integrated low-power edge SoCs become the natural home of the fast loop.

Engineering Guide 2026, “Intel strength / weakness / opportunity matrix” (independent analysis, public). Edge-platform price/TOPS data: PAPI survey in references/PAPI .

This is an outside analyst's view, cited as such. Use it to discuss, not to assert. The strategic bet in one sentence: NVIDIA owns where models are trained; the fight for where models run inside robots is open.
If asked about numbers: the PAPI survey in references lists public retail prices and NPU TOPS for ~30 edge platforms (Jetson, Core Ultra mini-PCs, Hailo HATs). Keep it to public figures.

## L1-36 — One token through a transformer · decoding is a streaming job

One token through a transformer · decoding is a streaming job 

DRAM · memory size (GB) 

layer 1 … layer 32: all the weights 
3B params × 0.5 byte (INT4) = 1.6 GB 

GB/s 
memory bandwidth 
all 1.6 GB cross here, 
once per token 

Compute · TOPS 
for each weight: one multiply, 
one add → 2 ops per parameter 
3B × 2 = 6 GOP per token 
(weights used once, then dropped) 

one token out 
“red” · or one action chunk 

next token: read all 1.6 GB again · and again · 10–60 times a second 

time per token = max ( bytes of weights ÷ GB/s , ops per token ÷ TOPS ) · the slower of the two wins; the other one idles

| memory GB/s | dense TOPS | 3B INT4 model (1.6 GB, 6 GOP / token) | YOLO11n per frame (2.6 MB weights + ~30 MB activations, 6.5 GOP) | 

Raspberry Pi 5 (CPU) | 17 | ~0.6 | 94 ms memory vs 10 ms compute → ~10 tokens/s | 2 ms memory vs 11 ms compute → compute-bound, ~10–20 fps in practice | 

Pi 5 + Hailo-8L HAT | 17 | 13 | same 94 ms: the NPU cannot help a bandwidth problem | 0.5 ms compute → 60+ fps (weights live on-chip) | 

Jetson Orin Nano Super | 102 | 33 | 16 ms vs 0.2 ms → ~60 tokens/s ceiling; 43 measured (NVIDIA, Llama 3.2 3B) | >100 fps | 

Core Ultra 200V mini-PC | 136 | ~50 (NPU) + GPU | 12 ms → ~80 tokens/s ceiling; 32 GB on package, so a 7B also fits | >100 fps | 

A language or action model at batch 1 is a 1.6 GB file you re-read every step : bandwidth sets the speed, TOPS sit idle. A vision model is the opposite: 2.6 MB of weights doing 6 GOP of math : TOPS set the speed. Same chip, two different games.

Per-token arithmetic: 2 ops per weight for a dense matrix-vector product (any transformer-inference text, e.g. Pope et al., “Efficiently scaling transformer inference”, 2022 ). Orin Nano Super measurement: NVIDIA developer blog, Dec 2024 (Llama 3.2 3B INT4, 43 tok/s). YOLO11n figures: Ultralytics . Bandwidth / TOPS: vendor spec sheets (next slides).

Walk the picture left to right. A transformer is a stack of layers; every layer is a few big weight matrices. To produce one token (or one action chunk for a robot), the model multiplies its input vector through every matrix in every layer. Each weight is used exactly once per token: one multiply, one add, then it is dropped and the next one is fetched. So per token you move every byte of the model across the memory bus and do two operations per weight. The ratio, ops per byte, is about 2 for INT8 and about 4 for INT4, no matter how big the model is. That is the pink point far left on the roofline in the next slide.
Then the loop: the token you just produced is appended to the input and you do it all again. Ten to sixty times a second, you stream the whole model out of DRAM. Bandwidth is the speed limit; a faster NPU cannot help. The Pi + Hailo row makes that concrete: the HAT turns YOLO from 15 fps into 60+, and does nothing at all for the language model.
Compare YOLO: 2.6 MB of weights, which fit in cache or on-chip SRAM, applied to 400×400 output positions. Each weight is reused thousands of times per frame, so the game is arithmetic, not bytes.
Orin Nano arithmetic: 1.6 GB ÷ 102 GB/s = 16 ms, ~60 tokens/s; NVIDIA measures 43, i.e. ~70% of the bandwidth ceiling, which is typical for a well-tuned engine. Pi 5: 17 GB/s nominal, ~7 GB/s achieved by one core on STREAM; the 10 tokens/s is the optimistic ceiling.
Prefill (reading the prompt, or a VLM looking at an image) is different: hundreds of tokens share one pass over the weights, so it is compute-bound like vision. That is why a VLA's vision encoder and its action decoder live in different regimes.

## L1-37 — The game of AI on the edge · what actually limits a robot brain

The game of AI on the edge · what actually limits a robot brain 

operations per byte fetched from memory (log) 
achieved ops / s (log) 

a chip with 2× the TOPS 

roof = peak TOPS 
slope = memory GB/s 

ridge = TOPS ÷ GB/s 

idle compute 

LLM / VLA decode, batch 1 
~1 op per byte: memory-bound 

vision encoder / CNN 
100s of ops per byte: compute-bound 

Roofline model (Williams, Waterman & Patterson, 2009). Attainable speed = min(peak TOPS, intensity × GB/s).

1 · Does it fit? Memory capacity 
Parameters × bytes per weight, plus a working set (KV-cache, activations). A 7B model: 14 GB in FP16, 7 GB in INT8, 3.5 GB in INT4. The GB column decides what can run at all.

2 · How fast does it talk? Memory bandwidth 
Each generated token or action reads every weight once: tokens/s ≤ GB/s ÷ model GB . A 3.5 GB model on 17 GB/s (Pi 5): ~5 tokens/s, whatever the TOPS; on 102 GB/s (Orin Nano): ~30. Compute sits idle. That is the memory wall (Wulf & McKee, 1995).

3 · How fast does it see? XOPS 
Vision encoders and CNNs reuse each weight across ~1,000 image patches, so TOPS matter. Small print: TOPS are quoted at the vendor’s favourite precision (INT8 vs FP4, sparse vs dense) and NPUs rarely reach the peak. Dense INT8 is the honest unit.

4 · What does it cost? Price & power 
Bandwidth is the expensive resource: on an Orin Nano, 1 GB/s costs ~160× what 1 GOPS costs. Energy too: one DRAM access ≈ 100–1,000 INT8 multiplies (Horowitz, 2014). So the levers are fewer bytes (INT4, small action heads) and on-chip SRAM (Hailo, Groq). A robot’s budget is watts and dollars: tokens per joule, frames per dollar.

Match the model to the metal. A VLA does both jobs: the encoder sees (TOPS), the action head talks (GB/s). So read the next table as: GB = what fits · GB/s = how fast it decides · TOPS = how fast it sees · W, $ = whether it ships.

Williams, Waterman, Patterson, “Roofline”, CACM 2009 · Wulf & McKee, “Hitting the memory wall”, 1995 · Horowitz, “Computing’s energy problem”, ISSCC 2014 · bandwidth / price figures from the vendor spec sheets on the next slide.

This is the physics behind the next table. Two numbers describe a chip: peak TOPS and memory GB/s; their ratio is the ridge point. Two numbers describe a workload: how many operations it does per byte it fetches. Autoregressive decoding at batch 1 (an LLM answering, a VLA emitting the next action chunk) reads the whole model once per step, so it sits at ~1 op/byte, far left of every chip's ridge: it is bandwidth-bound and TOPS are wasted. Vision encoders and CNNs process a whole image at once, reusing each weight across all patches, so they sit right of the ridge: compute-bound, TOPS matter. That is why a 13-TOPS Hailo with no DRAM at all runs YOLO happily but cannot serve an LLM, and why a Pi 5 with 300 GOPS of CPU still decodes a 7B model at 5 tokens/s.
Fragment 4 (dashed roof): doubling TOPS raises the flat part only. The slope, and therefore every memory-bound workload, does not move. The only ways to move it: more GB/s (expensive: HBM, many channels), fewer bytes (quantization, smaller action heads), or no DRAM traffic at all (model lives in on-chip SRAM, which is why Groq and Cerebras exist, and why Hailo works for small vision models).
Price per resource on a $249 Orin Nano Super: 16.5 TOPS-equivalent dense INT8 → ~$0.015 per GOPS; 102 GB/s → ~$2.4 per GB/s. Ratio ~160, which is also its ridge point, by construction. Energy from Horowitz's ISSCC 2014 keynote: a 32-bit DRAM read costs ~640 pJ; an 8-bit integer multiply ~0.2 pJ, add ~0.03 pJ. Moving data is the energy bill, not the math.
Why this matters for robots: the three clocks. The fast loop wants a compact action model whose weights fit in cache-like memory; the slow loop can afford a big reasoner elsewhere. Integrated SoCs with shared CPU+GPU+NPU memory are attractive exactly because the action model never crosses a PCIe bus.

## L1-38 — Head to head · Jetson Orin Nano Super vs Core Ultra 7 258V, same workloads

Head to head · Jetson Orin Nano Super vs Core Ultra 7 258V, same workloads 

NVIDIA Jetson Orin Nano Super · $249 dev kit 
8 GB LPDDR5 · 102 GB/s · 67 sparse / 33 dense INT8 TOPS · 7–25 W · Arm CPU + Ampere GPU · CUDA, TensorRT, Isaac

Intel Core Ultra 7 258V mini-PC · ~$700–1,000 system 
32 GB LPDDR5X on package · 136 GB/s · 47 NPU + 67 GPU INT8 TOPS · 17–37 W · x86 CPU + Arc GPU + NPU · OpenVINO

Same workload | Orin Nano Super | Core Ultra 7 258V | What decided it | 

3B-class LLM · INT4 · batch 1 decode | 43 tokens/s (Llama 3.2 3B, MLC) = 0.42 tok/s per GB/s | 54 tokens/s (Dolly-v2 3B, OpenVINO 2025.3, Arc GPU) = 0.40 tok/s per GB/s | Bandwidth. Both land at ≈ 0.4 × GB/s. The TOPS columns did not predict this; the GB/s column did. | 

7–8B-class LLM · INT4 · batch 1 decode | 19–22 tokens/s (Llama 3.1 8B · Qwen2.5 7B) | 17–20 tokens/s (Qwen-7B · Zephyr-7B) | Bandwidth again. 2.5× the bytes per token → ~2.5× fewer tokens, on both. | 

YOLO26n · 640 px · Ultralytics benchmark, batch 1 | 3.8 ms INT8 · 4.6 ms FP16 (TensorRT) ≈ 260 fps | 3.5 ms INT8 · 3.3 ms FP16 (OpenVINO, GPU) ≈ 300 fps | Compute , and both have plenty: a 30 fps camera uses ~12% of either chip. | 

So why 3–4× the price? Not for speed on one model: the two boxes are within 25% of each other on every row above.

You pay for GB. 32 GB vs 8 GB: a 7B at INT8, a 14B at INT4, or VLA + VLM + SLAM + planner all resident at once . On 8 GB you pick one.

You pay for a PC. x86 host, PCIe lanes, the ROS 2 stack, drivers and vendor tools on the same box. Jetson pays you back with $249 and the CUDA / Isaac funnel.

Rule of thumb: one model, under 8 GB, one or two cameras → the $249 box is the right answer. Many models resident, a big reasoner onboard, or an x86 software stack to carry → you are buying memory and a PC , not TOPS.

LLM: NVIDIA developer blog, Dec 2024 (INT4, MLC) · OpenVINO 2025.3 GenAI benchmarks (INT4-mixed, 2nd-token rate, built-in GPU; model families differ, sizes match). YOLO26n: Ultralytics Jetson guide · Ultralytics OpenVINO guide (same benchmark tool, COCO128, imgsz 640). Prices: NVIDIA MSRP; mini-PC street range.

The point of this slide is not who wins. It is that the previous two slides predict the result. Decode rate ÷ bandwidth comes out at 0.40–0.42 tokens/s per GB/s on both chips, with different vendors, runtimes and ISAs. That is the memory wall measured in the wild: a 3B INT4 model is ~1.6–2 GB, so 102 GB/s gives a ~55 tok/s ceiling and 136 GB/s a ~75 tok/s ceiling; both runtimes reach ~70% of it. For the 7–8B class the per-GB/s number drops slightly on both (KV cache and overheads), and Intel's published models (Qwen-7B first generation, Zephyr) are older and a little heavier than NVIDIA's (Llama 3.1 8B, Qwen2.5 7B), so call it a tie rather than reading the 10% either way.
YOLO26n: same Ultralytics benchmark function on both, so the numbers are comparable, but note two honest caveats. Intel's 3.3–3.5 ms is on the Arc iGPU; on the NPU the same model is ~24 ms, so "platform TOPS" is not one number you can use. And both boxes are far above camera rate; detection is not what you buy either chip for.
What the price gap buys: memory capacity (32 GB on package vs 8 GB), a general-purpose x86 host (the rest of the robot's software, drivers, PLC and vendor tools), more I/O, and a wider thermal envelope. What Jetson buys: the cheapest bandwidth on the market at $249 (next slide shows it as a map) and the deepest robotics software funnel. If the job is a single VLA under 8 GB, the Jetson is simply the right tool; the Intel pitch starts when several models must live in memory at once or when the robot is already a PC.

## L1-39 — Edge compute, side by side (vendor spec sheets, late 2025)

Edge compute, side by side (vendor spec sheets, late 2025) 

Platform | AI engine | Peak AI compute (vendor figure) | Memory | Power envelope | Typical price | Software funnel | 

Raspberry Pi 5 (8 GB) | 4× Cortex-A76 CPU only | no NPU · CPU inference | 8 GB · ~17 GB/s | 5–12 W | ~$80 | Linux, Python, ROS 2; hobby & education default | 

Pi 5 + AI HAT+ (Hailo-8 / 8L) | Hailo-8 NPU | 26 / 13 TOPS INT8 | 8–16 GB host | ~8–15 W | ~$150–200 | Hailo SDK; fixed-function CV models | 

NVIDIA Jetson Orin Nano Super | Ampere GPU + DLA | 67 TOPS INT8 (sparse) | 8 GB · 102 GB/s | 7–25 W | $249 dev kit | CUDA · TensorRT · Isaac ROS · Isaac Sim · GR00T; the tightest robotics funnel today | 

NVIDIA Jetson AGX Orin 64 GB | Ampere GPU + DLA | 275 TOPS INT8 (sparse) | 64 GB · 205 GB/s | 15–60 W | $1,999 dev kit | 

NVIDIA Jetson AGX Thor | Blackwell GPU | 2,070 TFLOPS FP4 (sparse) | 128 GB · 273 GB/s | 40–130 W | $3,499 dev kit | 

AAEON UP Nexus WCL (4″×4″ dev board) | Intel Core Series 3 (Core 7 350 / Core 5 320): CPU + GPU + NPU | up to 40 platform TOPS INT8 | up to 48 GB LPDDR5 · 256 GB UFS | ~35 W typical | new (late 2026); quote via UP Shop | OpenVINO · OpenVINO Physical AI · ONNX / PyTorch · ROS 2; x86 host + inference in one SoC; 40-pin GPIO + RS-232/485 on the UP board | 

Intel Core Ultra 200V (e.g. 258V) mini-PC | CPU + Arc GPU + NPU 4 | 47 NPU + 67 GPU ≈ 120 platform TOPS INT8 | 32 GB on-package · 136 GB/s | 17–37 W | ~$700–1,000 system | 

Intel Core Ultra Series 3 edge SoC | CPU + Arc GPU + NPU 5 | 50 NPU · up to 180 platform TOPS INT8 | up to 96 GB LPDDR5X | ~15–45 W SKUs | systems shipping 2026 | 

AMD Ryzen AI Max+ 395 mini-PC | CPU + RDNA 3.5 GPU + XDNA 2 NPU | 50 NPU TOPS · 126 platform | up to 128 GB · 256 GB/s | 45–120 W | ~$1,800–2,000 system | ROCm / Vitis AI · ONNX; big unified memory for local LLMs | 

Qualcomm Dragonwing IQ-9075 | Hexagon NPU | 100 TOPS INT8 | up to 36 GB | ~15–40 W | EVK ~$1,000+ | Qualcomm AI Hub / QNN; phone-silicon heritage, long-life industrial SKUs | 

TOPS are not comparable across vendors (sparse vs dense, INT8 vs FP4, NPU-only vs platform). Read the table as tiers : Pi-class hobby boards · 50–150 TOPS integrated SoCs at 15–40 W where Intel , AMD and Qualcomm compete with Orin · and the Thor class alone at the top. The real differentiator is the software funnel , not the TOPS column.

Public spec sheets: NVIDIA Jetson Orin · Jetson Thor · Raspberry Pi AI HAT+ · UP Nexus WCL (AAEON) · Core Ultra 200V brief · Core Ultra Series 3 for edge · Ryzen AI Max · Dragonwing IQ-9 · price/TOPS survey: references/PAPI .

Purpose: give the room a feel for where Intel compute sits at the edge. Three tiers. (1) Pi 5 alone has no NPU; with a Hailo HAT it does fixed-function vision well but cannot run a VLA. (2) The 15-40 W integrated-SoC tier is where Orin Nano/NX, Core Ultra, Ryzen AI and Dragonwing all land with 50-180 TOPS and 8-128 GB; this is the tier that fits inside most service and industrial robots, and it is where the fight is open. (3) Thor is in a class of its own for humanoids that carry a battery for it. The UP Nexus WCL (AAEON, Core Series 3 / Wildcat Lake, 40 TOPS, 35 W, GPIO + serial) is the Intel entry at the Pi-5 / Orin-Nano dev-board tier: same 4x4 inch class, x86, OpenVINO, no add-on accelerator.
Be honest: Jetson wins on the software funnel (CUDA, Isaac, GR00T). Intel's pitch is x86 host + inference in one package, heterogeneous CPU/GPU/NPU scheduling via OpenVINO, and now a policy runtime. Memory bandwidth matters as much as TOPS for transformer policies: Core Ultra 200V at 136 GB/s vs Orin Nano at 102 GB/s is a fairer comparison than the TOPS headline.
All figures are vendor-published peak numbers and street prices at the time of writing; the PAPI survey in references has retail-listing evidence per platform.

## L1-40 — The map · what you actually pay for is bandwidth (log–log)

The map · what you actually pay for is bandwidth (log–log) 

$50 $100 $300 $1,000 $3,000 
price of the box (dev kit or system) 

10 30 100 300 
memory bandwidth, GB/s 

4 12 40 120 
≈ actions / s, 3B INT4 policy (0.4 × GB/s) 

≥ 20 actions/s with a 3B model needs ≥ 50 GB/s 

$2.50 per GB/s 
$10 per GB/s 

Pi 5 8 GB · 5–12 W 
Pi 5 + Hailo HAT same GB/s, +13 TOPS 
Orin Nano Super 8 GB · 7–25 W 
Core Ultra 200V PC 32 GB · 17–37 W 
AGX Orin 64 GB · 15–60 W 
Ryzen AI Max+ PC 128 GB · 45–120 W 
Thor 128 GB · 40–130 W 

How to read it Up = decides faster (and, with the right axis, how many policy steps per second a 3B action model gets). Right = costs more. Labels give what fits (GB) and what the battery must carry (W).

Bandwidth has a price Every box sits between $2.50 and $13 per GB/s . The Pi is not cheap bandwidth, it is just little bandwidth ($4.70 per GB/s). The Orin Nano Super is the cheapest GB/s on the market, which is why it is everywhere.

Draw your line Pick the action rate and model size the robot needs; that is a horizontal line. The cheapest point above it, whose GB holds your models and whose W fits your battery, is the answer. Pi-class boards sit below the line for any transformer policy.

What is not on the axes Software funnel, I/O, industrial temperature range, 10-year supply, determinism. Those move the decision between neighbours on the map; they never move a point across the line.

Nobody buys TOPS per dollar. You buy the cheapest box that clears every bar of your job at once: GB/s for the loop rate, GB for the models, W for the battery. One YOLO on one camera ≈ $100–200 · a VLA-driven arm ≈ $250–1,000 · a 70B reasoner onboard ≈ $2,000–3,500.

Bandwidth and prices from the previous table (vendor spec sheets, MSRP or street price). Right axis: 0.4 tokens/s per GB/s is the measured ratio from the head-to-head slide; treat it as ±30%. Points are placed on a log–log grid: x = price, y = GB/s; GB/s per $ lines are straight because both axes are logarithmic.

The normalization is the point. TOPS per dollar makes the Pi + Hailo look like a bargain and is irrelevant for anything that decodes a transformer. GB/s per dollar is the resource robots actually buy, and it is remarkably flat: $2.50 to $13 per GB/s across a 40× price range. The second normalization converts GB/s into something a roboticist cares about: policy steps per second for a 3B INT4 model, using the 0.4 ratio both vendors measured. That lets you draw the only line that matters: the action rate your fast loop needs. Anything below it cannot run that policy at that rate, at any TOPS.
Walk the map: the Pi family sits at 17 GB/s, ~7 actions per second on a 3B model, enough for a slow tele-op assistant, not for a manipulation policy; adding a Hailo HAT moves it right, not up. The Orin Nano Super at $249 is the knee of the curve. The Core Ultra PC buys 30% more bandwidth and 4× the memory at 3–4× the price. AGX Orin, Ryzen AI Max and Thor are the "whole brain in one box" tier: 64–128 GB so a VLM, a VLA, SLAM and a reasoner all live resident, and 200–270 GB/s. Thor also brings an order of magnitude more FP4 TOPS, which matters for the vision encoders and for serving several models, not for the decode rate of any one of them.
What the axes hide: software (CUDA and Isaac are a real moat), I/O and buses (how many cameras, CAN, EtherCAT), industrial qualification and supply life (a 10-year SKU is worth money to an integrator), and deterministic timing for the safety loop. These choose between neighbours on the map. They do not lift a point above the bandwidth line.

## L1-41 — OpenVINO Physical AI: running robot policies on CPU + GPU + NPU

Intel, in its own words

OpenVINO Physical AI: running robot policies on CPU + GPU + NPU

Video: Intel Software, “OpenVINO Physical AI” (official public YouTube channel, ~6.5 min). Play an excerpt. Requires internet.

Optional, play 60-90 seconds (e.g. the demo section). Everything here is public marketing material. It shows the "inference inside the robot" bet concretely: policy runtime, heterogeneous execution, OpenVINO tooling.

## L1-42 — 2026 reality check

Calibration

2026 reality check 

Between the demo video and the deployed product there is a long road.

Section divider. ~6 minutes.

## L1-43 — How mature is it, really?

How mature is it, really?

Capability | 2026 maturity | Why | 

Conventional object recognition | Widely deployed | Mature computer vision | 

Open-vocabulary perception (“find the thing that opens bottles”) | Production-ready | Modern VLMs ground language in images well | 

Warehouse picking of bounded item sets | Commercial | Constrained manipulation works; variety expanding | 

Natural-language robot commands | Lab → early commercial | Robustness is task / environment dependent | 

Tabletop manipulation, few-demo task learning | Lab → early commercial | Strong demos; reliability varies | 

Humanoid whole-body autonomy in factories | Advanced prototype / pilots | Helix 02, Digit, Atlas; narrow workflows | 

Long-horizon autonomous planning | Research | Multi-minute demos exist; compounding error severe | 

General household robot | Research | Impressive demos, insufficient reliability evidence | 

Autonomous lifelong learning | Research | Safety, forgetting, online data quality unsolved | 

Always ask: research benchmark, selected demo, unedited demo, customer pilot, paid deployment, or broadly replicated capability? They are routinely conflated.

Engineering Guide 2026, “Technology-readiness assessment”.

The question in the takeaway box is the single most useful tool for a manager evaluating a Physical AI pitch. Teach them to ask it.
Calibration line: we are impressed by an arm that slowly places a cup because our expectations are low, the way we were impressed by the first chat assistants in 2022 and now find those answers clumsy. In language-model terms, Physical AI is somewhere around 2012-2017: the recipe exists, the scale and the data do not yet. The ocean is still blue.

## L1-44 — The 2026 frontier, in one line each

The 2026 frontier, in one line each

Jul 2026 Gemini Robotics 2 Google DeepMind. Whole-body humanoid, three-model ecosystem (VLA + ER 2 + on-device).

Apr 2026 π0.7 Physical Intelligence. “Step-change” generalization claims; open ecosystem.

2026 GR00T 1.7 · Cosmos 3 NVIDIA. ~3B robot policy, ~40k h data; world model across text, video, sound, action.

2026 Helix 02 Figure. Pixels-to-whole-body humanoid; 4-minute dishwasher demo; BMW line.

2026 OpenVINO Physical AI · Core Ultra S3 Intel. Open policy runtime on CPU + GPU + NPU; 130+ companies evaluating Series 3 (Intel claim).

2026 LeRobot Hugging Face. One open library spanning ACT, Diffusion Policy, π-family, GR00T, SmolVLA and cheap arms.

Two trajectories converging: scale model knowledge (start from a VLM, add robot data: RT-2, OpenVLA, π0) and scale action modeling (ACT, Diffusion Policy, flow matching). Leaders now do both.

Company announcements as cited in the Engineering Guide 2026 source list; treat performance claims as vendor demonstrations.

Dates and numbers are company-reported. The structural point: the field moved from "one model per robot per task" (2020) to "foundation policies adapted with ~100 demos" (2024) to "whole-body humanoid policies and world models" (2026), in six years.

## L1-45 — Gemini Robotics 2: whole-body intelligence on a humanoid

The frontier, on video

Gemini Robotics 2: whole-body intelligence on a humanoid

Video: Google DeepMind, “Gemini Robotics 2 brings whole body intelligence” (official channel, with Apptronik). A vendor demo; apply the maturity question from two slides ago. Requires internet. Optional.

Optional closer for the section, ~45 seconds. Immediately apply the calibration question: selected demo or replicated capability? Good discussion trigger before the wrap-up.

## L1-46 — A local note: Israel’s Physical AI ingredients

A local note: Israel’s Physical AI ingredients

Strong upstream: computer vision, autonomous-vehicle expertise (Mobileye), defense autonomy, semiconductor design, startup density, academic robotics labs (Technion, TAU, Weizmann, BGU, Bar-Ilan…).

Weaker downstream: no large base of robot manufacturers generating a data flywheel at fleet scale.

Credible niche: small, efficient, safety-aware robot intelligence at the edge , not humanoid factory volume.

Mobileye → Mentee Robotics Humanoids; acquisition announced Jan 2026, ~$900M; PoC deployments targeted 2026, series production 2028 (company targets).

Enigma Robot-agnostic foundation models; reported $71M seed, Jul 2026.

Pickommerce · Skyline Robotics · Robotican Applied Physical AI: logistics picking, façade cleaning, autonomous systems.

National AI compute Israel Innovation Authority supercomputer-access program (2026).

Mobileye–Mentee · IIA supercomputer access · Engineering Guide 2026, “Israel’s Physical AI ecosystem”.

Optional slide depending on audience; skip if short on time. Figures are from public press releases.

## L1-47 — Four things to take home

Four things to take home

① Same recipe, new loop Same AI, bigger space: more inputs, more outputs, data collected not harvested. Genuinely new: your action changes your input, mistakes are physical, planning is time-bounded.

② Sensing ≫ vision Range, touch, force, sound, chemistry, temperature, and the body’s own state. Fusion is the job. The field is vision-heavy only because images were free.

③ Not only robotics AVs, drones, farms, factories, satellites, labs, buildings, simulators. Physical AI ⊃ Embodied AI ⊃ Robotics.

④ The stack, and Intel in it Eight layers; “foundation model around a real-time kernel”. Intel’s public footprint: edge SoCs, OpenVINO (+ Physical AI runtime), Gaudi, Mobileye. Gaps: robot foundation model, simulation, mindshare. Opening: open, low-power, safe edge inference.

Recap. Ask for one question per take-home if time permits.

## L1-48 — Where the course goes next

Where the course goes next

2 · Sensing, perception & world models Sensor physics, fusion, SLAM, VLMs, digital twins vs. simulators, Cosmos / Genie.

3 · Decision & action: VLAs RT-1 → RT-2 → OpenVLA → π0 → GR00T; action chunking; the hybrid learned + classical stack.

4 · The data bottleneck Teleoperation, OXE / DROID, sim-to-real, human video, the robot-data flywheel.

5 · Compute, industry & 2030 Edge vs. datacenter silicon, the player map, maturity, open questions.

Each later lecture may add an optional hands-on lab (e.g. run a VLM on a webcam; teleoperate a $300 arm with LeRobot).

Full plan: course/COURSE_PLAN.md · Slides & references: github.com/avisalmon/PhysicalAI 

Preview. Invite suggestions on which labs would be most useful for this audience.

## L1-49 — Sources & further reading

Sources & further reading

Course references (in repo) 

VLM / VLA / Physical AI Engineering Guide 2026 (primary source for models, data, maturity, Intel analysis)

Physical AI — Taxonomy, Technology Stack, and Ecosystem Mapping (stack layers, sensors, applications)

PAPI: Physical AI Platform Index (edge-compute platform survey)

Vendor & ecosystem pages 

Intel OpenVINO Physical AI · Core Ultra Series 3 for robotics 

NVIDIA Cosmos 3 · Isaac GR00T 

Gemini Robotics 2 · Figure Helix 02 · Physical Intelligence 

LeRobot · OpenVLA · openpi 

Papers to read first (★ from the Engineering Guide) 

CLIP (2021) · Flamingo (2022) · BLIP-2 (2023) · LLaVA (2023)

PaLM-E · SayCan (2022–23)

RT-1 (2022) · RT-2 (2023)

ACT / ALOHA · Diffusion Policy (2023)

Open X-Embodiment (2023) · DROID · Octo (2024)

π0 (2024) · Genie (2024)

All content in this course is built from public sources. Corrections and pull requests welcome.

Leave this slide up during Q&A.

