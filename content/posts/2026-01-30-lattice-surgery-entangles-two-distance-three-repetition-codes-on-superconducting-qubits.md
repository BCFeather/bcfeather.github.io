---
slug: "lattice-surgery-entangles-two-distance-three-repetition-codes-on-superconducting-qubits"
title: "Lattice surgery entangles two distance-three repetition codes on superconducting qubits"
date: "2026-01-30T11:10:00+08:00"
categories: [science]
description: "Lattice surgery between two distance-three repetition-code qubits, made by splitting one surface-code qubit, improves a decoded two-qubit observable over an unencoded circuit, *Nature Physics* reports."
---

A quantum computer large enough to run useful algorithms needs logical qubits whose errors are suppressed below the physical rate. State preservation of a single logical qubit has been demonstrated on several platforms, which shows that a code can hold a memory. Algorithms need more: logical qubits have to be entangled, and gates have to act between them inside the code. The physical error rate has to sit below a threshold for any of this to work, and superconducting chips crossed that line for memories before they crossed it for gates.

Lattice surgery is the standard way to do that on a planar chip, because it merges and splits patches of physical qubits instead of moving them. The authors split a single distance-three surface-code qubit into two repetition-code qubits and ran a merge and split sequence between them. The circuit was designed to be fault-tolerant for bit-flip errors, and the decoded two-qubit observable was compared with a similar circuit that carried no encoding. The paper appeared in *Nature Physics* on 30 January. Splitting one qubit into two is the cheapest way to produce two patches that share a boundary, which is what surgery requires.

The decoded logical two-qubit observable improves on the unencoded circuit. Two distance-three repetition codes were used, and the improvement is the evidence that the encoded operation is doing better than the physical one it replaces. The construction supplies the functional building blocks that lattice surgery needs on larger-distance codes. The observable is a parity of measured outcomes, so the improvement becomes visible only after decoding, and that step is part of the result.

A repetition code detects bit flips and ignores phase errors, so the experiment isolates one half of the problem and shows that the machinery works for that half. The comparison with an unencoded circuit is the right control, since both run the same gate sequence and differ only in whether the code is present. Fault tolerance for bit flips means the circuit is built so that a single physical fault cannot corrupt the logical observable. A repetition code is a strip of qubits, and a strip can be split and rejoined without a two-dimensional layout.

Distance three corrects one error, and a code that only handles bit flips is not a full quantum memory. Phase errors in the repetition code go uncorrected, and the experiment does not show a capability that a surface code at the same distance would have. Scaling to larger distance changes both the circuit and the decoding, and the paper demonstrates the blocks rather than the scaling. Thresholds for gates are higher than for memories, because a gate involves several rounds of measurement and each round adds error.

The next step is the same surgery on two surface-code patches at distance five, where both kinds of error are protected. Logical algorithms also need magic states, and a lattice-surgery entangling gate is one input to that pipeline rather than the whole of it. Superconducting chips with a few hundred qubits are the platform where these blocks would be assembled into a processor. Demonstrating the blocks is the standard division of labour in the field, and the paper is explicit that it demonstrates blocks.
