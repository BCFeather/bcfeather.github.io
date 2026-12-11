---
slug: "flash-cells-run-a-seven-billion-parameter-model-on-four-watts"
title: "Flash cells run a seven-billion-parameter model on four watts"
date: "2026-11-24T19:50:00+08:00"
categories: [technology]
description: "Weights stored as threshold voltages in commercial cells remove the transfer that dominates inference energy, and the chip runs a seven-billion-parameter model at twelve tokens a second while giving up four tenths of a point of accuracy."
---

Inference on a large model spends most of its energy moving weights from memory to arithmetic, and moving them is avoidable if the multiplication happens where the weights already sit. Analogue in-memory computing has promised that saving for a decade, and the demonstration devices have generally used bespoke cells that no foundry makes at scale.

A chip described at a conference in Taipei on 24 November uses commercial charge-trap flash. Weights are written as threshold voltages across two cells per synapse, the array performs the multiply as a current summation on a bit line, and an on-die converter hands the result to a small digital core that handles attention and the non-linearities.

The headline numbers are a seven-billion-parameter model running at twelve tokens per second inside four watts, which is roughly the power of a bright domestic light bulb and an order of magnitude below what a comparable accelerator needs for the same throughput. Accuracy on a standard reasoning benchmark fell by 0.4 points against the same weights evaluated in floating point, the loss tracked the programming precision of the cells rather than the model, and a calibration pass after every thousand updates kept it from drifting.

Programming is the cost that the energy figure hides. Writing a weight precisely takes repeated incremental pulses and verification, it consumes far more energy than reading, and it is slow enough that the model has to be loaded once and left alone. That suits a deployed model and rules out training, and it also means a model update is a manufacturing step rather than a download.

Retention and endurance then set the lifetime. The paper reports a ten-year retention projection at 85 °C from accelerated tests, with an endurance of about ten thousand write cycles per cell, which is generous for weights written once and thin for anything that adapts. Precision also drifts with temperature, and the calibration scheme assumes the die stays within the range the package was characterised for.

The comparison that matters is with the memory-bound digital design rather than with a data-centre accelerator. A phone running a comparable model does it by keeping weights in low-power dynamic memory and accepting the transfer, and its energy per token is perhaps three times higher than this chip's. Three times is a real gain and not the hundredfold that the analogue literature sometimes implies, because the digital core, the converters and the attention layers now dominate.

Commercial adoption depends on the flash supply more than on the energy figure. Using a commercial cell means a foundry can make the arrays without a new process, and it also means the design inherits the cell's variability and its roadmap. The interesting question for the next two years is whether a memory maker adopts the architecture as a product line or whether it stays a laboratory result with an impressive number attached.