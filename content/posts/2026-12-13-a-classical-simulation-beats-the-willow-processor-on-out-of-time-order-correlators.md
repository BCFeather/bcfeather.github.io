---
slug: "a-classical-simulation-beats-the-willow-processor-on-out-of-time-order-correlators"
title: "A classical simulation beats the Willow processor on out-of-time-order correlators"
date: "2026-12-13T01:15:00+08:00"
categories: [science]
description: "Coherent-core simulation reproduces first- and second-order out-of-time-order correlators measured on a 40- and 65-qubit processor, reaching a higher signal-to-noise ratio than the hardware on one of them while running on four CPU threads."
---

Out-of-time-order correlators are the standard probe of how quickly information scrambles in a quantum circuit, and they are hard to measure, because the experiment has to reverse the evolution of a system it cannot reverse perfectly. A preprint posted on 10 December takes published data from a superconducting processor and computes the same correlators classically, reporting a better signal-to-noise ratio than the hardware on the first-order quantity and agreement on the fluctuations of the second.

The method is the coherent-core framework applied to a specific target. A subset of qubits is chosen according to how much the correlator depends on them, and that subset is evolved with full quantum coherence, while the remaining qubits enter as correlated stochastic fields. The choice of core is therefore different for each correlator, which is what allows one framework to address both a first-order quantity localized on a few qubits and a second-order quantity spread across a circuit.

The numbers are worth stating, since for the 40-qubit first-order correlators the simulation reaches a signal-to-noise ratio of 13.93, above what the processor achieved and above earlier classical simulations, and it does so in a runtime reduced by a factor of 3,000 relative to those simulations, on four CPU threads and 1.33 GiB of memory. For the off-diagonal second-order correlators it reaches 8.20, against 1.1 for the earlier classical work and 3.9 for the hardware.

Reproducing the fluctuations is the more interesting claim, because the 65-qubit off-diagonal second-order correlators are matched with a signal-to-noise ratio of 2.24 against the experimental data, which means the simulation is capturing not only the mean behaviour but the run-to-run variation that a scrambling circuit produces.

Two limits define what this shows, since a comparison against one processor on one family of circuits does not establish that classical methods have caught up with quantum hardware, and the core selection uses knowledge of the target, which a genuinely hard problem may not supply. The result does establish that a well-chosen classical approximation can be competitive on the observables that a scrambling experiment actually reports, which is a useful correction to the assumption that those experiments are already beyond simulation.
