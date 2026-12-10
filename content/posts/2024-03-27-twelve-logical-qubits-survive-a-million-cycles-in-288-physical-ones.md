---
slug: "twelve-logical-qubits-survive-a-million-cycles-in-288-physical-ones"
title: "Twelve logical qubits survive a million cycles in 288 physical ones"
date: "2024-03-27T09:03:00+08:00"
categories: [technology]
description: "A family of low-density parity-check codes reached a 0.7 per cent error threshold under circuit noise, matching the surface code, and held twelve logical qubits for nearly a million cycles with 288 physical qubits instead of 3,000."
---

A quantum computer fails because its qubits fail, and error correction is the scheme that turns many bad qubits into a few good ones. The surface code has been the standard for twenty years, and its cost is the reason a useful machine needs millions of physical qubits. A code with a similar threshold and a lower overhead changes that arithmetic. A logical qubit is one whose error rate is low enough to be useful, and the ratio of physical to logical is the price of that usefulness.

A paper in *Nature* on 27 March presents an end-to-end protocol built on quantum low-density parity-check codes. The scheme reaches an error threshold of 0.7 per cent under the standard circuit-based noise model, which is on par with the surface code under the same assumptions. Low-density parity-check codes come from classical coding theory, where they are standard in hard drives and wireless links.

Threshold parity is the first requirement, because a code that tolerates less noise is a code that demands better hardware. The second requirement is overhead, and here the gap is wide. Twelve logical qubits were preserved for nearly one million syndrome cycles using 288 physical qubits at a physical error rate of 0.1 per cent, where the surface code would need close to 3,000. Overhead decides whether a machine with a hundred thousand qubits can do anything, since the surface code would spend them on a handful of logical ones.

Measuring the syndrome takes a circuit of depth eight, one ancillary qubit per code qubit, and a connectivity graph of degree six built from two edge-disjoint planar subgraphs. That structure is what makes the code buildable on a chip with nearest-neighbour couplings and a modest amount of routing. Degree six is a constraint a superconducting chip can meet with a small amount of crossover routing.

Syndrome extraction is where a low-density code usually fails, since a parity check that involves many qubits needs many gates and every gate adds an error. The authors design a schedule in which each check is measured with a small number of layers, and the depth is what keeps the effective error rate below threshold. Each check is a parity measurement, and measuring many at once is what keeps the cycle short.

What the paper reports is a memory experiment rather than a computation. Protecting stored information is the first milestone, and logical gates on these codes are a separate problem with its own literature. A memory that lasts a million cycles is the foundation, not the building. A logical gate on these codes needs a different construction, and that literature is younger than the surface code literature.

Noise assumptions are what to watch. A circuit-level model with depolarizing errors is a reasonable abstraction and a real device has leakage, crosstalk and drift. The claim is that the overhead advantage survives a realistic model, and the hardware that would test it is the next paper. Leakage into a third level is the error a depolarizing model ignores and a transmon produces routinely.
