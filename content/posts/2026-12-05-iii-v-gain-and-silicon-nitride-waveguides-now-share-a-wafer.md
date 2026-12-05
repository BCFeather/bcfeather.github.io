---
slug: "iii-v-gain-and-silicon-nitride-waveguides-now-share-a-wafer"
title: "III-V gain and silicon nitride waveguides now share a wafer"
date: "2026-12-05T02:33:00+08:00"
categories: [technology]
description: "Direct bonding of III-V material onto foundry-made silicon nitride circuits puts lasers, amplifiers, nonlinear conversion and entangled light on one wafer, with interlayer coupling losses below 25 mdB."
---

Silicon nitride has become the passive backbone of integrated photonics because its waveguides lose almost nothing and its transparency window is wide, which is why frequency combs, delay lines and filters are built in it. Amplification and colour conversion sit outside that list: the material has no gain and no usable second-order nonlinearity, so sources, frequency shifters and detectors have lived elsewhere and been coupled in. Hybrid platforms have existed for a decade, and each paid for its gain at the interface, where light leaves one material for another.

Nitride circuit layers here arrive from a foundry, as waveguides 200 to 300 nm thick with loss below 1 dB per metre. Onto them the group, working between the University of California, Santa Barbara and Nexus Photonics, bonded III-V material directly, with no adhesive layer, and patterned InGaP waveguides and InP photodetectors. The integration happens at the back end of the process, after the nitride has been finished, so the passive circuits keep the loss figure the foundry measured, with nothing added in bonding.

Where hybrid photonics usually fails is coupling, and the fix here is geometric. Light crossing into InGaP passes through an adiabatic taper stretched over hundreds of micrometres, which trades area for tolerance, and the excess loss came in under 25 mdB at 1,560 nm, which is a few thousandths of a decibel and small enough that a circuit can cross the boundary many times before the budget closes. The III-V resonators reached intrinsic quality factors above \(10^{6}\), the regime where parametric effects stop being a calculation and become a measurement.

Numbers on the active side follow from that. Entanglement sources on the platform are quoted as 5 to 10 times brighter, and frequency conversion on nitride runs at the efficiency a large nonlinearity buys. InP photodiodes with amplifiers reach a quantum efficiency quoted at 99 per cent, with a lower bound of 87, at 3 GHz of bandwidth, which is what a detector needs to keep pace with a pulsed source. Conversion at that efficiency matters because a photon that changes colour to reach a telecom band is only useful if most of the pairs survive the shift.

What the wafer carries is the point. Beam splitters, waveguide crossers and tunable interferometers sit alongside lasers and photodetectors on one substrate, so a circuit can generate, route, shift and count photons without a bench. An experiment that used to need a table of bulk optics and three fabrication runs becomes a layout problem on a single die, and the photon that a fibre would have lost on its way between instruments never leaves the chip.

Limits are the ones wafer-scale photonics always carries. Adiabatic couplers that reach 25 mdB are long, so circuit density falls wherever many interlayer transitions are needed, and the brightness figure applies to the sources tested. The abstract gives no wafer map of yield or uniformity, and a platform is only as good as its worst die. Single-photon purity and indistinguishability, the figures that decide whether a source is useful for quantum computing rather than for sensing, are the measurements the platform has to survive next.
