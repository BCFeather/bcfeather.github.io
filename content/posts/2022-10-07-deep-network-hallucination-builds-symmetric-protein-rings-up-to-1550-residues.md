---
slug: "deep-network-hallucination-builds-symmetric-protein-rings-up-to-1550-residues"
title: "Deep network hallucination builds symmetric protein rings up to 1,550 residues"
date: "2022-10-07T20:03:00+08:00"
categories: [science]
description: "Specifying only protomer number and length yields homo-oligomers whose crystal and cryo-electron microscopy structures match the models."
---

Protein design has two routes to a new shape. One starts from a natural fold and edits it, and the other generates a backbone from scratch and asks whether a sequence can stabilize it. Hallucination belongs to the second route and needs no training set of that shape. A hallucinated backbone is an assertion that a chain of that length can fold into that shape, checked by the model's own confidence rather than by a database.

The authors specify two numbers, the count of protomers and the length of each, and let a network adjust the backbone until the predicted structure is confident and symmetric. Nothing in the specification describes the fold itself. Two numbers are a sparse specification, and sparseness is the point, since a method that needs a template is limited to shapes already seen.

Seven designs were solved by crystallography and matched their models at a median root mean square deviation of 0.6 angstroms. Three rings of about 10 nm, up to 1,550 residues and C33 symmetry, were solved by cryo-electron microscopy and matched as well. A ring of 10 nm with 33 subunits is large enough that the interface between neighbours repeats, and repetition is what makes a symmetric assembly stable. A long ring is also the geometry a pore would need, since the inner diameter scales with the subunit count.

Agreement at that resolution separates a generative model from a design method. A model that lands within a bond length of its own prediction has learned the geometry real proteins can adopt. A model that predicts its own design accurately has also predicted the crystal packing, since the crystal tests whether the interfaces are as designed.

Novelty is the other claim, and the solved rings differ substantially from anything in the database. A generative route reaching unoccupied regions of structure space covers ground a library of natural folds cannot. The database holds the folds evolution happened to find, and a generative model explores the folds that are geometrically possible, a larger set.

Symmetry is what makes the objects useful. A ring with 33 identical subunits is a scaffold with 33 equivalent sites, and equivalent sites are what a nanomachine or a lattice of enzymes needs. Thirty-three equivalent sites allow a lattice with thirty-three-fold symmetry, a symmetry rare in natural assemblies for reasons of history rather than geometry.

Length is the remaining limit, since the specification fixes a protomer size and the network builds within it. A method that reaches 1,550 residues in one object has room for the components a device would add. Protomer length sets the resolution of the design, since a longer chain has more room for a binding site and more ways to go wrong at once. A specification of two numbers is one a user can state in a sentence, and a sentence is what a bench scientist writes in a protocol.
