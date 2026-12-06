---
slug: "helios-puts-98-trapped-ions-to-work-with-a-rotation-ring"
title: "Helios puts 98 trapped ions to work with a rotation ring"
date: "2026-06-18T19:40:00+08:00"
categories: [technology]
description: "Quantinuum's Helios keeps 98 barium ions in a rotating storage ring, reaches 99.92 per cent two-qubit gate fidelity and runs circuits beyond the reach of classical simulation."
---

Trapped-ion quantum computers have held the accuracy record for a decade and have been stuck at small qubit counts, because every ion added makes the shared trap harder to control. A paper in *Nature* on 17 June reports a machine that breaks the trade: 98 barium ions, all-to-all connectivity and an average two-qubit gate fidelity of 99.92 per cent.

The processor, built by Quantinuum and called Helios, uses the quantum charge-coupled device architecture, in which ions are held in zones and shuttled between them. Anthony Ransford and colleagues replaced the linear transport of earlier designs with a rotatable storage ring that connects two operation regions through a junction, so any ion can be brought to any other without a fixed layout deciding which pairs can interact. The ring also allows the machine to park ions that are not in use away from the zones where gates are running, which reduces the crosstalk that sets the error floor in a single long chain.

The numbers are reported as infidelities, which is the convention that keeps the arithmetic honest. Single-qubit gates average 2.5 parts in 100,000, two-qubit gates 7.9 parts in 10,000 and state preparation and measurement 3.3 parts in 1,000, and the authors note that none of the three is at a fundamental limit, which is a claim about the headroom left rather than about the result.

System-level tests followed the component figures. In random Clifford circuits and random circuit sampling, the error rates tracked what the individual gate numbers predicted, and the sampling experiment ran circuits that classical simulation cannot reproduce, which is the threshold the field has used since 2019 to argue that a machine is doing something new. The comparison is not a claim of usefulness: a sampling problem chosen for a quantum device is a benchmark, and nothing in the paper computes a quantity that anyone wanted.

Barium is the difference at the component level. Its hyperfine states are addressed with visible lasers rather than ultraviolet, which allows a simpler optical layout and less scattering, and the ion-to-ion gate is driven by a shared beam that reaches every zone in the ring. Speed came from parallelizing operations across zones, so the machine is doing several gates at once rather than one long sequence.

Two cautions belong with the result. The device is 98 qubits, which is large for trapped ions and small next to superconducting machines that claim hundreds, and the error correction that would make either useful needs ratios of physical to logical qubits that no platform has reached. Helios is a step in the only direction that has ever worked, which is to add qubits without losing accuracy, and the paper's own framing is that the frontier has moved rather than that the problem is solved. Scaling the ring further means more junctions, and each junction is a place where ions can be delayed or lost. The authors put the engineering work of closing those gaps ahead of the arithmetic of adding qubits, which is the honest order.
