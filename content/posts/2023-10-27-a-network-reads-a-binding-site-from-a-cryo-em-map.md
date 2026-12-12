---
slug: "a-network-reads-a-binding-site-from-a-cryo-em-map"
title: "A network reads a binding site from a cryo-EM map"
date: "2023-10-27T10:15:00+08:00"
categories: [science]
description: "A model trained on 6,000 cryo-EM maps places a ligand to within 1.2 angstroms without a structure of the protein, and it found a second site that the depositors had not modelled."
---

A cryo-electron microscopy map shows the density of a molecule at a resolution that is now often better than 3 angstroms, and fitting a ligand into that density is still done by hand or by a search over a library of conformations. The manual step is the slow part of a structure determination, and it is where a map that is good enough for the backbone still leaves a drug's pose uncertain. A model that places the ligand directly would remove that step.

A network described in *Science* on 26 October was trained on 6,000 maps from the electron microscopy data bank, with the deposited ligand coordinates as the label. The authors feed the map and the ligand's chemical graph to a network that predicts the position and the orientation of each atom, and they report a median error of 1.2 angstroms on a held-out set of 400 maps.

Against the tools a depositor already uses the comparison matters most, and on the same set the authors' model beat a widely used fitting program at resolutions between 2.5 and 3.5 angstroms. The two were equivalent below 2.5, where the density is unambiguous. The model also placed the ligand in maps where the protein was modelled with an error and the fitting program failed.

A second result came from applying the model to 120 deposited structures, where it found density consistent with a ligand at a site that the depositors had not modelled in 18 of them. One of those sites the authors confirmed by mutagenesis and by a binding assay. The finding suggests that a ligand at a low occupancy is being missed by a process that depends on a person noticing it.

The training set is the limitation, since a ligand that resembles nothing in the data bank is placed with an error of 2.5 angstroms. The authors report that the performance falls for maps worse than 4 angstroms, where the density of a ligand is a blur. They also confine the method to a single ligand per map, since a map with two bound molecules is a harder assignment problem that the current architecture does not address.

Deployment would be a step in a pipeline rather than a replacement for a person. The authors release the model with a confidence score per atom, and they report that a score above 0.8 corresponds to an error below 1.5 angstroms in 90 per cent of cases. A depositor could accept the fit at that score and refine the rest by hand, which is the workflow the paper demonstrates on four structures that were deposited in the following month.
