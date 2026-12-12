---
slug: "a-105-qubit-chip-holds-two-qubit-fidelity-above-99-6-per-cent"
title: "A 105-qubit chip holds two-qubit fidelity above 99.6 per cent"
date: "2025-03-04T09:30:00+08:00"
categories: [technology]
description: "Zuchongzhi 3.0 runs 83 qubits through 32 cycles of random circuits and returns a million samples in a few hundred seconds, a task its authors estimate would take a classical supercomputer 5.9 billion years."
---

Random circuit sampling became the standard demonstration of quantum advantage. Every claim of that kind rests on an estimate of what a classical machine would need, and the estimate moves as algorithms improve, which is why the argument has been contested since the first experiment in 2019, because the output is hard to predict and easy to verify statistically. A machine that produces the right distribution of bitstrings has done something a classical computer cannot reproduce in reasonable time, or so the argument runs, and every generation of hardware has tried to widen that margin.

Zuchongzhi 3.0, reported in *Physical Review Letters* on 3 March, is a superconducting processor with 105 qubits. Single-qubit gates reach 99.90 per cent fidelity, two-qubit gates 99.62 per cent and readout 99.13 per cent, figures that place the device at the front of the field and, more importantly, close enough to the thresholds where error correction becomes conceivable.

That demonstration uses 83 qubits and 32 cycles of random gates, and returns a million samples in a few hundred seconds. The cycle count was chosen because the simulated distribution of bitstrings becomes statistically distinguishable from uniform only at depth, and 32 cycles is the depth at which that separation survives the noise. The authors estimate that reproducing the same task on Frontier, the fastest classical machine available, would take about 5.9 billion years, which places the classical cost six orders of magnitude beyond the earlier Google sampling experiment.

Fidelity and scale have to be read together. A circuit of 32 cycles accumulates error at each gate, so the fact that the output distribution still matches theory after 83 qubits and that depth is the result that matters, and the per-gate numbers explain why it was possible. Two-qubit error at 0.4 per cent means roughly one error every 250 gates, so the circuit has to stay short, and the 83-qubit register with 32 cycles sits inside that budget rather than testing its limits.

The claim of advantage depends on the classical estimate, and such estimates have fallen before. Improved tensor-network algorithms have repeatedly cut the projected cost of simulating earlier sampling experiments, and each reduction shortens the distance between the quantum device and a classical challenger that did not exist when the experiment was designed. The history of the field is a sequence of advantage claims followed by classical algorithms that narrow them, and each cycle leaves the quantum device with a smaller margin to defend.

Verification is the other soft spot. Checking a distribution from a device that cannot be simulated requires assumptions about noise, and a signal that survives those assumptions may still be produced by a cheaper classical approximation. The experiment rules out the leading competitors at the stated scale, which is a narrower claim than ruling out all of them. The paper also reports the fidelity of its own output against a weak simulation at small sizes, a check that constrains the noise model but cannot certify the large circuit directly.

What the processor establishes is a manufacturing and control milestone. A hundred qubits with two-qubit fidelity above 99.6 per cent is the raw material for a surface code, and the next question is whether that fidelity holds when the machine is asked to run a circuit with a purpose other than sampling. Surface code thresholds assume error rates that this device approaches but has not crossed, and the next milestone is a logical qubit whose lifetime exceeds the physical qubits that compose it.
