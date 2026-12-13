---
slug: "an-edge-of-graphene-acts-as-a-gate-shorter-than-one-nanometre"
title: "An edge of graphene acts as a gate shorter than one nanometre"
date: "2022-03-09T10:35:00+08:00"
categories: [technology]
description: "Side-wall molybdenum disulfide transistors on a two-inch wafer use the edge of a graphene layer as a gate electrode, reaching an on/off ratio above a hundred thousand."
---

A transistor's gate length sets how fast it switches and how much current it holds off in the off state. Shrinking that length below a nanometre runs into lithography, which cannot print a line that thin, and into silicon, which stops behaving as a switch once the channel is short enough for tunnelling. The two limits have arrived together, which is why the industry has run out of straightforward answers.

The device reported here sidesteps both. The gate is the edge of a graphene layer, a one-atom-thick sheet whose edge is sharp by construction rather than by patterning. The channel is a side wall of molybdenum disulfide standing against that edge, grown where it is needed. An edge has no width to speak of, so the gate is as short as a chemical bond is long.

Fabrication used chemical vapour deposition for both films across a two-inch wafer. That matters because a device defined by a material edge is only useful if the edge can be made everywhere at once. A single hand-made structure would demonstrate physics and prove nothing about manufacturing. Wafer-scale growth is the step that most two-dimensional devices never reach, and a process that covers two inches is the claim here.

Measured gate length came in under one nanometre, and the on/off ratio reached \(1.02\times10^{5}\) with a subthreshold swing down to 117 mV per decade. Simulations put the effective channel near 0.34 nm in the on state and 4.54 nm in the off state. The current at that ratio is small, and a logic gate needs a drive current as well as a contrast.

The geometry is what lets so short a gate work. Current flows along the wall rather than through a thin film, so the gate wraps a longer effective channel than its physical length. The off state rests on a real barrier rather than on the absence of one. A gate that wraps the channel also screens the fringing fields that make a short channel leak.

Limits are the demonstration and the measurement. One subarray was bonded and tested, the swing of 117 mV per decade sits well above the 60 mV an ideal switch would give, and a gate this thin raises the question of variability across a wafer. Contacts add resistance that a laboratory measurement can hide. The dimension itself is delicate to measure, since a sub-nanometre length cannot be read from an image and must be inferred from electrical behaviour.

What it changes is the endpoint of scaling. Moore's law has been read as a statement about lithography, and a device whose gate is defined by a material edge rather than by a printed line moves the constraint to the channel and the contacts. Whether a two-dimensional channel can carry enough current for a logic circuit is the next question. Scaling has always been an economic argument as much as a physical one, and a device that needs a new channel material changes the economics of a fabrication line.
