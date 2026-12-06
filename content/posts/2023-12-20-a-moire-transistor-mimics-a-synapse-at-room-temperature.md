---
slug: "a-moire-transistor-mimics-a-synapse-at-room-temperature"
title: "A moiré transistor mimics a synapse at room temperature"
date: "2023-12-20T10:35:00+08:00"
categories: [science]
description: "A twisted heterostructure of layered semiconductors stores a programmable conductance that persists after the gate pulse ends, giving a single device the synaptic plasticity that neuromorphic circuits usually build from many components."
---

Neuromorphic engineering borrows the arithmetic of the brain, where a synapse multiplies a signal by a weight and keeps that weight in a physical quantity. Silicon implements the multiplication with transistors and stores the weight in a capacitor, and both consume area and power. A capacitor leaks, and a leak is a weight that drifts. Analogue computing needs a memory that holds a value without being refreshed.

Two-dimensional semiconductors offer a different route. A moiré pattern formed by twisting two layers creates a periodic potential whose period is far longer than the lattice constant, and electronic states condense into flat bands where interactions dominate. The twist angle sets the period, so the potential can be designed instead of accepted. Flat bands enhance interaction, and interaction is what makes a switch hysteretic.

The device reported in *Nature* on 20 December combines the moiré stack with a floating gate. A voltage pulse traps charge in the moiré region, and the trapped charge shifts the conductance of the channel, where it remains after the pulse is removed. The floating gate is a layered stack that holds charge for hours. Reading the conductance does not disturb the trapped charge, so the weight is non-volatile.

Room-temperature operation is the advance. Earlier moiré devices that showed correlated behaviour required cryogenic cooling, and a synapse that works at four kelvin is a demonstration and not a component. Cooling to four kelvin was the price of the earlier demonstrations. A device that needs a cryostat cannot be integrated with a camera or a phone.

Plasticity appeared in the measurements. Repeated pulses accumulated the conductance in steps, paired pulses of opposite sign depressed it, and the device retained a continuous weight that could be read without a refresh. Potentiation and depression are the two operations that a training algorithm needs. Linearity of the update determines whether an array can be trained in situ, and a hundred distinct states are what a large network would require, while one device holds only those the gate can address.

A single device does the work of a circuit. An array of these transistors would compute a matrix product in the analogue domain, which is the operation that dominates the energy budget of an inference accelerator. A matrix product in the analogue domain costs one read per column. The digital equivalent costs a multiply and an accumulate for every element.

Uniformity is the obstacle. Twist angle, layer thickness and gate stack all vary from device to device, and an analogue array needs weights that are reproducible to a few per cent. Wafer-scale growth of twisted bilayers remains an unsolved problem. A wafer of twisted bilayers would need the angle controlled to a tenth of a degree. Transfer of exfoliated flakes is a laboratory method, and a manufacturing method does not exist yet, so the array is a promise and not a product until the process is solved.
