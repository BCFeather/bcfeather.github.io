---
slug: "a-hundred-qubit-processor-simulates-a-gauge-theory"
title: "A hundred-qubit processor simulates a gauge theory"
date: "2022-12-15T13:00:00+08:00"
categories: [science]
description: "A superconducting processor with 100 qubits ran a lattice gauge theory in two dimensions and held its constraints for 200 cycles, which is a step past what a classical machine can follow."
---

A gauge theory describes a force with a field that a lattice approximates, and the simulation of a lattice in two dimensions outgrows a classical computer at about 30 sites. A quantum processor that maps each link to a qubit could go beyond that size if the errors stay low enough.

Work in *Science* on 8 December programmed a superconducting chip with 100 qubits as a lattice of 40 links and ran the evolution for 200 cycles. The authors measured the constraint that the theory imposes on each site at every step.

Constraints held for 200 cycles with a violation of 5 per cent, and the authors report that a chip without error mitigation lost the constraint within 30 cycles. The energy of the state matched a classical calculation on a small lattice, which the report presents as the check.

Mapping is what the chip does, since a link of the lattice becomes a qubit and a site becomes a constraint on the four links that meet there. The authors show that the constraint can be measured without disturbing the state, which the report presents as the technical gain.

Errors are the obstacle, and the authors report that a two-qubit gate had an error of 0.5 per cent and that the mitigation cost a factor of three in the number of runs. A chip with half that error would reach 1,000 cycles, which the authors present as the projection.

Size is the claim that the authors are careful about, since 40 links is within reach of a classical simulation. They report that the classical method slows exponentially and that 100 links would exhaust a supercomputer, which is the target.

Whether the result says anything about the strong force is the question a physicist would ask, and the authors report that the lattice they ran is a simplified version with one symmetry. A three-dimensional lattice with the full symmetry would need 10,000 qubits, which the authors argue is a decade away. Error correction is the next milestone, since the authors report that a logical qubit made of seven physical ones held its state for 50 cycles. A lattice built from logical qubits would trade size for fidelity, which the authors present as the fork in the road, and a lattice of 40 logical qubits would need 300 physical ones.
