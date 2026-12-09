---
slug: "a-photonic-chip-divided-an-optical-clock-down-to-millimetre-waves"
title: "A photonic chip divided an optical clock down to millimetre waves at record-low phase noise"
date: "2024-03-06T20:15:00+08:00"
categories: [science]
description: "A planar-waveguide reference cavity and a soliton microcomb, both built in a CMOS-compatible photonic process, divided an optical frequency into millimetre waves with the lowest phase noise yet reported for an integrated oscillator, the authors report in *Nature*."
---

Microwave signals set the tempo for radar, mobile networks and laboratory clocks, and their purity is limited by the oscillators that generate them. Quartz and dielectric resonators trade stability against size, and the best sources fill a rack. Optical frequency division sidesteps the problem by deriving microwaves from an optical reference, whose frequency is thousands of times higher and whose fractional stability can be far better. Shrinking that chain onto photonic chips has been the goal for a decade. A laboratory reference that fills a rack unit, and a chip that fits on a fingertip, differ by the factor that separates a mainframe from a telephone.

The authors built the reference from a planar waveguide coiled into a cavity, choosing a large mode volume so that thermal and shot noise would average down. A soliton microcomb generated inside a waveguide-coupled microresonator divided the optical frequency down into the millimetre-wave range, and the assembly was designed for a CMOS-compatible photonic process. Every element that normally sits on a bench had a counterpart on the chip.

Phase noise in the resulting oscillator set a record among integrated photonic millimetre-wave sources, which is the figure that decides how cleanly a radar resolves a slow target and how many symbols a link can carry. Heterogeneous integration with semiconductor lasers, amplifiers and photodiodes opens a path to a single package, and the fabrication route is the one that already produces commodity transceivers.

Phase noise matters because timing jitter converts into range error and into spectral splatter that neighbouring channels must tolerate. A source with lower noise at offset frequencies lets a system use higher-order modulation or a narrower filter, which buys capacity without new spectrum. Millimetre-wave bands are crowded and short-range, so the gain from a cleaner carrier arrives without new infrastructure. Radar and radio astronomy care about the same figure at offsets of a few hundred kilohertz, where a faint echo has to rise above the phase skirt of the transmitter.

The demonstration stops at one device built in a laboratory, and the coil cavity still occupies millimetres of area, which is large by photonic standards. Locking range, drift across an industrial temperature range and lifetime were not part of the report. Yield across a wafer is the question that decides whether the approach reaches production, since a cavity tuned one at a time erodes the cost advantage. Power drawn by the lasers and amplifiers is not stated either.

If the process holds, the implication is a timing module the size of a processor that plugs into a base station or a radar head. Fibre networks already distribute time optically and then convert it, and doing the conversion on-chip removes a rack from every node. The step from a record in a paper to a part in a catalogue is long, and it runs through packaging and test, which is where most photonic ideas have stalled. Test is the harder half, because each cavity must be characterised at temperature before it ships.
