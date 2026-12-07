---
slug: "two-ion-traps-two-metres-apart-run-grovers-search-as-one-machine"
title: "Two ion traps two metres apart run Grover's search as one computer"
date: "2025-02-06T10:30:00+08:00"
categories: [technology]
description: "Heralded entanglement between network qubits lets one module teleport a controlled-Z gate into another at 86 per cent fidelity, and the pair then execute a distributed Grover search at a 71 per cent success rate."
---

Quantum computers grow by adding qubits, and every architecture loses fidelity as the register expands. One way around that limit is to build small modules that work well and connect them, so that a computation spans several machines linked by a photonic channel. The idea is old; the obstacle has been the gate that moves information between modules. A gate that works only sometimes is not a gate, because a computation needs thousands of them and their failures compound.

A demonstration in *Nature* on 5 February connects two trapped-ion modules separated by about two metres. Each module holds dedicated network qubits, used only for communication, and circuit qubits, used for the computation. Entanglement is generated between the network qubits and announced by a herald, and the announcement is what makes the following step reliable. A herald turns a probabilistic process into a repeatable one: attempt, fail, attempt again, and proceed only when told that entanglement exists.

With that entanglement in place the team teleports a controlled-Z gate between circuit qubits in different modules, reaching 86 per cent fidelity. Teleportation here is not a metaphor: the gate is applied by consuming entanglement and sending two classical bits, so the operation exists in the second module before any qubit has travelled between them. What crosses the link is information about the operation, carried by two classical bits and by the entanglement consumed to encode them.

The pair then runs Grover's search across both modules, the first implementation of a distributed quantum algorithm that needs several non-local two-qubit gates, and records a 71 per cent success rate. Distributed iSWAP and SWAP circuits compiled from two and three teleportations show that arbitrary two-qubit operations can be placed across the link, which is the property a compiler would need. Without that generality a link could run one circuit that happened to fit, and a distributed machine would remain a demonstration rather than a computer.

Determinism is the engineering achievement rather than the physics. Entanglement generation succeeds probabilistically, and a herald reports each success, so the protocol can repeat until it succeeds and the teleported gate behaves as a deterministic operation with a known cost in attempts. That cost, not the fidelity alone, sets the clock speed of a modular machine.

The limits are distance and rate. Two metres inside one laboratory is not a network, fidelities of 86 per cent sit below what error correction demands, and trapped ions are slow compared with superconducting circuits. Whether the same link can span a building without losing heralded entanglement to fibre loss is the next measurement, and it decides whether modular design becomes a route or a curiosity. Fibre loss grows with distance, and a link that needs several attempts per gate cannot afford many failures across a building.

What the result changes is the argument about scale. Photons interface with ions, neutral atoms and superconducting circuits alike, so a link demonstrated on one platform gives the others a design to copy. If modules can be added without rebuilding the whole register, the size of a quantum computer becomes a question of how many rooms it occupies. That is a claim about architecture, and architectures are judged after the machines that use them have been built.
