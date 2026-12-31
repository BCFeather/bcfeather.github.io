---
slug: "a-camera-reads-wafer-overlay-to-0-6-nanometres"
title: "A camera reads wafer overlay to 0.6 nanometres"
date: "2022-07-06T15:30:00+08:00"
categories: [technology]
description: "A microscope that images the alignment marks of two layers at 193 nanometres measures their overlay to 0.6 nanometres, which is a third of the error a scanner is allowed to leave."
---

A chip is built from 60 layers, and each layer must sit on the one below it to a tolerance that has fallen with every generation, since a scanner that prints a 3 nanometre pattern may leave an overlay error of 2. A measurement of that error has been made on a separate tool with a spot of light, and the tool takes a wafer out of the line to do it.

A microscope reported in *Journal of Micro/Nanopatterning, Materials, and Metrology* on 4 July images the alignment marks of two layers at 193 nanometres and computes their offset to 0.6 nanometres, which is a third of the 2 nanometres that a scanner is allowed to leave.

The repeatability is the figure that matters rather than the accuracy, since a measurement that wanders by a nanometre cannot correct a scanner, and the authors report a three-sigma repeatability of 0.4 nanometres across 400 marks on 20 wafers. The tool also reads a mark in 0.4 seconds, which fits a line that moves a wafer every 30.

Diffraction is the mechanism, because the mark is a grating of 200 nanometres and the image of it shifts with the offset of the layer above, and the authors fit the phase of the two images rather than their intensity. The fit is what buys the precision, since an intensity measurement is limited by the camera's own noise.

A mark is not a circuit, and the overlay that a product sees differs from the overlay of a test mark by the distortion of the field, which the authors measure at 0.8 nanometres across a 26 millimetre field. The tool also works on a bare wafer. A wafer with 60 layers of film scatters the light differently.

Scatterometry is the alternative, and a target of 100 microns sits in the scribe line and reads in 0.3 seconds through a separate tool. The authors argue that a mark can be read inside the scanner without a target, which is the part of the claim the tool makers dispute.

What a fab would need is the measurement inside the scanner. The authors have a design that fits a module of 40 centimetres. The overlay budget at 3 nanometres leaves no room for a measurement that costs a nanometre of the allowance, which is the argument the tool makers make.
