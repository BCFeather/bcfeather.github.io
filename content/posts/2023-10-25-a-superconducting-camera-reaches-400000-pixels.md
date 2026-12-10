---
slug: "a-superconducting-camera-reaches-400000-pixels"
title: "A superconducting camera reaches 400,000 pixels"
date: "2023-10-25T14:03:00+08:00"
categories: [science]
description: "A nanowire single-photon camera packs 400,000 pixels into four square millimetres, a 400-fold gain on the previous best, with unity quantum efficiency at two wavelengths and a dark-count rate near one per 10,000 seconds per pixel."
---

Superconducting detectors have been the most sensitive photon counters available for half a century, and they have been among the least scalable. A nanowire held just below its transition temperature absorbs a photon, breaks into a resistive hotspot and produces a measurable voltage pulse, with noise so low that single photons are counted without ambiguity. Detection efficiency, timing jitter and dark counts are the three numbers that define such a detector, and all three have improved steadily at the single-pixel level.

Applications are the ones that need to see very faint light: tests of Bell inequalities, searches for dark matter, maps of the early universe, and the readout of quantum computers and quantum communication links. Every one of them would benefit from a camera rather than a point detector, and every one has been limited by array size.

The largest superconducting arrays have stayed below 20,000 pixels, and nanowire cameras below a kilopixel, because each wire needs a bias line and a readout and the wiring crowds out the absorbing area. The camera described in *Nature* on 25 October holds 400,000 pixels in four by two and a half millimetres, with pixels five micrometres across, which is a 400-fold improvement on the previous best.

Performance figures are stated per pixel and per array. Quantum efficiency reaches unity at 370 and 635 nanometres, the array counts at 110,000 counts per second, and the dark-count rate is one count every 10,000 seconds per detector, or about 0.13 counts per second over the whole sensor. Uniformity across the array is the achievement as much as the pixel count. Those figures were obtained on test pixels and on small groups, and the paper does not claim them for every pixel at once.

Architecture is what makes that possible. The imaging area carries no ancillary circuitry, so the fill factor stays high, and the readout is pushed to the edges and multiplexed. Because the design is modular, the authors argue that it scales further, and the cryogenic requirements do not grow with the pixel count in the way that a naive layout would demand.

A camera is more than a detector array, and the paper's demonstrations are correspondingly modest. Imaging with a 400,000-pixel sensor at high frame rates requires data handling that the experiment sketches and does not solve. The timing jitter and the efficiency are measured on test structures, and how they hold up across the full array under illumination is the question a user will ask. Cooling 400,000 wires to a fraction of a kelvin is a thermal problem as much as a wiring one.

For astronomers, a megapixel-class superconducting camera would change what a night of observing can do, since every photon counts and the noise floor approaches zero. For quantum optics, a camera that resolves photon number across a whole mode turns a series of coincidence measurements into a single exposure. The detector has been excellent and small for 50 years, and it has just become large. What remains is the readout bandwidth, which sets how fast an image can be taken.
