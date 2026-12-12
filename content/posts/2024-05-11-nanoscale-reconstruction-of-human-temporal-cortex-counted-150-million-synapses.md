---
slug: "nanoscale-reconstruction-of-human-temporal-cortex-counted-150-million-synapses"
title: "Nanoscale reconstruction of a cubic millimetre of human cortex counted 150 million synapses"
date: "2024-05-11T10:05:00+08:00"
categories: [science]
description: "Serial-section electron microscopy of one cubic millimetre of human temporal cortex produced 1.4 petabytes of data, reconstructing about 57,000 cells and 150 million synapses and revealing rare powerful inputs."
---

Human brain tissue at synaptic resolution is scarce, because biopsies rarely remove normal cortex and organoids do not reproduce cortical layers. A paper in *Science* reconstructed a cubic millimetre of human temporal cortex removed during epilepsy surgery to reach an underlying hippocampal lesion, imaging it with high-throughput serial-section electron microscopy. The slab spanned all cortical layers and generated 1.4 petabytes of electron microscopy data, analysed with new segmentation and proofreading tools.

The volume contained about 57,000 cells, roughly 230 millimetres of blood vessels and about 150 million synapses, of which around 111 million were excitatory and 39 million inhibitory. Glia outnumbered neurons by two to one, and oligodendrocytes were the most common cell type. Deep-layer excitatory neurons could be classified by dendritic orientation, and the reconstruction identified a previously unrecognised class of directionally oriented triangular neurons. Among thousands of weak connections onto each neuron, rare powerful axonal inputs reached up to 50 synapses.

The scale comes from combining serial imaging with automated segmentation and a U-Net synaptic classifier trained to label presynaptic and postsynaptic sites, followed by a ResNet-50 classifier for excitatory versus inhibitory synapses. The dataset includes glial cells, vasculature and myelin as well as neurons, which lets researchers compare cell types and compartments across layers. The rare multisynaptic connections show that strong inputs can sit among a dense field of weak contacts, a feature that lower-resolution imaging cannot resolve. All data and analysis tools were released as a shared resource.

One surgical patient with epilepsy supplies the sample, so it does not represent healthy cortex or population variation. The volume covers one cubic millimetre rather than a whole region, and automated segmentation still contains errors that require proofreading. Synapse counts depend on classifier thresholds and on the criteria used to define a synapse. The reconstruction is structural and does not by itself measure electrical activity or connectivity strength in living tissue.

Additional samples from different ages, brain regions and disease states would show how representative the first dataset is. Comparing the reconstruction with functional recordings could link the rare strong inputs to specific firing patterns. Improved automated proofreading would allow larger volumes to be analysed with less manual correction, and the shared tools invite independent validation of the cell classes and synapse counts.

Human cortical circuitry gains a nanoscale reference that previously existed mainly for model organisms. The combination of cell counts, synapse density, vascular length and rare connection types supplies concrete numbers for computational models. For connectomics, the lasting value is the open dataset and toolchain, which let other groups test hypotheses about human cortical wiring without repeating the imaging.
