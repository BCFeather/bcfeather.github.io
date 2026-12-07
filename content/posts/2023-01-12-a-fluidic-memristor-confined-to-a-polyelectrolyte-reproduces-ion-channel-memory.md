---
slug: "a-fluidic-memristor-confined-to-a-polyelectrolyte-reproduces-ion-channel-memory"
title: "A fluidic memristor confined to a polyelectrolyte reproduces ion-channel memory"
date: "2023-01-12T20:30:00+08:00"
categories: [science]
description: "A memristor built from ions moving through a confined polyelectrolyte stores history in hysteretic ion transport, emulates spike-timing patterns at ultralow energy and converts a chemical input into an electrical output in one device."
---

Neuromorphic engineering has spent a decade imitating synapses with electrons, and the imitation is approximate because the biological original works with ions in water. A paper in *Science* builds the device in the same medium, confining a polyelectrolyte inside a fluidic channel so that ion transport becomes hysteretic. The gap with electronics is not rhetorical: a synapse moves ions across a membrane that changes its own conductance as it works.

The mechanism is memory written in mobility rather than in charge. Ions moving through the confined polymer interact with its fixed charges, and the interaction depends on how recently the channel has been driven, so the conductance of the channel depends on its history. That is the defining behaviour of a memristor, produced by electrochemistry in a liquid rather than by filament formation in a solid.

Its behaviour reproduced the standard vocabulary of synaptic plasticity, including the paired-pulse and spike-timing patterns that neuromodelling papers use as benchmarks. Energy per event was reported as ultralow, which is the advantage that fluidic transport offers: moving an ion a short distance costs less than driving a charge across a dielectric.

Chemical access is the property that solid-state devices cannot match. Because the conducting medium is a liquid, the authors could modulate the electrical response with chemistry, changing the ionic environment and watching the pulse response shift. A device addressed by chemistry as well as by voltage has a second input channel, which is a degree of freedom a transistor lacks. They then demonstrated chemical-to-electrical signal transduction within a single device, an input arriving as a change in solution and leaving as a spike pattern.

For biointerfaces the structural resemblance to an ion channel is the point. A device that speaks in ions can be placed against cells or tissue without the impedance mismatch that a metal electrode presents, and the same resemblance suggests that the rich chemistry of biology could be used as a design space rather than compensated for as a nuisance.

Limitations are the ones fluidics always brings. Ionic motion is slow compared with electronic switching, so the operating frequency is low, and a liquid junction is harder to seal, to package and to shrink than a thin film, and a channel that dries out will stop working altogether. Evaporation through a polymer wall is the slow failure mode that a packaging engineer would worry about first. Endurance over millions of cycles and device-to-device uniformity are the numbers that decide whether the approach can be manufactured, and they are not the numbers a first demonstration usually reports.

What the paper does is put a plausible physical basis under a claim that neuromorphic computing has made rhetorically for years: that computing with ions is not a metaphor for computing with electrons but a different substrate with its own advantages, and the energy per event is now a measurement rather than an analogy.