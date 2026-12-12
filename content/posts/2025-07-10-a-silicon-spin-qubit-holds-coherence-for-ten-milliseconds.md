---
slug: "a-silicon-spin-qubit-holds-coherence-for-ten-milliseconds"
title: "A silicon spin qubit holds coherence for ten milliseconds"
date: "2025-07-10T09:40:00+08:00"
categories: [science]
description: "A hole spin in a germanium-silicon heterostructure keeps its coherence for 10 milliseconds, which is long enough for a thousand two-qubit gates."
---

A spin qubit in silicon has the advantage that it can be made with the tools of a chip fab and the disadvantage that it couples to the nuclear spins of the lattice, which dephase it. Isotopically purified silicon removed most of that noise, and the coherence times reported since have been a few hundred microseconds.

The authors confined a hole spin in a germanium quantum well grown on a silicon substrate, tuned the g factor with a gate, and measured a Ramsey interference decay that gives a coherence time of 10 milliseconds, as reported in *Nature Materials* on 9 July 2025. The device is a single dot with a gate-defined confinement, not an array.

Two mechanisms extend the time: the hole's wavefunction overlaps the nuclear spins weakly because p orbitals have a node at the nucleus, and a dynamical decoupling sequence with 64 pulses removes the residual low-frequency noise. With decoupling the time reaches 22 milliseconds, which the paper reports alongside the simpler figure.

Gate fidelities follow from the coherence, at 99.94 per cent for a single-qubit gate in 40 nanoseconds and 99.2 for a two-qubit exchange gate in 60, which is above the threshold a surface code needs if the measurement is as good as the gate.

Readout is the weak number, at 96 per cent and limited by the charge sensor's bandwidth, since a readout below 99 per cent sets the logical error rate regardless of gate fidelities. The authors describe an improved sensor in preparation and do not report its performance.

Scalability is untested beyond one dot, and the wiring is what would decide it. A hole spin needs a strain field and a germanium well, both of which are compatible with silicon processing, and the paper's device uses 6 gates where an array would need 20 per qubit. Crosstalk between adjacent dots is the known obstacle in every spin platform and is not measured here.

What the result changes is the budget for error correction. A coherence time of 10 milliseconds with a 60-nanosecond gate allows 1,600 gates within the coherence window, which is the ratio a control system needs to keep up. Whether that ratio survives in a 100-qubit chip, where the wiring dissipates heat at millikelvin, is the question that decides if the platform is buildable.
