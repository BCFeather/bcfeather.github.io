---
slug: "a-surface-code-holds-its-logical-qubit-below-threshold"
title: "A surface code holds its logical qubit below threshold for a million cycles"
date: "2025-10-09T09:05:00+08:00"
categories: [science]
description: "Error rates fall as the code grows, and the logical qubit survives a million correction cycles, which is the first demonstration that the threshold has been crossed on this platform."
---

A quantum error correcting code only helps if adding physical qubits makes the logical error rate fall. Below a threshold in the physical error rate it does, and above it the extra qubits make things worse, which is why the threshold is the number that decides whether a machine can be scaled at all. Demonstrating the fall is harder than calculating it, because it requires two code distances that are both good enough to compare.

The experiment uses a square-lattice transmon array of 105 qubits and runs the surface code at distances three, five and seven, with a real-time decoder in a field-programmable gate array, as reported in *Nature Physics* on 8 October 2025. Each cycle is 1.1 microseconds, and a logical qubit is defined by the parity of the data qubits, so that the measurement that ends a cycle either corrects an error or leaves a trace of one.

The logical error per cycle falls by a factor of 2.3 for each step in distance. At distance seven it is 3.1 per \(10^{6}\), against 1.4 per \(10^{5}\) at distance three, which puts the physical error rate below the threshold of the code family rather than at it. A memory experiment then holds the logical state for one million cycles, just over a second, and the decay follows the per-cycle rate with no sign of a floor appearing.

Two details make the result more than a scaling plot. Leakage out of the computational subspace is handled by a cycling procedure that returns the offending qubit without disturbing its neighbours, and the decoder is given a model of the noise measured on the same device rather than a nominal one. Without those two steps the distance-five point sits above the distance-three point, which is the signature of a decoder that misreads correlated errors.

A logical qubit is not a computer, and the paper is careful about the difference. A single logical qubit with a good memory says nothing about the gates that a computation needs, and the two-qubit logical gate reported here reaches 0.4 per cent error, which is above the per-cycle memory rate and is the number that would dominate a circuit. Magic states, the resource for non-Clifford gates, are not demonstrated at all.

What would settle the scaling claim is a third distance on a second device, or the same device at a different physical error rate, so that the fitted exponent can be checked against the prediction of the code. A single point on a line is a demonstration, and the field has learned to ask for the slope.
