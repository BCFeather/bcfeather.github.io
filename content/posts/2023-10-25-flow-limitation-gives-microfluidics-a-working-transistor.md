---
slug: "flow-limitation-gives-microfluidics-a-working-transistor"
title: "Flow limitation gives microfluidics a working transistor"
date: "2023-10-25T10:10:00+08:00"
categories: [science]
description: "A flexible channel that collapses under pressure reproduces the saturation curve of a transistor in flow and pressure, allowing amplifiers, logic gates, latches and a particle dispenser to be built entirely from tubing."
---

Microfluidics has delivered labs on chips that do molecular biology, synthesis and diagnostics, and it still lacks the equivalent of a transistor. Fluid handling is done with pumps, valves and tubing, each addressed individually, so the number of operations scales with the number of connections rather than with the complexity of the task. A chip that performs a hundred assays needs a hundred pumps, and the cost of the plumbing exceeds the cost of the assay.

A transistor solves that by amplifying and by saturating, so a small control signal governs a large current and the output is insensitive to the input once the device is on. Earlier fluidic analogues passed flow but could not saturate, which meant no proportional amplification and no cascadable logic. The new device, reported in *Nature* on 25 October, is built on a phenomenon called flow limitation.

Flow limitation appears when a channel narrows under pressure, so that increasing the driving pressure no longer increases the flow. The device is a flexible tube whose cross-section collapses progressively, and its flow-pressure curve reproduces the shape of a transistor's current-voltage curve, including the flat region where the output is set by the control line and not by the supply. The collapse is elastic, so the device returns to its open state when the control pressure is released, which gives the latch its memory.

With that curve, the standard circuits transfer directly. The authors built an amplifier, a pressure regulator, a level shifter, a logic gate and a latch, then combined them into a timer and a clock. Each element is a length of tubing and a control channel, and the design rules are the ones an electronics textbook would give for the equivalent circuit.

A demonstration device dispenses single particles. A circuit senses a particle passing a constriction, counts it, and triggers a dispense when the count reaches a threshold, which is the kind of decision that normally requires a computer and a camera. Doing it in fluid, with no electronics at the point of use, is what the analogy buys.

Limits remain. The devices are made of soft materials, they respond on the timescale of the tubing's mechanical relaxation, and their behaviour depends on the fluid's viscosity and on temperature. Fabrication is by moulding, which is cheap and is not yet a process that yields thousands of identical units. The comparison to integrated circuits is suggestive and the density is nowhere near it. Nothing here operates faster than a few hertz, which is slow compared with the electronic circuits the authors invoke.

Where such controllers could matter is in settings where a pump and a computer are the wrong tools: implantable drug delivery, point-of-care tests in places without reliable power, and autonomous reactors that must respond to a local measurement. A fluidic circuit that decides when to dispense, using the fluid itself as the signal, is a small but real step towards a chip that runs without a controller. The group's own demonstration is a single dispenser, and a working array would need hundreds of them from one moulding.
