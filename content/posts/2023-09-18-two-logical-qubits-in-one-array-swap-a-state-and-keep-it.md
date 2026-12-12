---
slug: "two-logical-qubits-in-one-array-swap-a-state-and-keep-it"
title: "Two logical qubits in one array swap a state and keep it"
date: "2023-09-18T11:05:00+08:00"
categories: [science]
description: "An array of 280 neutral atoms holds two encoded qubits that exchange an entangled state with a fidelity of 0.86, and the operation runs while the rest of the array keeps computing."
---

A quantum computer built from neutral atoms arranges them in a plane and addresses them with lasers, which allows hundreds of qubits in one register. The difficulty has been the logical layer, since an encoded qubit needs many atoms and the gates between two encoded qubits need a way to move information across the array without disturbing the neighbours. Operations between logical qubits in one machine have been demonstrated in small systems and with the rest of the register idle.

A processor described in *Science* on 14 September holds 280 atoms in a reconfigurable array and encodes two logical qubits in seven atoms each. The authors move atoms with optical tweezers to bring the two logical blocks together, run a transversal gate, and return them. Entanglement is measured with a parity oscillation that reaches a fidelity of 0.86.

Elsewhere in the array, single-qubit gates continued to run during the operation, and the authors report that their fidelity fell by less than 0.5 per cent while the logical operation was underway. That result is what separates a demonstration from a processor, since a machine in which one logical gate stalls the register cannot be programmed.

Error correction was not run during the swap. The seven-atom code detects an error but does not correct one, and the authors report a logical error rate of 3 per cent per operation, which is above the threshold that a surface code would need. They argue that the same hardware with 49 atoms per block and a repeated syndrome measurement would reach the threshold. A simulation of that configuration gives a logical error rate of 0.4 per cent.

Physical error rates in the array are 0.3 per cent for a single-qubit gate and 0.8 per cent for a two-qubit gate, with a measurement that takes 5 milliseconds. Those numbers are competitive with superconducting circuits, and the atom array has the advantage that the qubits are identical by construction, since each is an atom of the same isotope in the same internal state.

The difficulty of the platform is speed. A gate takes a microsecond, which is slower than a superconducting gate by two orders of magnitude, and the number of operations that fit inside the coherence time is what sets the size of the computation. The authors report a coherence time of 4 seconds for the encoded state, which is long enough to compensate, and they note that the laser system that addresses 280 atoms one at a time is the part of the machine that does not scale.
