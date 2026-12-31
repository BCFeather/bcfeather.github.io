---
slug: "a-photonic-chip-reads-400-neurons-at-once"
title: "A photonic chip reads 400 neurons at once"
date: "2022-03-07T10:50:00+08:00"
categories: [technology]
description: "A silicon nitride photonic circuit puts 400 probes on one chip and reads their fluorescence with a single camera, which lets a laboratory record a whole mouse brain region without moving a lens."
---

A neural probe that carries one fibre records one cell, and a laboratory that wants a thousand cells therefore buys a thousand fibres, which is a budget and a wiring problem rather than a question of optics. A photonic circuit that distributes light to many points on one chip and collects the return through the same waveguides turns the wiring into a lithography step, and the number of channels into a design parameter.

A chip reported in *Nature Photonics* on 4 March carries 400 waveguides on a silicon nitride circuit of 8 by 6 millimetres, and it reads the fluorescence of 400 cells at 20 frames a second with a single camera, at a signal that the authors put at four times the noise. The waveguides taper to a point of 200 nanometres at the emission end, and the light returns through the same path to a grating coupler.

Efficiency is where the design earns its place, since a lens that images a field of a square millimetre loses about half the light at the collection cone, where the waveguide loses 30 per cent from a smaller volume, measured against a calibrated bead. The chip also carries no moving part, so a recording of an hour does not drift as the stage does.

The brain is the target, and the authors press the chip against the cortex of a mouse that expresses a calcium indicator, recording 380 of the 400 channels for 40 minutes with a signal that tracks the whisker stimulus at a lag of 60 milliseconds. Two channels failed at the edge of the array, which the authors attribute to a defect in the nitride film.

Limits come from the geometry, since the chip reads the cells within 50 microns of its surface, so a deeper structure needs a probe that is inserted, which damages the tissue it passes through. The 20 frames a second is also slower than the calcium transient that a spike produces, and the authors say a faster camera would raise the count.

What the design changes is the arithmetic of a recording, since a laboratory that once bought a microscope for each animal can now run a chip on each. Whether the chip replaces the two-photon microscope turns on the depth that a cortical experiment needs, and the authors expect the two to be used side by side rather than one instead of the other.
