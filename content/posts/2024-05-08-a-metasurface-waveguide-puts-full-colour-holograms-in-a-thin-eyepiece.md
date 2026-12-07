---
slug: "a-metasurface-waveguide-puts-full-colour-holograms-in-a-thin-eyepiece"
title: "A metasurface waveguide puts full colour holograms in a thin eyepiece"
date: "2024-05-08T09:00:00+08:00"
categories: [technology]
description: "Inverse-designed metasurface gratings, a dispersion-compensating waveguide and a learned image model removed the bulky collimation optics from a holographic augmented-reality display, leaving a compact eyepiece that shows full-colour 3D content."
---

An augmented-reality headset fails at the first thing a wearer notices, which is that the image arrives through a box the size of a matchbox taped to the temple. The optics that collimate light from a spatial light modulator are the box, and shrinking them is the engineering problem the whole category depends on. A pair of glasses offers a few millimetres of depth to work with, and a collimating lens needs centimetres.

A paper in *Nature* on 8 May replaces the box with a waveguide and a metasurface. The authors inverse-design full-colour gratings that couple light into a thin glass plate, compensate for the dispersion that a waveguide imposes on three wavelengths at once, and generate the hologram with an algorithm rather than with a lens. Three wavelengths enter the same plate at different angles, and a grating that couples one will scatter the others unless the dispersion is compensated.

Inverse design means the grating geometry is computed from the response the designers want, rather than chosen from a library of shapes. A structure that couples red, green and blue at the right angles into the same waveguide is not something a periodic grating does, and the freedom of a metasurface is what makes the coupling possible. A periodic grating diffracts one wavelength well and the rest poorly, while a shaped metasurface can be designed to do all three at once.

Image formation is the second half of the work. A physically accurate model of the waveguide is combined with learned components that are calibrated by photographing the display with a camera, so the algorithm accounts for the aberrations the hardware actually has. The learned part absorbs the error the physical model leaves behind, and camera calibration ties the two together.

A prototype shows vibrant full-colour content with depth cues in a form factor that could sit in a pair of glasses. Depth is the part that ordinary near-eye displays fake with stereo pairs, and a hologram produces it optically. Depth cues are what make a virtual object sit at a distance rather than float on the surface of the glass. A hologram computes the wavefront that should arrive at the eye, so the depth is produced by light rather than by a pair of flat images.

Efficiency is the constraint that decides whether the prototype becomes a product. A metasurface that diffracts a tenth of the light into the eye needs a brighter source, and a brighter source needs more power and produces more heat on the temple. A metasurface that diffracts a tenth of the light into the eye needs a brighter source, more power and more heat at the temple.

Fabrication is the other constraint. A metasurface with nanometre features over a centimetre-scale aperture needs electron-beam lithography or deep ultraviolet patterning, and the yield of a full-colour design across a wide field of view is the number a manufacturer will ask for. A full-colour design over a wide field of view is the yield question a manufacturer will ask first.
