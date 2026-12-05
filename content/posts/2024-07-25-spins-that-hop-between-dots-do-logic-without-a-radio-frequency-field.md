---
slug: "spins-that-hop-between-dots-do-logic-without-a-radio-frequency-field"
title: "Spins that hop between dots do logic without a radio field"
date: "2024-07-25T12:40:00+08:00"
categories: [science]
description: "Engineering a site-dependent spin quantization axis let spins hop between quantum dots, and the hopping produced single-qubit gates with high fidelity using discrete signals instead of resonant drive."
---

A spin qubit is controlled with a resonant pulse, and the electronics that deliver the pulse are the obstacle to scaling. A paper in *Science* replaces the pulse with a hop. A spin qubit in silicon has a coherence time of milliseconds and a gate time of nanoseconds, and the ratio is what makes it attractive. An architecture with no microwave lines is an architecture that can be scaled to thousands of qubits on one chip. A quantum processor needs a thousand qubits and a thousand connections, and the wiring is the bottleneck that a hopping scheme removes. A demonstration at this fidelity with baseband control is a step towards a wiring-free architecture.

A spin in a quantum dot precesses around a quantization axis that is set by a local field, and a dot with a different axis rotates the spin as it arrives. A change of axis is a rotation, and a rotation is a gate. Microwave control needs a resonator per qubit or a multiplexed line, and either one adds heat to a millikelvin stage. A gate fidelity of 99 per cent is the threshold for error correction, and the demonstration is near it. A hopping gate is also a shuttling step, so the same hardware moves and rotates a spin, and one mechanism does two jobs.

Hopping between dots with different axes therefore implements a single-qubit gate, and the sequence of hops sets the angle. A discrete signal replaces a microwave tone. Hopping is driven by gate voltages, and a gate voltage is a baseband signal that a cryostat can deliver cheaply. The scheme builds on a decade of work on spin shuttling, and shuttling is the same physics with a different purpose.

Fidelities were high enough to be useful, and the errors are dominated by charge noise rather than by control. Control noise and charge noise have different fixes, so the distinction matters. The quantization axis is set by a micromagnet or by the orientation of a field, and a difference between adjacent dots is engineered.

Cross-talk between qubits is reduced because no oscillating field is radiated, and the heating that limits dense arrays is reduced with it. Density is the whole problem in a quantum processor. A hop that is adiabatic preserves the spin state while rotating it, and the adiabatic condition sets the gate time.

Two-qubit gates and readout still need their own schemes, and a processor needs all three. A single-qubit demonstration is one leg of a stool. Charge noise moves the energy levels, and a spin that is insensitive to charge by design is a spin with a longer memory.

The platform is silicon, and a silicon spin qubit is attractive because a fab can make it. A fab-compatible qubit is the industry's bet. The demonstration is at low temperature in a dilution refrigerator, and room temperature is not on the table.
