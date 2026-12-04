---
slug: "physics-based-starlight-subtraction-images-planets-below-the-stability-limit"
title: "Physics-based starlight subtraction images planets below the stability limit"
date: "2026-11-04T16:20:00+08:00"
categories: [science]
description: "A starlight model optimized by automatic differentiation reaches sensitivities up to fifteen times better than standard coronagraph processing, the authors write in *Nature*."
---

When a coronagraph blocks a star's light, what remains is a pattern of residual speckles that mimic planets, and removing them is a software problem as much as an optical one. Standard algorithms model the starlight from reference images, so they inherit every drift of the telescope between the reference and the science exposure, and that instability sets a floor on how faint a planet can be seen.

A physics-based subtraction method, reported in *Nature* on 4 November, models the instrument instead of borrowing from it. The approach combines a multistep optimization with a flexible physical model of the optics, and automatic differentiation optimizes millions of model parameters against the science images themselves, so telescope instabilities are fitted and compensated where they happen.

The gain is a factor of 2 to 15. On James Webb Space Telescope NIRCam coronagraph data, the method reaches sensitivities 2 to 15 times better than standard techniques, and it delivers the first detection of 51 Eridani b at 4.3 microns, a planet previously imaged at shorter wavelengths. The authors describe it as the first demonstration of substantially improved sensitivity from such an approach on real on-sky coronagraphic data.

Why the physics matters is the difference between a template and a model. A reference image is a snapshot of one instrument state; a physical model with free parameters can bend towards the state the telescope was actually in during the exposure, and automatic differentiation makes that bending computationally affordable at the scale of millions of parameters. The instability floor moves because the model absorbs the instability.

For the next generation of observatories, the implication is budgetary. The Nancy Grace Roman Space Telescope and the Habitable Worlds Observatory are being designed against unprecedented stability requirements, and a processing route that tolerates drift relaxes the engineering those requirements impose. The framework extends to ground-based instruments as well, though the demonstration so far is one instrument and a set of its targets, and the factor achieved will vary with the data.

Applied more widely, the method changes which planets are reachable: fainter and closer-in worlds enter the imaging list without any change to the hardware, and the exo-Earth goal of the future observatories gets a software contribution alongside the optical one. The 4.3-micron detection is the proof case, and the factor-of-fifteen end of the range is the number the mission planners will read.