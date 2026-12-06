---
slug: "a-genome-wide-screen-finds-knobs-that-make-car-t-cells-last-longer"
title: "A genome-wide screen finds knobs that make CAR T cells last longer"
date: "2025-09-25T14:45:00+08:00"
categories: [science]
description: "The CELLFIE platform ran genome-wide CRISPR screens in primary human CAR T cells with six readouts at once, and the hits it returned improved proliferation, persistence and exhaustion resistance in the same cells."
---

CAR T therapy works in blood cancers and fails in two ways: the cells exhaust, or they do not persist. Both failures have been attacked one gene at a time, usually by a candidate chosen from mouse immunology, and the candidate list has been short. A screen in a cell that is already engineered also has to separate the effect of the edit from the effect of the transduction, since a cell that received a vector is not the same cell as one that did not.

CELLFIE screens guide RNAs across the genome of primary human CAR T cells and reads out proliferation, target recognition, activation, apoptosis, fratricide and exhaustion in the same experiment. The platform and its results appeared in *Nature* on 24 September 2025. Fratricide is an unusual readout and a useful one, because a CAR T cell that kills its own kind is a product that destroys itself during manufacture, and the failure is expensive and late.

Running six readouts at once is the design decision that matters. A gene that boosts proliferation and also boosts exhaustion is a gene that a single-readout screen would have promoted, and the combined readout demotes it. The network model is also a way to handle the noise that any genome-wide screen carries, since a single guide that appears enriched is usually a false positive and a module that appears enriched is usually a signal.

Hits were prioritized with a network model that groups genes by the phenotype they move, which turns a list of thousands into a list of modules. Modules are what a cell engineer can act on, because a module has a direction and a mechanism. The clinical translation will depend on which loci are safe to edit in every patient, and a hit that requires a double-strand break at a tumour suppressor is a hit that no regulator will accept however well it performs in a mouse.

Edited cells from the top hits expanded further and stayed in the animal longer, and the edits that helped did not compromise target killing. A cell that persists and does not kill is not a therapy, so the two readouts had to move together. A product that persists for years is also a product whose edited cells are exposed to selection for decades, and the long-term risk of an off-target edit is proportional to how long the cell lives.

Primary human T cells are the right substrate, and they are also the hardest one to screen, because they do not divide indefinitely and they die if the culture is wrong. A screen that works in them is a screen whose hits transfer to a product.

The step from a hit to a manufacturing edit is long, since a clinical product must be edited at a locus that is safe in every patient and must pass a release test. The value of the platform is that it makes the candidate list long enough that a manufacturer can choose on safety rather than on scarcity.
