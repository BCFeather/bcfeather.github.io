---
slug: "a-silicon-vacancy-node-keeps-a-nuclear-spin-for-two-seconds-and-flags-its-own-errors"
title: "A silicon-vacancy node keeps a nuclear spin for two seconds and flags its own errors"
date: "2022-11-04T14:03:00+08:00"
categories: [technology]
description: "An electron spin and a silicon-29 nucleus in a diamond cavity form a two-qubit node that entangles with photons and detects errors in the nuclear gate."
---

A quantum repeater needs a node that can store a qubit, entangle it with a photon and do both fast enough that the link outruns decoherence. Each of those has been shown separately, and combining them in one device is where the difficulty sits. A repeater also needs the memory and the photon in one place, since storing in one device and emitting from another adds a conversion.

The node uses a silicon-vacancy centre in a diamond nanophotonic cavity, with the electron spin as the communication qubit and a strongly coupled silicon-29 nucleus as the memory. The nuclear spin holds its state for more than two seconds, a long time for a solid-state device. A nuclear spin is a good memory because it couples weakly to the environment, and the same weakness makes it hard to control.

Strain applied to the centre improved the optical interface enough that electron-photon entangling gates ran at temperatures up to 1.5 kelvin, and nucleus-photon gates up to 4.3 kelvin. Operating at those temperatures rather than at millikelvin removes a large part of the cryogenics. A gate that runs at 4 kelvin is a gate a closed-cycle cryostat can cool, and that hardware is what a rack-mounted node would use.

Error detection is built into the gate rather than added after it. The electron spin acts as a flag qubit, and a nuclear spin-photon gate that goes wrong announces itself, which is what a repeater needs to run a protocol without discarding every attempt. A flag qubit detects an error without revealing which one, and detection suffices when the protocol can retry rather than correct.

A flag is cheaper than a code, since it tells the protocol to retry rather than demanding enough qubits to correct. A node with one flag qubit and one memory qubit is a small node, and small nodes are what a first repeater would be assembled from. A retry protocol needs each attempt to be short, and a gate that flags fast keeps the retry rate affordable. A protocol that retries on a flag also tolerates a gate that succeeds half the time.

Two seconds of memory is not long in absolute terms, and it is long against the photonic rate, since a photon travels some 600,000 kilometres in that window. The ratio is what matters for a link, and the ratio here is favourable. A ratio of memory time to photon time is the figure of merit, and a link with a favourable ratio needs fewer nodes.

The platform is a candidate rather than a system, and the paper states the properties a repeater chain would need. A node that entangles, stores and flags errors in one package is the unit a network would be built from. A system would need many such nodes and a photonic interconnect, and the node is the unit the interconnect would link. A network assembled from units of this kind would need a supply of identical cavities, and fabrication is the next constraint.
