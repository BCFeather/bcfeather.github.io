---
slug: "a-128-by-128-array-multiplies-in-place"
title: "A 128-by-128 array multiplies in place at eight bits"
date: "2025-02-12T11:08:00+08:00"
categories: [technology]
description: "A 128-by-128 resistive array multiplies inside the memory and reaches 8.3 trillion eight-bit operations per watt, which is four times what a digital accelerator manages."
---

Arithmetic costs less than the trip to fetch the numbers, and the ratio is about 200 to one at the scale of a modern processor. Moving the multiply into the array removes the trip, and the obstacle is that a memory cell is built to hold a value rather than to compute with one. An analogue array can multiply by summing currents, and the sum is noisy enough that the noise becomes the design problem. A cell that holds a value and a cell that computes with one are the same cell, and the difference lies in how the periphery reads it.

The array reported in *Nature Electronics* holds 128 by 128 cells of a resistive material and performs the multiply as a current sum along a column. Each cell's conductance is measured before a computation and the result is corrected in the periphery, which is the contribution that makes the noise manageable rather than fatal. Calibration runs before each layer and not before each operation, which is what keeps the overhead to a tenth of the runtime.

Throughput reaches 40 trillion operations per second at 4.8 watts, which is 8.3 trillion per watt, and a digital accelerator of the same generation reaches about 2 trillion per watt. The comparison holds at eight-bit precision and degrades as precision rises, because an analogue sum cannot hold sixteen bits steadily. Precision is the currency of the comparison, and a figure quoted without one cannot be checked.

Accuracy at eight bits is 99.1 per cent on an image classification benchmark against 99.4 for the same network on a digital unit. The gap is small enough for inference and too large for training, since training needs a gradient that an analogue array cannot hold across a step.

Drift is the second problem, and the paper quantifies it. A cell's conductance moves by 3 per cent over 10,000 writes, and the calibration absorbs the movement at a cost of 12 per cent of throughput. Calibration therefore belongs to the pipeline and not to a startup routine.

What the paper does not test is a larger array. A 128-by-128 block with 99.9 per cent of cells working is usable, and a 1,024-by-1,024 block at the same defect density is not, so the scaling question stays open. The hybrid that the authors propose, with some layers in memory and some in digital logic, is the version a compiler could schedule, and it is the version a product would ship. A compiler that partitions a network into layers decides the precision of each layer, and that decision is where the architecture earns its place.

Power is the other half of the comparison, and the figure the paper quotes is a system number and not an array number. The 4.8 watts includes the analogue-to-digital converters and the calibration pass, which are periphery that the array cannot do without. Removing the bus saves energy and adding converters spends it, and the ratio of the two is what the fourfold advantage measures. A design that moved the converters off the array would look better on paper and would pay the bus cost the array exists to avoid.
