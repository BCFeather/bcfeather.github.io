---
slug: "germanium-hole-spin-qubits-reach-long-coherence-above-one-kelvin"
title: "Germanium hole spin qubits reach long coherence above one kelvin"
date: "2024-05-18T09:50:00+08:00"
categories: [science]
description: "A heavy-hole qubit in germanium shows a dephasing time of 17.6 microseconds and gate fidelities above 99 per cent at temperatures above one kelvin, with charge noise identified as the limiting source, as reported in *Nature Materials*."
---

Hole spins in germanium are attractive for quantum information because valence-band states couple strongly to electric fields, enabling fast and scalable control, but the mechanisms behind qubit driving and decoherence have remained partly obscure. A study in *Nature Materials* on 17 May 2024 characterizes a heavy-hole qubit and identifies the noise source that ultimately limits coherence, combining device measurements with a model of the anisotropic response.

Strong anisotropy in the heavy-hole \(g\)-tensor emerged from the measurement. Electric modulation of the \(g\)-tensor explains both how the qubit is driven and how it loses phase coherence, and the measurements confirm the predicted Ising-type hyperfine interaction between the hole spin and nuclear spins in the host lattice.

Operating the qubit at low magnetic field, the authors measured a dephasing time \(T_2^*\) of \(17.6\ \text{μs}\) while maintaining single-qubit gate fidelities well above 99 per cent even at temperatures above \(1\) K. The combination of long coherence and high fidelity at an elevated temperature matters for scalability, because higher operating temperatures relax the demanding cooling requirements of spin qubits and may simplify integration with control electronics.

Coherence is ultimately limited by \(1/f\) charge noise, where \(f\) denotes frequency, rather than by the hyperfine interaction alone. The anisotropic response of the \(g\)-tensor to electric fields means that local electric fluctuations couple differently depending on the field orientation, and the authors map that dependence to locate a favourable operating point at which the qubit is less sensitive to charge fluctuations.

The work clarifies the driving and decoherence mechanisms that have held back germanium hole qubits. It shows that the same electric-field coupling that enables fast gates also makes the qubit sensitive to charge noise, so device geometry, electrostatic confinement and noise filtering all become design variables rather than secondary details.

The result concerns a single qubit, and arrays of coupled holes will introduce crosstalk, variability and additional noise channels not present in the measured device. The \(1/f\) charge-noise limit may be reduced through improved materials and interface quality, but that remains to be demonstrated at scale. Further measurements on multi-qubit arrays, with randomized benchmarking and two-qubit gates, would establish whether the sweet-spot operation transfers to the dense architectures needed for practical quantum processors. Scaling changes the noise problem qualitatively. Dense arrays bring gates and sensors within tens of nanometres of one another, and the same electric-field sensitivity that permits fast driving makes each qubit respond to its neighbours' control pulses.

Isotopically enriched germanium reduces nuclear-spin noise, but charge traps at the semiconductor-oxide interface remain the dominant source in most reported devices, and their density depends on growth and annealing rather than on lithography alone. Whether the sweet spot survives process variation across a wafer is the question that separates a laboratory demonstration from a manufacturable qubit. Frequency multiplexing offers one route past the wiring bottleneck, since a single line can address many qubits at distinct tones, but it places tighter demands on the uniformity that the anisotropy makes difficult to guarantee.
