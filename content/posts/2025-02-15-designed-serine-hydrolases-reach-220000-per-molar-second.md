---
slug: "designed-serine-hydrolases-reach-220000-per-molar-second"
title: "Designed serine hydrolases reach 220,000 per molar second in folds nature never used"
date: "2025-02-15T13:20:00+08:00"
categories: [science]
description: "Combining a diffusion generator with an ensemble test of active-site preorganization produced enzymes that cleave substrates at up to 220,000 per molar second, in five folds absent from natural hydrolases."
---

Enzymes accelerate reactions by holding substrates in a geometry that lowers the barrier, and the difficulty of design is that the geometry must be right at every step of a multi-step mechanism, not only at the start. Generative models can now propose a protein backbone around a specified active site, and the question has been whether the resulting catalyst works. Reports of designs that fold correctly and catalyse slowly have kept the field cautious about generated backbones.

The approach in *Science* on 13 February pairs RFdiffusion, a generative model for protein backbones, with a method that generates an ensemble of conformations and scores how well the active site is preorganized at each step of the reaction. Designs start from a minimal description of the catalytic residues and the substrate. Nothing in the input specifies a fold, so the shape emerges from the geometry the chemistry demands.

Experimental characterization produced catalytic efficiencies up to \(2.2\times10^{5}\) per molar per second, with crystal structures matching the design models to a C-alpha root mean square deviation below 1 angstrom. That structural agreement matters: a design that folds as intended but catalyses nothing points to a chemistry problem, while a design that folds differently points to a modelling problem. Agreement below an angstrom is close to the resolution of the crystallography, which means design and crystal cannot be told apart at that scale.

Selecting for structural compatibility across the whole reaction coordinate produced catalysts in five folds that natural serine hydrolases do not use. Convergent evolution in nature settled on a small number of scaffolds for this chemistry, so a working catalyst in an unrelated fold is evidence that the design method is capturing the requirements of catalysis rather than reproducing a template. Five folds for one mechanism is a result about the space of solutions, and it suggests biology sampled a small part of what works.

Preorganization is the concept that makes the numbers interpretable. A flexible active site pays an entropic price each time it must adopt the reactive geometry, and an enzyme that starts near that geometry spends less. Scoring conformations along the path, instead of only at the bound state, puts that price into the design objective. The ensemble replaces a single structure with a distribution, which is the right object when the thing being designed has to move.

The gap to nature remains. Natural hydrolases reach efficiencies an order of magnitude higher on their preferred substrates, the assays here use model esters rather than physiological targets, and nothing in the study shows the designed enzymes working inside a cell where crowding, proteases and competing substrates apply. A catalyst that survives a purified assay can still fail in a lysate, and the study stops at the cuvette.

What the work supplies is a route for reactions that no natural enzyme performs. If a multi-step transformation can be specified as a sequence of geometries, a catalyst can be proposed for it, and the five novel folds suggest the space of solutions is larger than biology happened to explore. For industry that opens reactions no enzyme currently catalyses, including some that chemists run with metals under conditions a cell would not tolerate.
