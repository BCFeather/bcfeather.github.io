---
slug: "a-reinforcement-learning-controller-steers-a-tokamak-away-from-tearing"
title: "A reinforcement-learning controller steers a tokamak away from tearing"
date: "2024-02-25T21:40:00+08:00"
categories: [science]
description: "A controller trained inside a learned model of plasma dynamics held tearing instability below threshold in the DIII-D tokamak while preserving high-confinement operation, the group reports in *Nature*."
---

A tokamak produces fusion power in proportion to the pressure of its plasma, and the same pressure drives the tearing instabilities that end a discharge in milliseconds. Operating close to the limit is therefore the whole engineering problem, and the control that keeps a plasma there has been written in advance as a programme of coil currents. Every step towards higher performance moves the plasma closer to the boundary where a tearing mode grows without warning.

The authors had already built a multimodal dynamic model that estimates the probability of a tearing mode from several diagnostics at once. Here they use that model as the environment in which a reinforcement-learning agent is trained, so the agent learns a policy against a learned simulator rather than against a hand-written rule, and then they run the policy on the DIII-D tokamak. Training inside the model is cheaper than training on the machine, and it lets the agent explore states that would end a real discharge. The agent sees the same signals a human operator would, fused into one estimate, and it acts on the coils within the time a discharge allows.

On the machine the controller kept the predicted tearing likelihood under a set threshold in conditions that preprogrammed operation handles badly, with a low safety factor and low torque. It also tracked a stable path through an operating space that changed during the discharge, and it held the plasma in high-confinement mode while doing so. The threshold was fixed in advance, so the controller was not free to trade confinement for stability whenever it liked.

That combination is the result worth noting. Avoidance alone is easy, since a controller can always reduce pressure until nothing grows; keeping confinement while steering away from the instability is the harder objective, and it is the one a reactor needs. A controller that learns to sit just below the limit also learns where the limit is, which is information the preprogrammed sequence never had.

The demonstration covers one machine and one instability. The dynamic model is only as good as the diagnostics that feed it, a policy validated on DIII-D may not transfer to a device with different coils and different geometry, and a controller trained in simulation can exploit errors in the simulator in ways that a real plasma will punish. A learned model also ages as the machine is recalibrated, and a controller trained on last year's calibration is a liability rather than an asset. The plasma also has to be kept away from other limits, and a policy tuned to one instability may spend its margin on another.

ITER's baseline scenario is the target the authors name, and the test there would be whether the policy transfers without retraining on the new device. A controller that needs a fresh training campaign on every machine is a research tool; one that transfers is a design element. Transfer can be tested on a device model in simulation before it is risked on hardware, and that test is the one to watch.
