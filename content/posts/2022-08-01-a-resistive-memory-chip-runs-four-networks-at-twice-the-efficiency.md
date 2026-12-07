---
slug: "a-resistive-memory-chip-runs-four-networks-at-twice-the-efficiency"
title: "A resistive-memory compute-in-memory chip runs image, speech and Bayesian models at software-comparable accuracy"
date: "2022-08-01T09:00:00+08:00"
categories: [technology]
description: "NeuRRAM stores four-bit weights in resistive memory and computes inside the array, reaching 99.0 per cent on MNIST and 85.7 per cent on CIFAR-10 at twice the energy efficiency of earlier chips."
---

Edge inference is limited by energy, and most of that energy goes into moving weights between a memory and an arithmetic unit. A chip that stores the weights where the multiplication happens removes the movement, which is the promise of compute-in-memory. Resistive memory is a natural fit because it is dense, analogue and non-volatile.

A resistive cell holds a conductance that can be programmed, and a crossbar array multiplies a voltage vector by that conductance matrix in one step. The analogue result then needs a converter, and the converter is where accuracy and energy meet. Efficiency, versatility and accuracy pull against each other, and the paper addresses them by co-optimising algorithms, architecture, circuits and devices together. A crossbar that multiplies in the analogue domain must then digitise, and the converter is the part that eats the gain.

The architecture reconfigures its cores for different models rather than baking one network into silicon. Weights are quantised to four bits, which is the precision that the analogue array can hold reliably. Inference reached 99.0 per cent on MNIST, 85.7 per cent on CIFAR-10, 84.7 per cent on a Google speech command task, and a 70 per cent reduction in error on a Bayesian image-recovery problem. A chip that runs a speech model and a Bayesian reconstruction is not specialised to one benchmark.

Energy efficiency is twice that of earlier resistive compute-in-memory chips across the bit precisions tested. A factor of two is the kind of gain that a new architecture delivers once, and the comparison is against the previous state of the art rather than against a digital accelerator. The chip also runs several model families, which is what a general-purpose part needs.

Accuracy is quoted against software models quantised to four bits, and that baseline is itself lossy. A four-bit network is a compromise that a data centre would not accept, and an edge device accepts it because the energy budget is tighter than the accuracy budget. The comparison is therefore fair and narrow at the same time. A four-bit quantisation is what a phone already accepts for its own models, which is why the baseline is reasonable.

Resistive memory has endurance limits, retention drift and device-to-device variability, and a chip that runs millions of inferences accumulates all three. Programming weights into analogue conductances is a calibration problem that repeats for every part. The paper reports a working chip, and the manufacturing question is about how many of them behave the same way. A part that varies by a few per cent in conductance needs a calibration step, and calibration costs energy and time.

The application is a camera or a sensor that must classify without a battery large enough for a digital pipeline. A chip that runs many models serves that market better than an accelerator built for one network. NeuRRAM is a demonstration that the three requirements can be met together, which is the claim the field has been waiting for. A part that serves many models also serves a market that changes its models every year.
