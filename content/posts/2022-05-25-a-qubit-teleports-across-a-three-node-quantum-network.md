---
slug: "a-qubit-teleports-across-a-three-node-quantum-network"
title: "A qubit teleports across a three-node quantum network"
date: "2022-05-25T15:36:00+08:00"
categories: [science]
description: "Entanglement swapping through a middle node carries a quantum state between two nodes that never shared a photon, with a herald that flags the successful events."
---

Quantum teleportation moves a state from one place to another without moving the particle that carries it. The protocol needs shared entanglement and a classical message, and the message tells the receiver how to correct the state. A network version of the protocol needs entanglement between nodes that are not neighbours. A network needs a way to move a state between nodes that cannot be connected directly, and swapping is the operation that provides it.

Authors built a three-node network in which adjacent nodes share entangled pairs. The middle node performs a Bell measurement on its two halves, and the measurement projects the outer nodes into an entangled state. That operation is entanglement swapping, and it is the step that extends a link by one hop. The middle node holds one half of each pair and performs the measurement on both halves at once, and the outcome is a classical bit pair.

Teleportation consumes the swapped link, the teleportation then uses the swapped link. Authors prepared a state at one outer node, performed a Bell measurement there, and sent the outcome to the other outer node as a classical message. The receiver applied a correction and recovered the state, and the fidelity exceeded the threshold that no quantum strategy can pass. The correction is a unitary that depends on two bits, and the receiver applies it without knowing what the state was.

A flag qubit in the middle node reports whether the swapping succeeded. Photon loss makes most attempts fail, and a protocol that cannot identify a failure cannot be used for a computation. The flag converts an unreliable link into a heralded one, and the heralding is what a network needs. The threshold is the fidelity that a classical channel cannot produce, and a value above it is the proof that the protocol is quantum.

Two numbers describe the experiment, the distance is modest and the rate is low. Authors report the fidelity and the success probability for each step, and both are limited by detector efficiency and by the memory lifetime of the nodes. An improved memory would allow the protocol to run over longer links without a repeater chain. The success probability is low because two photons have to arrive at the same detector at the same time, and the paper reports the rate per attempt.

Timing is the constraint of the protocol, the classical message has to arrive before the quantum state decoheres. In this experiment the message travels metres and the memory holds for long enough, and the margin is thin. A real network would need memories that hold for milliseconds over kilometres, and that gap is the engineering problem. A memory that decoheres before the message arrives destroys the state, and the margin in this experiment is measured rather than assumed.

A primitive is what the paper delivers, the paper is a demonstration of a primitive. A quantum internet needs teleportation, swapping, and a memory, and this work combines all three in one apparatus. Authors present it as a node for a future repeater, and they are explicit that the repetition rate has to rise by orders of magnitude. A repeater chain would place several of these nodes in series, and each hop would add its own loss and its own failure probability.
