---
slug: "a-model-reads-a-protein-shape-from-a-blurred-map"
title: "A model reads a protein shape from a blurred map"
date: "2023-01-11T10:40:00+08:00"
categories: [science]
description: "A network built a structure from an electron density of 6 angstroms where a physicist needs 3, reported on 10 January."
---

A crystallographer reads a map of electron density and builds a chain of amino acids into it, and the map has to resolve 3 angstroms for the reading to work. A map of 6 angstroms shows the shape of a helix and not the side chains. A model that builds the chain from a blurred map would save a graduate student a month of work.

A network built a structure from a map of 6 angstroms and the result matched the deposited structure to 2.1 angstroms, reported by the group on 10 January. The authors tested 200 maps from a public archive and report a median error of 1.8 angstroms. A physicist who builds the same map by hand takes 3 weeks and reaches 1.5.

The 2.1 angstroms is the figure a journal reads, since a structure at that error is good enough to place an alpha helix and not good enough to place a side chain. The authors report that the side chains agree for 60 per cent of residues, which is the part a drug designer needs. A map of 4 angstroms raised the agreement to 80 per cent.

The blur is the mechanism, since a map at 6 angstroms averages the density of a side chain over a volume that holds 3 of them. The network learns the average from 100,000 structures and inverts the averaging for a given map. A map that is noisy as well as blurred needs a second step, which the authors train on maps generated from the archive's structures.

A test on an archive is not a test on a new protein, and the archive holds structures that a crystallographer has already solved with the model in mind. The authors report 20 maps from a synchrotron that were not in the training set and a median error of 2.6. A membrane protein is harder, since its map is a slab of density and the solvent is not water.

What would make the model a tool is a map at 4 angstroms, which a tomogram of a cell can give and a crystal does not need. The group has a version for a tomogram and reports 4 structures from 12. A microscope that reaches 4 angstroms in a cell would let the method reach a protein that nobody has crystallized.
