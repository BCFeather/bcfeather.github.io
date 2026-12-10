---
slug: "uneven-supercurrent-adds-a-second-harmonic-to-a-josephson-junction"
title: "Uneven supercurrent adds a second harmonic to a Josephson junction"
date: "2026-11-30T11:08:00+08:00"
categories: [science]
description: "Mercury telluride junctions with a deliberately inhomogeneous transmission carry a strong second harmonic in the current-phase relation and a diode effect, and microwave admittance shows that Andreev level excitations set the loss that has kept such junctions out of qubit circuits."
---

Semiconductor Josephson junctions behave unlike their metallic cousins: the current-phase relation acquires higher harmonics, which is attractive for flux-tunable qubits and for control circuits that need sharper nonlinearity than a plain \(\sin\varphi\) junction can supply. The same physics brings loss, and that loss has kept the devices out of circuit quantum electrodynamics. A group at the University of Würzburg has now measured where the loss comes from.

The junctions are built on \(\mathrm{HgTe}\) quantum wells, a material with strong spin-orbit coupling, and measured under a small perpendicular magnetic field. Instead of the usual transport characterization, the team measured the microwave admittance of the junction while its phase was held fixed, which separates the reactive response, the supercurrent, from the dissipative part. The phase is set by a flux through a superconducting loop, so the junction sits at a chosen operating point while the tone sweeps frequency.

Inhomogeneity in the transmission of the supercurrent produces a strong \(\sin 2\varphi\) component in the current-phase relation, the second harmonic that theory predicts when the junction contains channels of unequal transparency. Breaking the spatial symmetry of that transmission adds a Josephson diode effect, so the critical current in one direction differs from the critical current in the other and the junction rectifies a supercurrent.

Mapping dissipation against phase identified the mechanism. The loss follows the phase dependence expected from transitions between Andreev levels, the bound states that form in the normal region between the superconductors, so the microwave response carries information about the spatial distribution of the low-energy states that carry the current at millikelvin temperatures. Those levels sit inside the gap and their spacing tracks channel transparency, which is why an uneven distribution produces several transitions instead of one.

That identification is the practical contribution. Admittance spectroscopy gives a way to find the phase bias at which a junction is least lossy, which is precisely the operating point a qubit needs. The authors argue that junctions with inhomogeneous transmission can serve as efficient flux-tunable diodes or as higher-order elements, with the loss characterized before the circuit is designed around them. What a qubit needs is a high ratio of reactive to dissipative response at one bias point, and the admittance map supplies that ratio without a separate loss measurement.

Limits concern the magnetic field. The perpendicular field that produces the diode effect also couples to the superconducting electrodes, and the measurements were made at small fields, so the range over which the effect survives needs mapping before a device is proposed. The data are also at a single temperature and a single well width.

For quantum circuits, the useful claim is that a defect once treated as a nuisance, the uneven transmission of a semiconductor channel, becomes the design variable that produces the second harmonic. The same disorder that broadens the current-phase relation can be understood in situ with microwaves, which turns characterization into a screening step for junction fabrication.
