---
slug: "a-distance-seven-surface-code-fell-below-threshold-and-outlived-its-qubits"
title: "A distance-seven surface code fell below threshold and outlived its qubits"
date: "2024-12-09T09:00:00+08:00"
categories: [technology]
description: "On Google's Willow processor a 101-qubit logical memory cut its error rate by a factor of 2.14 per distance step and lived 2.4 times longer than its best physical qubit."
---

Quantum error correction has been demonstrated for years and has never paid for itself. Adding qubits to a code suppresses the logical error rate only if the physical error rate sits below a threshold, and devices have hovered near or above it, so a larger code was a more accurate calculation of a worse answer. Surface codes are the leading design because they need only nearest-neighbour couplings and tolerate a relatively high physical error rate, which is what superconducting hardware provides.

A paper in *Nature* on 9 December reports two surface code memories on Google's Willow processor operating below that threshold. A distance-5 code and a distance-7 code of 101 qubits were run with a real-time decoder, which is the configuration that a computer would actually need. A distance-seven code is a lattice of 101 qubits, and the pattern of parity checks it measures detects and locates errors without disturbing the encoded state.

The larger code suppressed its logical error rate by a factor of 2.14 for every increase of two in distance, reaching 0.143 per cent error per cycle. Extrapolating a factor of two per step is the arithmetic that makes fault tolerance plausible, since each additional layer of qubits buys an order of magnitude. The factor holds across both codes, so the suppression is exponential rather than a one-off improvement between two samples.

The memory also passed breakeven, living 2.4 times longer than the best physical qubit in the device. That comparison is the practical test: a logical qubit that dies sooner than the hardware it is built from has bought nothing, and one that outlives it has bought time for computation. Breakeven is measured against the best physical qubit rather than the average, which is the harder comparison and the one that matters.

Real-time decoding held up over a million cycles at distance 5, with an average decoder latency of 63 microseconds against a cycle time of 1.1 microseconds. Decoding in the time budget is what separates a memory experiment from a processor, since a decoder that runs after the fact cannot correct anything. The decoder is a neural network trained on simulated syndromes, and the latency figure is the evidence that it can run inside the cycle it is correcting.

Repetition codes up to distance 29 exposed the next limit. Logical performance there was set by rare correlated error events, roughly one per hour or once in three billion cycles, which means the dominant threat is no longer independent noise. Correlated events are the residue of leakage and of cosmic ray impacts, and a code that assumes independence will always be limited by them.

Scaling is the caveat. A hundred qubits is not a machine that runs Shor's algorithm, and the paper's claim is about device performance that would meet the requirements if it scaled, which is a conditional statement about engineering rather than a demonstration of a useful quantum computer. Two further orders of magnitude in physical error rate would be needed for the thousands of logical qubits a cryptographic calculation requires.
