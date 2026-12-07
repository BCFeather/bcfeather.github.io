---
slug: "a-quantum-system-can-relax-faster-from-a-state-further-from-equilibrium"
title: "A quantum system can relax faster from a state further from equilibrium"
date: "2025-06-05T14:10:00+08:00"
categories: [science]
description: "For open quantum systems with memory, an initial state that is further from the steady state can reach it sooner, and one state relaxes within the memory time itself, faster than any Markovian dynamics allows."
---

The Mpemba effect is the observation that hot water can freeze before cold water, and its long life as a curiosity comes from the fact that equilibrium thermodynamics forbids it. The effect survives because the systems involved are not at equilibrium, and relaxation depends on the path rather than on the distance. A quantum version has been observed in several platforms since 2022, and each observation needed an account of why it happens.

Classical explanations invoke memory, and memory is exactly what a Markovian description discards. An open quantum system coupled to a reservoir has a finite memory time, and the paper in *Physical Review Letters* on 5 June asks what that memory does to the relaxation of states. The analysis is analytic rather than numerical, and it identifies classes of effect that a Markovian treatment excludes by construction. A memory kernel of finite range is the weakest assumption the result needs, and most reservoirs of interest satisfy it.

Its setting is general. The dynamics has a unique steady state and a finite memory time, and the reservoir keeps a record of the system's recent history that decays over that interval. Inside that window the map from an initial state to a later one is not a contraction, and the ordering of states by distance can invert.

A system started in the steady state itself can take a long time to settle back, because the memory of its earlier excursion has to decay before the state looks stationary again. Other initial states, further away in any naive measure, reach the steady state much sooner. A state prepared far away can excite a mode the memory damps quickly, while a state on the attractor excites nothing and waits.

Strongest is a state that relaxes within the memory time itself. That is faster than any Markovian dynamics permits, because a Markovian system cannot forget faster than its own rate, and the authors identify the structure that produces it. The bound is therefore set by the reservoir rather than by the system, which locates the speed in the environment.

The claim is checked numerically for quantum dots coupled to electronic reservoirs, in equilibrium and out of it, at weak, intermediate and strong coupling. Three coupling regimes is a reasonable sweep, and the effect appears in all of them rather than in a fine-tuned corner. Quantum dots are a convenient testbed because coupling strength can be tuned continuously, which is what a sweep across three regimes needs.

Interest is practical as well as conceptual. Relaxation sets the speed of a reset, and a device that can be brought to its steady state faster than the obvious bound allows is a small gain in every cycle of an experiment. A faster reset also shortens the dead time in a measurement, which every experiment that cycles a device would feel. Reset time also limits error correction, where every syndrome measurement ends with a state that must return to a known point.
