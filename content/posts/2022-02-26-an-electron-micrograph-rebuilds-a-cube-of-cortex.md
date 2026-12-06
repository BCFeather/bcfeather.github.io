---
slug: "an-electron-micrograph-rebuilds-a-cube-of-cortex"
title: "An electron micrograph rebuilds a cube of cortex"
date: "2022-02-26T10:23:00+08:00"
categories: [science]
description: "A semi-automated reconstruction of a 250 by 140 by 90 micrometre volume of mouse visual cortex maps organelles, cells, synapses and vessels, with the visual responses of some of the reconstructed neurons attached."
---

A connectome is only useful if the reconstruction is large enough to contain a circuit and complete enough to identify its parts. The first complete wiring diagram of a nervous system was that of a worm, and scaling the approach to a mammalian brain runs into a problem of volume. A cortical column is a thousand times larger than the volumes that electron microscopy could reconstruct when the effort began. A cube of cortex that contains every cell type and a few hundred synapses per neuron is the compromise that this study targets. A volume of that size contains thousands of neurons and millions of synapses, and the number is what makes the statistics of connectivity meaningful.

The volume is 250 by 140 by 90 micrometres of layer 2/3 in mouse primary visual cortex, imaged at a resolution that resolves synaptic vesicles and mitochondrial cristae. Reconstruction was semi-automated, with machine segmentation followed by human proofreading, and the result includes pyramidal and non-pyramidal neurons, astrocytes, microglia, oligodendrocytes and their precursors, pericytes, vasculature, nuclei, mitochondria and synapses.

Annotation reaches every level. A synapse is a contact between an axon and a dendrite, and the reconstruction records its size, its location and the organelles on either side. A mitochondrion is assigned to the neurite that contains it, and a nucleus to the cell. The hierarchy is what allows the same volume to answer questions about wiring, about organelle distribution and about the relationship between the two.

Functional data are attached to structure for a subset of the pyramidal cells. The authors recorded visual responses from neurons in the same volume before fixation, matched the recorded cells to their reconstructed counterparts, and could then ask whether a cell's response depends on the number of synapses it receives from a particular direction. That question is the reason to build the volume, and the answer requires both halves of the dataset. A response that depends on the number of synapses from a direction is a prediction that the anatomy can test, and the test is the reason the functional data were collected.

Release matters more than the paper, and the reconstruction is publicly available with tools for three-dimensional browsing and programmatic access. That decision matters more than the paper. A dataset of this size will be reanalysed for a decade, and the analyses will ask questions that the authors did not anticipate, which is only possible if the raw segmentation and the annotations are released with the coordinates intact.

Limits come with the method. A chemically fixed volume cannot show dynamics, the proofreading is not perfect, and the functional recordings cover a small fraction of the cells. The next volume will be larger, and the rate-limiting step is human proofreading rather than imaging. The contribution here is a worked example of what a complete local reconstruction looks like when the functional context is included, and the cost is measured in person-years.

