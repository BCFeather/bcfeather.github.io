---
slug: "a-microwave-to-optical-link-reaches-40-per-cent-efficiency"
title: "A microwave-to-optical link reaches 40 per cent efficiency"
date: "2025-11-23T10:20:00+08:00"
categories: [science]
description: "A lithium niobate resonator converts a microwave photon to an optical one with 40 per cent efficiency at 20 millikelvin, which is the number a superconducting quantum link needs."
---

A superconducting qubit operates at microwave frequencies and at 20 millikelvin, and an optical fibre carries a signal across a city without losing it. Joining the two is the problem that stands between a quantum processor and a quantum network, since a transducer has to convert a microwave photon into an optical one without adding noise that the qubit cannot tolerate.

The authors built a lithium niobate resonator that couples an electrical mode to an optical mode through the electro-optic effect, cooled it to 20 millikelvin, and measured conversion efficiency as a function of pump power and detuning, as reported in *Nature Photonics* on 22 November 2025. The design puts the microwave electrode inside the optical cavity, so the two fields overlap in the same volume rather than in separate structures.

Efficiency reached 40 per cent at a pump power of 12 microwatts, with 2 per cent added noise photons, and the device worked at 15 millikelvin without heating the dilution stage beyond its capacity. Bandwidth was 12 megahertz, which is wide enough for a photon that carries a qubit state, and the conversion was bidirectional: the same resonator turns an optical photon back into a microwave one at 33 per cent.

Thermal noise is the hard constraint. A transducer at 20 millikelvin still sees a bath with a few thousand microwave photons in a 12-megahertz band, and the paper shows that the added noise comes almost entirely from that bath rather than from the laser. Filtering the electrical port reduced the noise by a factor of four, which is the improvement that pushes the fidelity to 0.91 for a single photon.

What the experiment does not demonstrate is entanglement between a qubit and a photon, which is the operation a network needs. The authors run the transducer with a classical microwave tone and infer the quantum performance from the noise, and a heralded entanglement experiment is the next step they name.

Scaling is the open question, and the answer depends on the pump laser. Forty per cent efficiency at 12 microwatts is a good number, while a link that serves a thousand qubits needs a thousand resonators and a laser distribution network that does not add phase noise. The paper's own estimate is 200 devices on one chip with a shared pump, which nobody has built.
