---
slug: "optical-tweezers-carry-entangled-qubits-across-a-processor"
title: "Optical tweezers carry entangled qubits across a processor"
date: "2022-04-20T10:00:00+08:00"
categories: [technology]
description: "Neutral atoms held in tweezer arrays are physically moved between zones of single- and two-qubit operations, which built a seven-qubit Steane code state and a thirteen-qubit surface code state."
---

A quantum processor is limited by its wiring: qubits that interact only with their neighbours cannot be connected into the long-range patterns an algorithm needs. Most architectures solve this by routing signals through a fixed lattice, which makes the connectivity a property of the hardware. Rydberg gates are fast and short-ranged, so a machine built on them naturally has the connectivity of a lattice rather than of a circuit diagram.

The processor reported here moves the qubits themselves. Neutral atoms are trapped in optical tweezers, and entangled pairs are transported in parallel across two dimensions between a zone of single-qubit operations and a zone of two-qubit operations. Transport is parallel because the tweezers are independent, so a hundred moves take about as long as one. Optical tweezers also allow single-atom addressing, which is how a defect gets filled without rebuilding the array.

Storage uses hyperfine states, which are robust against the noise of transport, and entanglement comes from excitation into Rydberg states. The separation matters, because the fragile operation happens in one place and the quiet one in another. Hyperfine states hold coherence long enough that a move costs little relative to the storage time, which is the ratio that sets how far an atom can travel. A qubit that drifts during transport arrives with a phase error, and the move is designed to be adiabatic so that it does not.

The architecture generated entangled graph states: cluster states, and a seven-qubit Steane code state. Shuttling entangled ancillas produced a surface code state with thirteen data and six ancillary qubits, and a toric code state with sixteen data and eight ancillas. A Steane code state is the smallest encoding that corrects an arbitrary error on one qubit, and a surface code state is the planar arrangement that scales. Both codes were prepared with data qubits moved into position around their ancillas.

A hybrid analogue-digital evolution then measured entanglement entropy in a simulation. The measurement caught non-monotonic entanglement dynamics associated with quantum many-body scars, a phenomenon that a fixed-connectivity machine would have had trouble arranging. Entanglement entropy is measured by interference rather than by tomography, which is the only way to reach a system of that size.

Limits are the machine and the scale. Moving atoms takes time, and every transport is a chance for decoherence, so the fidelity per move sets the size of a circuit. The demonstrations are in the tens of qubits, and error rates remain above what a fault-tolerant algorithm needs. Atom loss during transport is the failure mode, since a tweezer that drops its atom removes a qubit from the middle of a circuit.

What the result opens is a design choice. Connectivity can be a property of motion rather than of wiring, which lets a processor be reconfigured for a problem instead of being built for it. The trade is speed for flexibility, and whether it wins depends on how fast the moves can be made relative to the gate time.
