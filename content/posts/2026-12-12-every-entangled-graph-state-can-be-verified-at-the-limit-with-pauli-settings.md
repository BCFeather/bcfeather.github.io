---
slug: "every-entangled-graph-state-can-be-verified-at-the-limit-with-pauli-settings"
title: "Every entangled graph state can be verified at the limit with Pauli settings"
date: "2026-12-12T08:35:00+08:00"
categories: [science]
description: "Nonadaptive Pauli measurements reach the largest spectral gap any separable test can have for every entangled graph state, settling two conjectures and showing that the worst case for measurement settings is exponential."
---

Checking that a quantum device has prepared the state it claims is a measurement problem with two currencies, the number of copies consumed and the number of distinct measurement settings the apparatus has to be reconfigured for. The first is bounded by a spectral gap that cannot exceed two thirds for an entangled graph state under separable measurements, and a preprint posted on 10 December shows that the second can be brought to the same limit with nonadaptive Pauli measurements, for every entangled graph state.

Reaching the bound everywhere is a stronger statement than reaching it on average. For a graph state the natural test is a stabilizer measurement, and the question is how many settings a fixed set of Pauli measurements has to include before the worst state in the family is caught. The paper answers that with an explicit construction and proves that no separable test can do better, which settles two conjectures that had been open.

The cost in settings turns out to depend sharply on the graph. At the maximum gap, the minimum number of Pauli settings ranges from three for the easiest states to one plus a power of two that grows with the number of qubits for the hardest, and the extremes are attained by two familiar families, the self-dual Calderbank-Shor-Steane states on the nonisolated qubits and the Greenberger-Horne-Zeilinger states. For a typical graph state the count grows as the square root of n with a coefficient the authors compute.

A trade follows from that spread. Giving up a small fixed amount of gap reduces the worst case from exponential to linear, so a verifier can buy a practical protocol at the price of a test that is slightly weaker than optimal. The paper provides polynomial-time algorithms for constructing the settings, which is what turns the bound into something a laboratory could use.

The framework assumes separable measurements and no adaptivity, and both assumptions are doing work. Adaptive strategies are excluded by construction. The bound on the gap is a statement about the class of tests considered, so a protocol that entangles its measurements could in principle escape it. Within that class the result is tight, with a practical message that verifying a graph state costs copies rather than reconfigurations, which is the cheaper of the two resources on most hardware.
