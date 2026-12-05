---
slug: "2026-10-29-a-cell-needs-more-than-one-virion-to-start-an-infection"
title: "A cell needs more than one virion to start an infection"
date: "2026-10-29T17:05:00+08:00"
categories: [science]
description: "Single-cell infection assays in *Cell* define a supra-unitary genome threshold for replication, set by innate sensors and the negative feedback that quiets them."
---

Virology has a founding assumption that one virion is enough: a single particle enters a cell, uncoats, replicates and produces progeny. A paper in *Cell* on 29 October measures the input required for replication one cell at a time and finds the number is greater than one, varies with the virus and the cell, and is set by the innate immune system.

The innate sensors that detect a virus in the cytosol, RIG-I for short RNA with the wrong end, MDA5 for long double-stranded RNA, and PKR for double-stranded RNA of any length, are exquisitely sensitive and switch on within minutes. A cell that detects a single genome should therefore shut down before the virus can establish itself, which would make infection a rare event, and the observation that it is not rare requires an explanation. A sensor that fires on one molecule of double-stranded RNA would make every exposed cell a dead end, and the system evidently does not work that way.

Infection experiments used defined multiplicities and tracked replication in individual cells, which uncovered a threshold the authors call VITREP, the virion input threshold for replication, sitting above one genome and differing between viruses and cell types. The threshold did not depend on viral protein synthesis, which rules out the obvious explanation that the virus needs to make something before it can defend itself.

Modelling and experiment converged on negative feedback. Supra-unitary genome quantities activate regulators that suppress the cytosolic sensors, including DAPK1, RIOK3 and PPP2R2A, and the suppression is what allows replication to proceed. The sensors set the threshold, and the feedback lowers it.

Predictions of that model were then tested in both directions. Knocking down the negative regulators reduced replication, and overexpressing them or coinfecting cells with a second virus promoted it, which is consistent with a threshold that can be crossed by adding more genomes or by blunting the response they trigger. A coinfection assay is the cleanest of the tests because it raises the genome count without changing the particle count per genome.

Infectivity emerges as a quantitative property rather than a binary one. A virion that fails to replicate in one cell may succeed in a neighbour with lower sensor expression, and tissue tropism may be as much a map of innate feedback as a map of receptor availability. It also explains why multiplicity of infection matters so much in laboratory experiments that were designed to ignore it. Multiplicity is usually treated as a nuisance variable in a protocol, and here it is the independent variable that decides the outcome.

Cultured cells are not a tissue, and sensor expression and interferon signalling differ enough that the threshold in a mouse or a human is unknown. Antivirals that raise the threshold, or that block the negative feedback the virus exploits, are the translational implication, and the second of those is the more interesting because it targets the host rather than the virus.
