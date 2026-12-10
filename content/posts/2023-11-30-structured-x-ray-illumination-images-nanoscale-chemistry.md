---
slug: "structured-x-ray-illumination-images-nanoscale-chemistry"
title: "Structured X-ray illumination images nanoscale chemistry"
date: "2023-11-30T17:03:00+08:00"
categories: [science]
description: "Structured illumination with synchrotron X-rays pushes chemical imaging below the resolution limit of the optics, resolving nanoscale composition at doses and throughputs that spectroscopy alone cannot deliver."
---

Chemical imaging at the nanoscale is a standing problem in materials science, catalysis and biology. A synchrotron beam can probe the electronic structure of a sample through its absorption spectrum, and focusing that beam to a nanometre spot costs flux, time and dose. Catalysts and biological specimens both need composition resolved at a length scale below the probe. Dose is the constraint, since the beam damages what it measures.

Spectromicroscopy has been the workhorse. A zone plate focuses the beam, a raster scan builds the image pixel by pixel, and the resolution is set by the optics and by the stability of the stage. The trade-off is that sensitivity, resolution and throughput cannot be improved together, because each one charges the others. A zone plate sets the resolution, and the stage sets the stability, so both must improve together. Each improvement in one charges the other two, which is why the trade-off has been hard to escape.

The method reported in *Proceedings of the National Academy of Sciences* on 28 November borrows the logic of structured illumination from fluorescence microscopy. A patterned beam is projected onto the sample, the resulting diffraction patterns are recorded, and the reconstruction recovers information at spatial frequencies that the objective would have cut off. A pattern in the beam encodes high spatial frequencies as shifts in the detected signal. Reconstruction moves those frequencies back to where the optics would have placed them.

Chemical contrast comes from the spectrum. The illumination is tuned to an absorption edge, the pattern is stepped in phase, and the reconstruction separates the signal of one oxidation state from another at a resolution finer than the probe that produced it. Tuning to an absorption edge gives chemical contrast without any labelling. Stepping the pattern in phase separates the contributions of different oxidation states.

Gain comes in dose and in speed. A sample that would be damaged by a raster scan can be imaged with fewer photons, and an area that would take hours to map can be covered in minutes, which matters for beamlines where time is the scarcest resource. Fewer photons mean less damage, and the same sample can be measured repeatedly. Beamline time is the scarcest resource at a synchrotron, and throughput is a currency.

Reconstructions assume that the sample is thin and that the contrast is linear in the illumination, so thick or strongly absorbing specimens depart from the model. The phase retrieval is an inverse problem with its own ambiguities, and a reconstruction can produce structure that the sample does not contain. A thin sample satisfies the model, and a thick one does not. Phase retrieval is an inverse problem, and a reconstruction can invent structure.

For the beamlines, the method is an addition to a portfolio, since the raster scan remains the right choice for a large area and the structured illumination suits the nanoscale detail within it. The combination is what a user wants, and the paper shows how to obtain it with hardware that most facilities already have. The raster scan remains right for a large area, and structured illumination suits the detail inside it. Most facilities already own the hardware that the method requires.
