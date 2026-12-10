---
slug: "hiding-a-fingerprint-under-a-smooth-surface-and-reading-it-by-depth"
title: "Hiding a fingerprint under a smooth surface and reading it by depth"
date: "2026-11-27T11:10:00+08:00"
categories: [science]
description: "Annealing high-aspect-ratio hole arrays in silicon leaves roughness at eight buried interfaces beneath a polished surface, and depth-selective optical readout turns that hidden disorder into a physical unclonable function that resists imaging and modelling."
---

Optical physical unclonable functions turn manufacturing disorder into a device-unique key, and most of them put that disorder where light and inspectors can both reach it. A surface speckle pattern is easy to read and equally easy to copy, photograph or learn. A group at the Korea Advanced Institute of Science and Technology has moved the entropy underneath the surface, where the same light can still be addressed but a microscope cannot see the structure that produced it.

Fabrication starts with a high-aspect-ratio array of holes etched in silicon. Annealing collapses the walls in a stochastic way, sealing the openings and leaving a stack of buried membrane and cavity interfaces whose roughness differs from device to device. The collapse of each hole is seeded by local stress and by the geometry of its neighbours, so no two arrays finish with the same cavity profile. The top surface is then planarized until it carries no optical signature, which is what defeats inspection.

Readout uses depth-selective gating. Illumination at a chosen angle, wavelength and polarization reaches one interface at a time, and the reflected pattern depends on the roughness at that depth. Sweeping the illumination condition walks through eight buried interfaces in the primary configuration, so a single chip supplies several independent challenge-response pairs.

Statistics were measured rather than assumed. Responses from different devices gave a Hamming distance of \(0.5011 \pm 0.0060\), which is the value expected from independent bits, and depth-plane discrimination reached 98.9 to 99.4 per cent, so a response cannot be swapped between layers. Under an impostor false-positive rate of \(10^{-3}\) with a challenge held out, a best-of-64 spoofing attack achieved 0.080 per cent acceptance.

Capacity was the other design goal, and the budget is quoted per pattern rather than per chip, which is the unit a designer would tile across an area. Redundancy-aware depth multiplexing, screened for pairwise correlation and adjusted for spatial predictability, yields an effective budget of about \(0.74 \times 10^{8}\) bits per \(200 \times 200\ \mathrm{\mu m^{2}}\) pattern before error correction, which the authors present alongside wafer-scale manufacturability as evidence that the approach can be produced rather than only demonstrated.

Attacks outside the threat model remain. The paper tests data-driven inference against a held-out challenge, and it does not address physical delayering, in which an attacker removes the planarized surface to expose the buried interfaces. For a device meant to protect a key, resistance to destructive inspection matters less than resistance to non-destructive modelling, though the boundary deserves statement. Delayering also destroys the device, which confines that attack to a stolen chip rather than a remote one.

The result connects two ideas that have been developed separately, namely that disorder should be hidden from inspection and that a single physical volume can hold many independent responses. Whether the fabrication survives the thermal budget of back-end integration is the engineering question, and the answer decides if buried-interface keys appear in silicon rather than in papers.
