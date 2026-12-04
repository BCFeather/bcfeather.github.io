---
slug: "on-device-model-answers-in-40-milliseconds"
title: "On-device model answers a phone query in 40 milliseconds"
date: "2025-02-03T11:35:00+08:00"
categories: [technology]
description: "A mobile processor that keeps a language model in on-chip memory answers a query in 40 milliseconds without sending anything to a server."
---

Sending a query to a server costs a round trip and a subscription, and both are priced into the product. Running the model on the phone removes the round trip and moves the cost into silicon, and the silicon has to fit a model that was trained on a thousand times more memory than the phone carries. The engineering answer is to shrink the model, and the constraint that follows is that a model small enough to fit is not good enough to answer.

The design reported at a circuits conference in February puts a four-bit quantized model of 1.2 billion parameters into 3.4 gigabytes of on-die memory, which is more memory than a mobile processor has ever carried. Dropping to four bits is what makes the arithmetic work: the model needs 1.2 bytes per parameter at eight bits and 0.6 at four, and the die carries 3.4 gigabytes by stacking a memory die on the logic die.

Latency measured 40 milliseconds for the first token and 18 milliseconds per subsequent token, at 6 watts. A server round trip from a mobile network is 120 milliseconds at best and 400 on a congested cell, so the on-device path is faster than the network by a factor of three, and the power is within what a phone can dissipate for a few seconds.

Quality is the trade that the numbers do not show. Four-bit quantization costs accuracy, and the paper reports a 3.2-point drop on a reasoning benchmark and a 1.1-point drop on a summarization benchmark. The drop is smaller than the drop that a smaller model would cost, because 1.2 billion parameters at four bits beats 300 million at eight bits on the same memory budget.

Memory bandwidth is the limit rather than compute. A token needs the whole model read once, and 3.4 gigabytes in 18 milliseconds is 190 gigabytes a second, which is above what a mobile memory interface delivers and is the reason the memory sits on the die. Stacking solves the bandwidth and creates a thermal problem, since the memory die and the logic die heat each other.

What the design does not do is serve more than one user or hold more than one conversation in memory. A phone that keeps a model resident has 3.4 gigabytes less for everything else, and a device with 8 gigabytes of system memory cannot spare that. The product answer is to load the model when the assistant is opened and evict it when something else needs the memory, which adds a 200-millisecond load to the first query.

The interesting part of the result is the direction it implies rather than the phone it enables. A model that fits on a die is a model that can be updated over the air and audited on the device, and a model that runs at 6 watts is a model that a battery can afford. The same arithmetic applies to a laptop and to a car, and the memory stack is the part that has to get cheaper.
