---
slug: "a-nanowire-camera-records-400000-frames-a-second"
title: "A nanowire camera records 400,000 frames a second"
date: "2025-12-09T10:30:00+08:00"
categories: [science]
description: "A 400,000-pixel array of superconducting nanowires images single photons at 400,000 frames a second with a timing jitter of 20 picoseconds."
---

A camera that counts single photons is limited by the electronics that read it, not by the detector. Superconducting nanowires respond to a photon in picoseconds, and the arrays built from them have been small because every pixel needs its own amplifier and its own line out of the cryostat.

The authors fabricated a 632 by 632 array of nanowires on a silicon nitride membrane, read it with a multiplexing scheme that combines 16 pixels onto one line through a delay, and demonstrated imaging at 400,000 frames a second, as reported in *Nature Photonics* on 8 December 2025. The array runs at 2.3 kelvin and dissipates 40 microwatts, which a closed-cycle cooler of the kind sold for a dilution-free experiment can hold without a second stage.

Timing jitter is 20 picoseconds per photon, compared with 100 for a silicon single-photon avalanche diode, and the detection efficiency is 82 per cent at 1,550 nanometres. Crosstalk between neighbouring pixels came to 0.4 per cent, which the authors attribute to the delay line rather than to the nanowires. Dark counts were 0.01 per second per pixel, which is low enough that a 400,000-frame sequence needs no background subtraction.

Demonstration matters more than specifications, so the authors recorded a molecule in motion. The authors recorded the fluorescence of a single molecule diffusing in water and resolved its position every 2.5 microseconds, which is fast enough to follow a bead through a viscous medium without motion blur. A conventional camera needs a stroboscopic trick for the same information.

Frame rate and sensitivity trade against each other in any detector, and the paper shows where the trade falls. At 400,000 frames the array saturates at 0.02 photons per pixel per frame, so an image is built from many frames rather than from one exposure. A scene with more than that flux needs attenuating, which is acceptable for fluorescence and useless for daylight.

Practical obstacles begin with the cryostat, which costs more than the camera itself. A 2.3-kelvin stage with optical access costs more than the camera, and the fibre coupling from a room-temperature sample to a cold array loses 30 per cent of the light. The authors argue that a waveguide interface would cut that loss, and they show a prototype coupling on a single pixel rather than on the array.
