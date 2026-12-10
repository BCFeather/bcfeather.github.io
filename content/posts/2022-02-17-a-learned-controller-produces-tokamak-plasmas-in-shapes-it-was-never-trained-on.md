---
slug: "a-learned-controller-produces-tokamak-plasmas-in-shapes-it-was-never-trained-on"
title: "A learned controller produces tokamak plasmas in shapes it was never trained on"
date: "2022-02-17T11:15:00+08:00"
categories: [technology]
description: "A learned controller commands all the magnetic coils of a tokamak and produces elongated, negative-triangularity and snowflake plasmas, including two at once."
---

A tokamak holds a plasma in a magnetic bottle, and the shape of that bottle is set by coils adjusted faster than the plasma can move. Controllers have been designed by hand, one configuration at a time, and each new shape has cost months of engineering. The control problem is a shape held to a few millimetres while the plasma moves on a timescale of microseconds.

The architecture reported here learns the whole coil command from a high-level objective. A policy network is trained in simulation to satisfy physics and operational constraints, and it outputs currents for every coil at every control step rather than a correction to a human-designed law. Training ran in a simulator built from the machine's magnetic and kinetic models, and the policy was then transferred to the device, where diagnostics differ from a simulation's ideal sensors.

On the Tokamak a Configuration Variable the controller produced a range of shapes: elongated conventional plasmas, negative triangularity, and the snowflake configuration with its null near the divertor. Position, current and shape were tracked accurately in each case. Negative triangularity is attractive because it suppresses edge instabilities, and it is hard to hold because the coils must produce a shape the vessel was not optimized for.

It also held two plasmas at once. Sustained droplets, in which two separate plasmas coexist inside the vessel, were produced and maintained, a configuration that demands simultaneous control of two current channels through the same set of coils. The droplet result is the clearest evidence of generality, since it asks the controller to hold two current centroids at once.

Reinforcement learning fits because the plant is continuous, nonlinear and observed through many diagnostics. The reward can encode the constraints directly, and simulation supplies the millions of episodes that a physical machine cannot. Transfer from simulation to the device is where such work usually breaks, and these results survived it. A reward that encodes beta limits, elongation and coil current bounds turns engineering constraints into a training signal that needs no differentiation.

Limits are the machine and the regime. One tokamak, one size, and discharges measured in seconds rather than in the long pulses a reactor needs. The physics constraints enter through a reward designed by people, so the controller inherits their assumptions, and a reward that is wrong in an unmodelled corner will be exploited. The policy is opaque to the physicist, so a failure has to be diagnosed from the discharge rather than from the code. A reward is a proxy for an objective, and the proxy is where the assumptions enter.

What changes is the cost of a new shape. A controller that generalizes from an objective shortens the loop between an idea and a discharge. The reactor-scale question is whether that transfer holds when the vessel is larger, the fields stronger and the diagnostics fewer. Whether the policy can be retrained on a new machine within weeks is the engineering claim that matters.
