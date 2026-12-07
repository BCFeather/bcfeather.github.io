---
slug: "teleportation-carries-a-qubit-past-its-neighbour-to-a-third-node"
title: "Teleportation carries a qubit past its neighbour to a third node"
date: "2022-05-26T11:40:00+08:00"
categories: [technology]
description: "Three optically linked nodes of solid-state spin qubits shared remote entanglement, swapped it at the middle node and teleported arbitrary states with fidelity above the classical bound."
---

A quantum network needs to move states between nodes that cannot be connected directly, and the protocol for doing that is teleportation. It consumes entanglement that must already be shared, so a network of three nodes has to prepare two links and join them. A network that needs a direct link for every pair scales as the square of its nodes, and teleportation removes that requirement.

The experiment used three optically connected nodes built on solid-state spin qubits, each a defect in a solid that can store a state and emit a photon entangled with it. Remote entanglement was established on both links, swapped at the middle node, and stored in a memory qubit. A spin qubit in a solid is a stationary memory with an optical interface, the combination a repeater needs. Entanglement swapping joins two links into one, and the join is where the middle node's measurement matters.

With the teleporter prepared and heralded, arbitrary qubit states were teleported into the third node. Fidelity came out above the classical bound, which is the threshold that separates a quantum channel from a measurement-and-transmission imitation of one. Fidelity above the classical bound means the state was carried by entanglement rather than reconstructed from a measurement.

Three technical changes made that possible. The readout procedure was reworked to raise the fidelity of the joint measurement. The memory qubit was actively protected while entanglement was being generated, since the process that creates a link also disturbs the spin that must hold the result. And the heralding was tailored, so that the protocol knew when the entanglement was good enough to use. Reading out two spins jointly at high fidelity is a measurement problem, and a bad readout destroys the state it is trying to detect. Protection during generation means driving the memory qubit away from the noise the optical attempt injects.

Heralding is what makes a lossy network workable. A photon that is lost announces its absence, and the protocol can retry rather than teleport into a corrupt link. A memory qubit that dephases during entanglement generation stores nothing useful, which is why active protection was needed.

Limits are the rates and the distances. Solid-state nodes need cryogenics and optics on the same bench, and the success probability of a link falls with length, so the repetition rate of a continent-scale network is far below what a computer needs. Distance is the other limit, since an optical fibre loses photons exponentially and a link that fails often is a link that never heralds.

What the result establishes is a building block. Teleportation between non-neighbouring nodes is the primitive that multi-node protocols are composed from, and the fidelity above the classical bound is the property those protocols require. Multi-node protocols are the applications, and a repeater chain is the architecture a network of this kind would become. A repeater chain would need the protocol to run at a rate, and rate is the quantity this paper leaves to the next experiment.
