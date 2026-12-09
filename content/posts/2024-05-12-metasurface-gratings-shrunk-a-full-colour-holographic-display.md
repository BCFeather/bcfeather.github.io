---
slug: "metasurface-gratings-shrunk-a-full-colour-holographic-display"
title: "Metasurface gratings shrunk a full-colour holographic display"
date: "2024-05-12T19:20:00+08:00"
categories: [science]
description: "Inverse-designed full-colour metasurface gratings, a dispersion-compensating waveguide and learned holography algorithms removed the bulky collimation optics from an augmented-reality display, the authors report in *Nature*."
---

Augmented reality has promised a headset that adds text to the world for thirty years, and the optics have kept it heavy. A light engine needs collimated light, a waveguide needs a grating to couple it in, and each colour needs its own path, so the package grows until it sits on a helmet rather than a pair of glasses. Depth is the second problem, since a flat image looks like a sticker placed at one distance.

The authors attacked the optics and the software together. Full-colour metasurface gratings were inverse-designed for the waveguide, a dispersion-compensating geometry kept the three colours aligned, and holography algorithms computed the phase pattern that produces the desired image. The combination removed the collimation optics that normally sit between the spatial light modulator and the waveguide. A metasurface is a surface patterned with features smaller than the wavelength of light, and inverse design lets a computer find the pattern that produces a desired phase profile.

Image formation is the part that makes the prototype convincing. It couples a physically accurate model of the waveguide to learned components that are calibrated automatically from camera feedback, so the algorithm accounts for the aberrations the fabrication actually produced rather than for the ones a designer assumed. Holography then reconstructs a scene with depth cues instead of a flat plane. Camera feedback closes the loop between what the model predicts and what the waveguide actually does with the light.

Depth matters because an augmented image that cannot be focused at the right distance causes eye strain and confusion about where an object sits. A hologram sets the wavefront, so each part of the content can appear at its own distance. Doing that in full colour, through a waveguide a few millimetres thick, is the step that turns a laboratory demonstration into something a person might wear. A waveguide display normally collimates light before coupling it in, and removing that stage is what lets the projector sit beside the temple rather than in front of the eye.

The prototype is a device in a paper, and the paper does not report field of view, eye box, power consumption or the cost of fabricating metasurfaces at wafer scale. Nanoscale gratings are sensitive to manufacturing error, and the learned calibration compensates for one unit at a time. Holography also demands a display with fine pixels and a coherent source, which is a component problem the optics cannot solve.

For spatial computing the result suggests the optical stack can shrink to something like a spectacle lens. That changes the product category, because a device that looks like glasses can be worn in public and a device that looks like a helmet cannot. The remaining work is manufacturing and content, and the optics have moved off the critical path. Eyebox is the volume in which the eye can sit and still see the image, and it decides whether a design is wearable.
