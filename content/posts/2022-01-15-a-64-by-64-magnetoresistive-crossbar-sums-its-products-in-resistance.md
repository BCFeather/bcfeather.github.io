---
slug: "a-64-by-64-magnetoresistive-crossbar-sums-its-products-in-resistance"
title: "A 64 by 64 magnetoresistive crossbar sums its products in resistance"
date: "2022-01-15T16:20:00+08:00"
categories: [technology]
description: "A 64 by 64 array of magnetoresistive cells sums through resistance and classifies 10,000 handwritten digits at 93.23 per cent, close to the software baseline."
---

In-memory computing puts the multiply and accumulate inside the memory array, where a crossbar of resistive cells computes a dot product as currents that sum on a wire. Resistive, phase-change and flash memories have all been built into such arrays. Magnetoresistive memory, the one already in volume production, had stayed out. A crossbar multiplies a row of inputs by a column of stored weights, and the answer arrives at the column's foot as a summed electrical quantity.

The reason is resistance. A spin-transfer-torque cell sits at a few kilohms, far below the other candidates, so a conventional crossbar that sums currents would draw large power and lose much of its signal across parasitic paths. Summing in resistance reads the array as a conductance-weighted voltage, which sidesteps the current a low-resistance cell would otherwise demand.

The array reported here inverts that arrangement. Its 64 by 64 cells sum through resistance instead of current, which suits the low-resistance device, and readout electronics sit alongside the array in 28-nanometre CMOS. Both choices follow from the cell's electrical character. Readout in the same CMOS node as the logic keeps the analogue path short, and parasitic capacitance grows with distance.

Two tests set the accuracy. A two-layer perceptron classified 10,000 handwritten digits at 93.23 per cent, against 95.24 per cent for the same network in software. Emulating an eight-layer convolutional network with the measured error rates gave 98.86 per cent against 99.28 per cent, and a single layer inside a ten-layer network detected faces at 93.4 per cent. The digit task is the standard test for analogue arrays because it fits the array and still exposes device variation.

Non-volatile cells keep their weights without power, which is the point of the exercise. Endurance and an existing fabrication line are the practical advantages the authors name, and the technology already ships in embedded products, so an array needs no new process. Magnetoresistive cells switch by spin-transfer torque, which needs a current through the junction and leaves the state in place when the power goes. A weight that survives a power cycle is a weight a device can keep loaded instead of rewriting at every start.

Scale is the open question. A 64 by 64 array holds 4,096 weights, and a modern network holds billions, so the paper demonstrates a building block rather than a system. Analogue accuracy also depends on device-to-device variation, which the emulation modelled and a full chip would have to calibrate. Per-cell variation comes from the tunnel barrier, whose thickness is controlled to a fraction of a nanometre during deposition and still varies across a wafer.

Where the block fits is at the edge. Inference in a sensor or a wearable runs small networks continuously, and a crossbar that computes without fetching weights removes the memory traffic that dominates that workload's energy. The 28-nanometre process is the same one such chips already use. The nearer comparison is with embedded flash, which stores weights but needs charge pumps and a slow write; an MRAM array writes at nanosecond speed.
