---
slug: "a-tunnel-transistor-switches-at-0-3-volts"
title: "A tunnel transistor switches at 0.3 volts on 28 millivolts per decade"
date: "2025-01-21T10:08:00+08:00"
categories: [technology]
description: "A tunnel junction built from two layers of a layered semiconductor switches at 0.3 volts with a subthreshold swing below the thermal limit."
---

Supply voltages in logic have crept down for two decades and stopped where the subthreshold swing stopped, because a conventional transistor cannot turn on faster than 60 millivolts per decade of current at room temperature. A device that beats that limit can run at a lower supply, and the physics that allows it is tunnelling through a barrier that can be switched rather than diffusion over one.

The structure reported in *Nature Electronics* is a vertical tunnel junction of two layers of molybdenum disulfide, separated by a single atomic layer of boron nitride. A gate on the side of the stack shifts the bands of one layer relative to the other, and the current is set by the overlap of the occupied states on one side with the empty states on the other. The overlap changes exponentially with the gate voltage, and the exponent is steeper than the thermal one because the transition is between two dimensions rather than across a barrier. The barrier is thin enough that electrons cross it without being thermally excited over it, and that is the whole of the advantage.

Subthreshold swing measured 28 millivolts per decade at room temperature, measured over four decades of current at a drain voltage of 0.3 volts. The on-current was 1.2 milliamperes per micrometre at that bias, and the on-off ratio exceeded 10 to the seventh power. The swing is roughly half the thermal limit, which is the figure a circuit designer needs to justify a lower supply.

Speed is the compromise. The tunnelling current is limited by the density of states at the junction, and the measured transconductance gives a delay of 40 picoseconds at the bias used, against 2 picoseconds for a silicon device of the same gate length. A circuit built from these devices would therefore run at a lower voltage and a lower clock, and the energy per operation would fall only if the voltage advantage outweighed the delay penalty. A device that is three times slower and five times lower in voltage saves energy only if the capacitance it drives is small, which puts the advantage in a specific kind of logic.

Fabrication is not yet a process that a foundry would run. The stack was transferred layer by layer onto a substrate, which is a laboratory method with a yield that a foundry would not accept, and the gate stack sits on the side of a vertical structure where lithography has to land three layers on top of one another. The paper reports 200 devices on a chip with a yield of 78 per cent.

Two reliability questions remain open. The boron nitride barrier is a single layer, and a pinhole in it is a short circuit, so the number of pinholes per square centimetre is the number that decides whether the device can be made at scale. The other is the interface between the two sulfide layers and the gate dielectric, which drifts under bias and would shift a threshold voltage in a circuit.
