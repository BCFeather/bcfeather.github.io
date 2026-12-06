---
slug: "knocking-out-every-yeast-gene-shows-what-sets-each-protein-level"
title: "Knocking out every yeast gene shows what sets each protein level"
date: "2023-04-19T09:40:00+08:00"
categories: [science]
description: "A genome wide knockout library read by data independent acquisition mass spectrometry attributed protein abundance to translation rate, turnover, membership of a complex and growth rate, and the resulting map covers most of the yeast proteome."
---

A protein level is the product of how fast it is made and how fast it is destroyed, and separating those two contributions across a whole proteome is hard. A paper in *Cell* combines a complete knockout library with quantitative mass spectrometry. The result assigns a cause to the abundance of thousands of proteins at once. Strains were labelled with stable isotopes so that a reference sample could be mixed into every run. Misfolded protein is cleared by the ubiquitin pathway, and clearance sets a ceiling on accumulation. Turnover rates were taken from a published global measurement, and reusing a rate avoids a new pulse chase.

The library contains a deletion for every non essential gene, and each strain grows in a pool under a shared condition. Pooled growth keeps the environment identical, so differences between strains come from the genotype. Mass spectrometry then measures how much of each protein each strain produces. Growth rate was measured from colony counts, and a rate is what normalizes the abundance of every protein. The dataset covers about three quarters of the detected proteome, and coverage limits any genome wide claim. The map now serves as a reference for the yeast community, and a reference is what makes comparisons reproducible.

Data independent acquisition avoids the bias that comes from choosing peptides in advance, and unbiased sampling matters when the aim is a proteome wide comparison. Peptides are fragmented in wide windows, and the fragments are matched back to a spectral library. Quantification then follows from the fragment intensities. Complexes were annotated from a curated database, and annotation links a subunit to its partners.

Translation rate, degradation rate, membership of a complex and growth rate each explained part of the variance in abundance. A subunit that has no partner is degraded quickly, so complex membership sets a ceiling on how much of it can accumulate. Growth rate sets the overall dilution that every protein experiences. Proteins with short half lives responded fastest to a knockout, and the response time reflects the decay constant.

Proteins in the same complex rose and fell together, and coordination is what a stoichiometric assembly requires. Cells that lost one subunit often compensated by lowering the others, which keeps the complex balanced. Compensation is a regulatory response that a static abundance measurement would miss. Ribosomal proteins made up a large fraction of the measured proteome, and their abundance tracked growth.

Ribosome biogenesis consumed a large share of the translation budget, and that share scaled with growth rate. A cell that grows faster invests more in making ribosomes, and the proteome shifts accordingly. The shift explains a well known correlation between growth rate and ribosome content. Chaperones rose when a partner was lost, which shows a proteostatic response to an imbalance.

The map gives a baseline against which a perturbation can be read, since a change in abundance can be attributed to synthesis or to decay. Attribution is what a drug study usually needs and rarely gets. The dataset also provides a test set for models that predict protein levels from sequence and from network context.
