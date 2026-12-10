---
slug: "six-spin-qubits-in-silicon-are-controlled-one-at-a-time"
title: "Six spin qubits in silicon are controlled one at a time"
date: "2022-09-28T09:03:00+08:00"
categories: [science]
description: "A six-qubit processor built from electron spins in silicon quantum dots reaches fidelities for state preparation, single-qubit and two-qubit gates and readout at the same time, with a compiler and background calibration behind it."
---

A quantum computer needs many qubits and it needs each operation to be accurate, and the two requirements pull against each other. Spin qubits in silicon are small and they hold their state for a long time. Demonstrations have reached four qubits. The new device has six, and the authors report fidelities for every operation the processor needs. The combination is the point of the paper.

The qubits are electron spins in quantum dots defined by gates on a silicon device. Control comes from microwave bursts and from voltage pulses on neighbouring gates. A pulse that addresses one spin also disturbs its neighbours a little, and that leakage is what limits fidelity as the array grows. The authors engineer the Hamiltonian so that the disturbance stays small. Careful calibration of each pulse is the rest of the work.

State preparation uses a measurement and a feedback step, and the measurement is quantum non-demolition, which means that it reveals the state without destroying it. Feedback then corrects the state in real time. A prepared state with high fidelity is a precondition for any algorithm. The authors report the number for all six qubits at once. Preparing six qubits is harder than preparing one, and the paper treats it as a separate result. The reported number is the product of the readout fidelity and the preparation fidelity, and the paper gives both.

Two-qubit gates are the operation that entangles, and they are the ones that a processor has to get right. The authors use the exchange interaction between neighbouring dots and they report fidelities above the threshold that error correction would need. Single-qubit gates are better still. Readout closes the set. A processor that can do all three at once is what universal control means.

Programming is the engineering problem, since six qubits with individual calibration is already too complex for hand-written sequences. The authors build a layer of abstraction in which a circuit is described and the compiler produces the pulses. Background calibration runs between experiments and keeps the device on target. A device that drifts would lose its fidelity within hours. Automation is what keeps it usable.

The limits are visible at this size, and the authors describe them. Crosstalk grows with the number of qubits, and the wiring that reaches each dot occupies space that the next gate needs. Silicon offers a path to denser integration because the fabrication is the same as for a transistor. Scaling to a hundred qubits is the target that the field has set. The paper is a step and not the destination.

What the result enables is the testing of protocols that need more than a few qubits, such as a small error-correcting code or a state that cannot be simulated on a laptop. A six-qubit register is enough for both. The authors present the processor as a platform for those experiments. The fidelities they report are the number that decides which protocols are within reach.

