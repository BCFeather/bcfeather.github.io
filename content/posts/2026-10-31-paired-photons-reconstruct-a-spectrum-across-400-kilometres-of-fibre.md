---
slug: "paired-photons-reconstruct-a-spectrum-across-400-kilometres-of-fibre"
title: "Paired photons reconstruct a spectrum across 400 kilometres of fibre"
date: "2026-10-31T13:30:00+08:00"
categories: [science]
description: "Using second-order correlations instead of first-order interference removes the need to align phases across a 400 kilometre fibre link, and the signal-to-noise ratio of the reconstructed spectrum then grows with photon count rate rather than with its square root."
---

Distributed spectroscopy over an optical fibre usually works by interfering two beams and recording an interferogram, which means the phase between them has to stay stable for as long as the measurement runs. Over 400 kilometres of fibre, thermal drift and acoustic noise destroy that stability faster than a spectrum can be accumulated. A team at the Beijing Academy of Quantum Information Sciences has removed the requirement by measuring photon pairs instead of interference.

The scheme uses spontaneous parametric down-conversion to produce correlated pairs, sending one photon through the fibre link and keeping the other locally. Detection is coincident, so the recorded quantity is a second-order correlation between the two arms rather than a first-order fringe pattern, and the phase that would have to be stabilized never enters. The local arm also supplies the timing reference, so the coincidence window is set by the detectors and not by the fibre path.

Coincidence counts accumulate over long integration times without washout, which is what the fibre length demands. A first-order interferogram would lose its fringes long before the statistics were sufficient. The authors report reconstructing intensity spectra at an average received power of \(5.5 \times 10^{-15}\) W per comb line across the 400 kilometre link, in a distributed configuration where the sensing point sits at the far end.

Signal-to-noise improves in a way that photon counting alone does not deliver. In a conventional counting scheme the signal-to-noise ratio grows as the square root of the count rate, because each detected photon contributes an independent estimate. With photon pairing the ratio grows linearly, so doubling the rate doubles the contrast in the reconstructed spectrum instead of improving it by a factor of 1.4.

The demonstration reached a signal-to-noise ratio above 23.5 decibels, and the authors report resilience to the fibre-induced fluctuations that would have destroyed a first-order measurement. That combination, weak signal and long link, is what makes the result relevant to dual-comb spectroscopy at distance.

Limits are set by the source rather than by the fibre. Pair generation is probabilistic and the flux through a 400 kilometre span is small, so the integration time needed for a given resolution is long, and the resolution itself is set by the comb rather than by the link. The scheme also requires a local reference arm and coincidence electronics at both ends, which is more apparatus than a passive fibre sensor would need in practice.

For frequency metrology and remote sensing, the attraction is that the measurement becomes insensitive to the phase accumulated in the link, which is the quantity that fibre links are worst at preserving. The authors frame the work as a route to long-haul dual-comb spectroscopy, and the linear scaling law is the part that makes long haul plausible rather than merely possible. Field deployment would need a source engineered for a rack rather than a bench, which the paper leaves open.
