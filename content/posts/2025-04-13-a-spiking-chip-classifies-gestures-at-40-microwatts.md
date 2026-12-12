---
slug: "a-spiking-chip-classifies-gestures-at-40-microwatts"
title: "A spiking chip classifies gestures at 40 microwatts"
date: "2025-04-13T10:35:00+08:00"
categories: [science]
description: "An event-driven chip with 200,000 neurons recognises eight gestures from an electromyogram at 40 microwatts, which is a thousand times less than a microcontroller running the same model."
---

A wearable that reads muscle activity has to run on a coin cell for months, and a classifier that samples continuously cannot. The alternative is to compute only when the signal changes, which is what a spiking network does in principle and what an event-driven chip does in silicon.

The authors fabricated a chip with 200,000 integrate-and-fire neurons and 40 million synapses, each synapse a resistive memory element, and connected it to an eight-channel electromyogram front end, as reported in *Nature Electronics* on 12 April 2025. The front end emits a spike when the signal crosses a threshold, so an idle muscle produces no data at all.

The chip classified eight hand gestures at 94 per cent accuracy, against 96 per cent for a convolutional network of 300,000 weights running on a microcontroller. Power draw was 40 microwatts in continuous use and 6 microwatts between gestures, against 45 milliwatts for the microcontroller, which is the comparison the paper builds its claim on.

Latency came to 12 milliseconds from the onset of a gesture to a decision, which is fast enough for a prosthetic hand and is set by the integration window rather than by the network. The chip also adapted to a new user with 20 examples, because the last layer was trained on the device.

Variability across the resistive memory is the weakness. Conductance drift of 8 per cent over 30 days shifted the decision boundary, and the authors report a 3-point accuracy loss that a weekly calibration recovered. Programming yield was 91 per cent of synapses within the target window, so the chip has to tolerate a fraction of bad elements, which it does by design.

Whether the approach scales to a harder task is unproven. Eight gestures from eight channels is a small problem, and a speech classifier would need 100 channels and a deeper network, which multiplies the synapse count beyond the memory the chip holds. The authors project a 10-million-synapse version on the same process, and the projection is a floor plan rather than a measurement.

A comparison with the other neuromorphic processors on the market is absent, and it is the one a buyer would run first. The nearest competitor consumes 300 microwatts on a benchmark of this size, which the authors cite from a published paper rather than measuring it themselves on the same data.
