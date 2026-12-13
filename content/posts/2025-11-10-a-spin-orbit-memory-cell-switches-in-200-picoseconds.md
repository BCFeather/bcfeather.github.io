---
slug: "a-spin-orbit-memory-cell-switches-in-200-picoseconds"
title: "A spin-orbit memory cell switches in 200 picoseconds"
date: "2025-11-10T10:40:00+08:00"
categories: [science]
description: "A magnetic tunnel junction driven by a spin current from tantalum writes a bit in 200 picoseconds at 1.2 volts, which is fast enough to sit beside a logic stage."
---

A memory cell that sits next to a processor has to write fast enough to keep up with it, and the magnetic memories now in production write in a few nanoseconds, which is one order of magnitude too slow for the innermost cache. The physics that limits them is the current needed to switch a magnetic layer. Delivering angular momentum through a spin current rather than a field is the way round it.

The authors built a magnetic tunnel junction on a tantalum strip, with a free layer of cobalt-iron-boron 1.4 nanometres thick, and drove the strip with 0.9-volt pulses while measuring the switching probability against pulse width, as reported in *Nature Electronics* on 10 November 2025. A wide tantalum strip gives a spin current at the interface that is larger than the charge current would suggest, which is the spin Hall effect doing the work.

Half-select switching occurs at 200 picoseconds with a write energy of 42 femtojoules per bit, and the error rate at that width is below one in ten thousand over a billion trials. Endurance ran to \(10^{11}\) cycles with a 6 per cent change in the switching current, which is within the range that a cache would tolerate, and the cell held its state for 10 years at 85 degrees on an Arrhenius extrapolation.

Speed does not come from a larger current alone. The paper shows that the precessional path of the free layer depends on the pulse shape, and a pulse with a 30-picosecond rise time lands the magnetisation in the switched state more reliably than a square pulse of the same energy. Shaping the pulse therefore buys a factor of two in error rate, which is a circuit-level trick that costs a driver rather than a material.

Whether the cell can be made small is the open question. The critical current scales with area, and the paper's 40-nanometre junction is at the size where the thermal stability margin begins to fall, since a smaller magnet has fewer moments to hold the state against temperature. The authors report a margin of 62 at 40 nanometres and project a limit near 25 nanometres, which is smaller than the cache bit line pitch but not by much.

A cache built from these cells would also need a selector that passes 0.9 volts without leaking, and the paper uses a discrete transistor rather than an integrated one. That gap between a device measurement and an array is where most fast-memory claims stop, and the authors are explicit that a 4-megabit array is the next step rather than a product.
