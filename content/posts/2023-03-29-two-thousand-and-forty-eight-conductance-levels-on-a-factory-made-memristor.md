---
slug: "two-thousand-and-forty-eight-conductance-levels-on-a-factory-made-memristor"
title: "Two thousand and forty-eight conductance levels on a factory-made memristor"
date: "2023-03-29T09:40:00+08:00"
categories: [science]
description: "Arrays of 256 by 256 memristors integrated on CMOS in a commercial foundry were programmed to 2,048 distinguishable conductance levels after the physics that had limited precision was identified and avoided."
---

A memristor stores a weight as a resistance, and a network that downloads weights needs enough levels to hold them accurately. A paper in *Nature* reaches two thousand and forty eight. Edge inference is the commercial motive, and a phone or a sensor cannot afford a data centre. Conductance range ran from fifty to four thousand one hundred and forty four microsiemens, and a wide range is what a full weight scale requires. Variation between devices on one wafer is the next metric, and uniformity across a wafer is what a compiler would assume.

Arrays of 256 by 256 devices were integrated monolithically on CMOS circuits, and integration is what separates a chip from a laboratory demonstration. Weights trained in the cloud would be written once and read many times, and write once is an easier problem than train in place. Two microsiemens between neighbours is the spacing, and spacing sets the effective bit depth. A memristor that holds a level for years is a non volatile memory, and non volatility is what makes the weight persist without refresh.

Fabrication happened in a commercial foundry on eight inch wafers, and a foundry process is the test of whether a device can be manufactured. Analogue computing multiplies by reading a current, and a resistance is a multiplier that costs almost no energy. Filament based switching is stochastic, and stochasticity is the physical reason levels blur together. Thermal drift after programming is a known issue, and a read scheme can compensate for it.

The physics that had capped the number of usable levels was identified, and naming a mechanism is what allows a protocol to be designed around it. Random telegraph noise was the large amplitude obstacle, and denoising in the read protocol removed it from the measurement. Oxide stacks of platinum and tantalum were imaged at high resolution, and imaging connects the electrical behaviour to the material. Neuromorphic hardware competes with digital accelerators, and the comparison ends up being about energy per operation.

Electrical operation protocols then avoided the limitation, and a protocol is a manufacturable answer where a new material would be a slow one. A 6 bit on-chip circuit programmed each 32 by 32 block into one of 64 levels, and a coarse on-chip pass followed by fine off-chip tuning is a practical division of labour. Training on chip needs many levels because gradients are small, and small updates are where analogue devices usually fail. The paper does not report full network accuracy, and accuracy on a benchmark is the number a customer asks for.

Every device in an array had already survived more than a million switching cycles, and endurance is what a deployed weight store needs. Precision per device was raised off chip, and off chip driving circuitry is where the cost sits. Scientific computing uses analogue arrays for linear algebra, and a wider range of levels widens the class of problems. Two thousand levels is far more than a neural network strictly needs, and the surplus buys margin against drift.

Readings landed within one microsiemens of the target at the read voltage, and a tolerance of that size is what makes the levels distinguishable.
