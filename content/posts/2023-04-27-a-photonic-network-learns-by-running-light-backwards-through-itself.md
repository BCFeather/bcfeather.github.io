---
slug: "a-photonic-network-learns-by-running-light-backwards-through-itself"
title: "A photonic network learns by running light backwards through itself"
date: "2023-04-27T10:20:00+08:00"
categories: [science]
description: "A three layer silicon photonic network with programmable phase shifters was trained by in situ backpropagation, in which forward and backward light interfere to give the gradient, and it matched digital simulation on classification tasks up to sixty four ports."
---

Training a network means computing a gradient, and computing it inside the hardware removes a round trip through a separate computer. A paper in *Science* performs the step with light and measures the result on chip. Matrix multiplication dominates the energy cost of inference, and optics performs it with little loss and no clock. A photonic mesh can hold many weights in a small area, and area is what limits electronic accelerators.

The network was built from Mach Zehnder interferometers arranged in a mesh, and a mesh of interferometers implements a matrix multiplication at the speed of light. Phase shifters set the weights, because a phase is the quantity that a silicon waveguide controls most precisely. Unitary matrices are the natural operation of lossless optics, and a mesh composes them into an arbitrary transform. Errors in the gradient come from detector noise, and noise sets the accuracy that training can reach.

Backpropagation ran in situ, with forward and backward light interfering inside the mesh, and interference yields the gradient without any analytic model of the device. A measured gradient also includes the fabrication error that a model would miss. Fabrication variation shifts phases away from their design values, so calibration is a permanent task in photonic hardware. The same interference rule applies to any reciprocal mesh, so the method does not depend on this layout.

The measured gradients trained a three layer chip, and the chip reached the accuracy of a digital simulation of the same architecture. Matching a simulation is the standard benchmark for an analogue processor. A simulation of a sixty four port network trained on handwritten digits reached comparable accuracy, which suggests the method does not degrade as the mesh grows. A backward pass needs a source on the output side, and that source has to be phase locked to the forward light.

Nonlinearity has to be inserted between layers, and the absence of a good optical nonlinearity is the main weakness of the field. Photodetectors convert light into current at the output, and that conversion is where the photonic and electronic worlds meet. Thermal tuning consumes power as well, and power per weight limits how large a mesh can grow before tuning dominates. Training on chip also compensates for drift, since the gradient is measured through the drifted device.

Coherent light carries phase information, and coherence has to survive the whole circuit. A backward pass doubles the optical path that must remain coherent, which makes the demonstration harder than a forward only system. The demonstration is small, since a four port layer is far from a competitive accelerator, and the point here is the training rule.

Analogue electronics is pursuing the same idea, and the two approaches share the logic of measuring an error at the output and propagating it backwards. Silicon photonics adds bandwidth and adds calibration burden in the same step. Optical computing suits inference better than training today, and in situ training narrows the gap, because a chip that learns where it runs can adapt to its own drift.
