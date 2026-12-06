---
slug: "fifty-one-trapped-ions-reveal-the-entanglement-hamiltonian"
title: "Fifty-one trapped ions reveal the entanglement Hamiltonian"
date: "2023-11-29T16:30:00+08:00"
categories: [science]
description: "A programmable ion trap prepares ground and excited states of a 51-site Heisenberg chain, and the entanglement Hamiltonian learned from subsystems of up to 20 sites turns out to be local, as field theory predicts."
---

Entanglement is what distinguishes a quantum many-body state from a classical list of particles, and measuring how much of it exists across a large system is one of the harder tasks in quantum information. The full density matrix grows exponentially with size, so direct tomography stops being possible after a handful of sites.

The entanglement Hamiltonian offers a way around that. For a subsystem, the reduced density matrix can be written as the exponential of an operator, and that operator behaves like a Hamiltonian whose spectrum and structure encode the entanglement. Learning it requires many measurements, but the object being learned is smaller than the state itself. Learning it requires many measurements, but the object being learned is smaller than the state itself.

The experiment reported in *Nature* on 29 October used a programmable quantum simulator with 51 trapped ions to prepare ground and excited states of a one-dimensional XXZ Heisenberg chain. The entanglement Hamiltonian was then learned for subsystems of up to 20 lattice sites, using a sample-efficient procedure that combines measurements with a model.

Locality survived the fit. Its terms connect nearby sites and decay with distance, which is the structure that Bisognano and Wichmann predicted for the entanglement Hamiltonian of a relativistic field theory, adapted here to a lattice model. Confirming that prediction in a controllable system is a test of quantum field theory as much as of the simulator. Its terms connect nearby sites and decay with distance, which is the structure that Bisognano and Wichmann predicted for the entanglement Hamiltonian of a relativistic field theory, adapted here to a lattice model.

A second result validates the method. Learning an operator from a finite number of samples assumes a form for it, and the fit would fail if the true operator had long-range terms that the ansatz excluded. Success on both ground and excited states, and across subsystem sizes, is evidence that the locality is a property of the state and not of the fit. Success on both ground and excited states, and across subsystem sizes, is evidence that the locality is a property of the state and not of the fit.

Scale is the constraint. The chain is one-dimensional, the subsystems reach 20 sites, and the states are prepared by a variational procedure whose accuracy is verified by comparison with theory. A two-dimensional system, where entanglement obeys an area law with a logarithmic correction, would be a harder test and has not been done.

For quantum simulation, the entanglement Hamiltonian is a diagnostic that scales better than tomography. If a simulator can report the structure of entanglement in the states it prepares, then the states can be checked against field theory without reconstructing them, which is what a useful simulator needs to do when the system is too large to verify any other way. The procedure is also cheap enough to repeat on every state that a simulation produces.
