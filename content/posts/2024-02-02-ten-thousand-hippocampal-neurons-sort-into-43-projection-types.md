---
slug: "ten-thousand-hippocampal-neurons-sort-into-43-projection-types"
title: "Ten thousand hippocampal neurons sort into 43 projection types"
date: "2024-02-02T09:10:00+08:00"
categories: [science]
description: "Reconstruction of 10,100 single-neuron projectomes in the mouse hippocampus defined 43 projection subtypes whose target number and axon-tip distribution follow the soma's position along the longitudinal and transverse axes, the authors report in *Science*."
---

Connectomics has mapped the wiring of local circuits, and it has said less about where individual neurons send their axons across the brain. A projectome study in *Science* on 2 February reconstructs the full axonal output of 10,100 single neurons in the mouse hippocampus, which is enough cells to describe a census rather than a sample. Projectomes and connectomes answer different questions, since a connectome resolves synapses locally while a projectome follows an axon to its destinations.

Reconstruction relied on whole-brain imaging of sparsely labelled neurons, traced algorithmically and curated by hand where the algorithm fails. Each neuron contributes a skeleton of its axon, from the soma to the farthest collateral, and those skeletons are then compared across the population. Tracing accuracy falls where axons cross, and the authors report the uncertainty attached to each reconstruction rather than a single confidence number.

Clustering the projection patterns produced 43 subtypes with distinct target sets and axon-tip distributions. The number of targets a neuron reaches and where its tips end up depend on where the soma sits along the hippocampal longitudinal and transverse axes, so position within the structure predicts the projection. Position along the axes predicts targets, which means the structure's geometry rather than a random assignment of cells governs the output.

Many subtypes were enriched in subdomains that spatial transcriptomics had already defined, which links the anatomy to a molecular map rather than to a division invented for the purpose. That alignment suggests the subdomains are functional units that differ in where they project, not only in what they express. Spatial transcriptomic subdomains were defined by gene expression, and the alignment with projection types is evidence that the two maps describe one object.

The authors then assemble wiring diagrams for two classes: neurons whose axons stay inside the hippocampal formation and neurons that project both inside and outside it. The diagrams specify which subfields supply and receive connections, which is what a projection atlas has to deliver to be useful. Wiring diagrams are the format that makes an atlas usable, because they can be queried for connections rather than inspected as images.

A single laboratory, labelling strategy and genetic background supply the dataset, and reconstruction accuracy falls where axons overlap or where tracing fails in dense neuropil. The subtype count is also a choice: a different clustering resolution would give fewer or more classes, and the paper's number is one defensible answer rather than a natural constant. Clustering resolution is an analyst's choice, and the paper reports subtypes at one level of granularity rather than claiming the exhaustive set.

A projection atlas of this kind gives optogenetic and imaging experiments a lookup table, because a stimulation target can be chosen by the cells that project there rather than by the region name. The next step is to carry the same reconstruction into other structures, where the cell counts and the axonal arbors are different problems. Carrying the method to other structures means facing denser arbors and larger cell numbers, which is a computational problem before it is a biological one.
