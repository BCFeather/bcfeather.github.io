---
slug: "shuttling-qubits-let-a-high-rate-ldpc-code-fit-a-two-row-array"
title: "Shuttling qubits let a high-rate LDPC code fit a two-row array"
date: "2026-12-12T13:55:00+08:00"
categories: [science]
description: "A mapping protocol places small quantum LDPC codes on conveyor-mode spin-qubit arrays of two or three rows, and a device-specific noise model shows that coherent correlated errors cost more logical fidelity than Pauli-twirled noise does."
---

Quantum low-density parity-check codes promise to cut the spacetime overhead of fault tolerance, and their weakness is that the checks they need are nonlocal, which is awkward on a planar array of spins. A preprint posted on 10 December takes the difficulty seriously and asks how small a code can be mapped onto a device with shuttling, using a noise model built from the device rather than from a generic circuit.

The hardware in question is a quantum dot array with conveyor-mode shuttling, in which spins are physically moved along a channel so that qubits which must interact can be brought together. The authors develop an optimisation protocol that maps stabiliser codes onto arrays of two or three rows of dots, and they test it on a 54-dot device, which is small enough that the mapping is a real constraint rather than a formality.

Codes of several families are placed, among them colour codes, surface codes and a quantum Reed-Muller code, along with two small bivariate bicycle codes. Circuit-level memory simulations then run under a noise model that captures both coherent errors and correlations in space and time, with dynamical decoupling sequences included and state preparation and measurement treated as stochastic Pauli faults.

The comparison between noise models is the result with the widest reach. Coherent, correlated errors produce higher logical failure rates than their Pauli-twirled counterparts for the codes tested, which means a threshold estimated from a twirled model is optimistic for this device. That is not a surprise in itself, and the value lies in the size of the gap and in the fact that it was measured for codes that someone might actually run.

What the paper does not claim is a threshold for the architecture. The device is modelled rather than operated, the codes are small, and the shuttling schedule is chosen by the mapping protocol rather than by the control electronics. Whether a two-row layout can be operated at the speed that shuttling implies is a question for an experiment, as is the survival of the noise correlations through dynamical decoupling. The paper's contribution is to give that experiment a target code and a warning about which noise assumption to distrust.
