---
slug: "a-transformer-walked-a-humanoid-over-outdoor-ground-with-no-fine-tuning"
title: "A transformer walked a humanoid over outdoor ground with no fine-tuning"
date: "2024-04-21T15:50:00+08:00"
categories: [science]
description: "A causal transformer trained by reinforcement learning on randomized simulations in an ensemble of environments transferred zero-shot to a physical humanoid, which walked over outdoor terrain and recovered from pushes, the authors report in *Science Robotics*."
---

A humanoid robot is a control problem with a long history and a poor record outside the laboratory. Model-based controllers walk convincingly on known terrain and struggle on gravel, mud or a slope of unknown friction, because each requires a model of contact that nobody can write down. Learning a controller from simulated experience avoids the modelling step at the cost of a gap between simulation and reality. Every walking machine built before this decade carried a hand-tuned controller and a model of its own body, and each new terrain required an engineer.

The authors trained a causal transformer that takes the history of proprioceptive readings and the actions it has just taken and predicts the next action. The history is the model's memory of the terrain it is crossing, and the transformer uses it to adapt behaviour within a stride without changing any weights. Training used large-scale model-free reinforcement learning across an ensemble of randomized simulated environments.

The controller transferred to a physical robot without further training, walked over outdoor terrain, held its footing against external pushes and adapted in context. Zero-shot transfer of this kind depends on the randomization, which has to cover friction, mass distribution, actuator response and sensor noise broadly enough that the real world falls inside the training distribution. The robot in the demonstration was a commercial platform, which matters because a result on a bespoke machine says less about what a buyer can order.

Architecture is the novel part. A recurrent network or a policy conditioned on a latent variable can also carry memory, and a transformer handles long histories with fewer assumptions about how far back the relevant information sits. For legged locomotion that matters, because the cue that a foot is about to slip may lie several steps behind, in a pattern of small corrections that no single frame reveals.

A transformer that runs at control frequency is expensive on robot hardware, and the paper reports behaviour rather than a compute budget. The demonstration covers walking, and running, jumping and stair descent each stress the system differently. Robustness to a push is a test the field has used for years, and passing it says less than a week of continuous operation on a factory floor, which no humanoid has yet reported. Battery life sets the length of any test, and a transformer that runs on a graphics processor draws power that a humanoid has to carry.

Humanoids attract money because factories are built for human bodies and because a general-purpose machine is easier to sell than a single-task arm. The gap between a walking demonstration and a worker is measured in reliability, and reliability comes from the unglamorous engineering of actuators, batteries and fall recovery. A learned controller that adapts on unfamiliar ground is one of the pieces, and it now works. The field has learned to distrust videos of robots that work once, and the contribution here is a controller that generalizes.
