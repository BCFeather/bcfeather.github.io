---
slug: "a-whole-fly-brain-connectome-maps-139-255-neurons-and-50-million-synapses"
title: "A whole fly brain connectome maps 139,255 neurons and 50 million synapses"
date: "2024-10-03T09:03:00+08:00"
categories: [science]
description: "An electron-microscopy reconstruction of an adult female *Drosophila* brain annotates every neuron, its cell type and its neurotransmitter, and traces circuits from photoreceptors to motor output."
---

A connectome of a brain region tells you how its local circuit is wired and leaves open how the region talks to the rest. The gap is why partial maps of the fly brain, informative as they were, could not answer questions about information flow from sense to action across a whole animal. A local map answers questions about a column or a lobe and cannot say how the two are connected, which is why the whole-brain version was the goal. The fly was chosen because its brain is small enough to section completely and complex enough to behave.

Dorkenwald, Schlegel and colleagues closed it for one brain, publishing in *Nature* on 2 October. They reconstructed an adult female *Drosophila melanogaster* from electron micrographs, segmenting 139,255 neurons and 50 million chemical synapses between them. Segmentation was done automatically and proofread by hand, and the proofreading is the part that takes years.

The resource carries annotations that make the wiring usable: cell classes and types, nerve roots, hemilineages and predicted neurotransmitter identities. Each neuron can be looked up by type, and the predictions let a reader ask whether a connection is excitatory or inhibitory before reading a single trace. A hemilineage is a set of neurons born from one progenitor, and grouping by lineage gives a reader a handle that anatomy alone does not. Neurotransmitter prediction is inference from each cell's transcriptome, right often enough to be useful and wrong often enough to be checked.

From the connectome the authors derived a projectome, a map of the projections between brain regions, and used it to follow pathways from sensory and ascending neurons to motor, endocrine and descending neurons. The tracing crosses hemispheres and runs between the central brain and the optic lobes, which earlier partial maps could not do. The projectome is a graph of regions, and it is the level at which a physiologist can plan an experiment. Crossing hemispheres matters for computations that compare the two sides, such as those behind odour tracking and visual motion.

One worked example starts at a subset of photoreceptors and follows the signal to descending motor pathways, showing how structure suggests a circuit mechanism for a sensorimotor behaviour. The route is a hypothesis rather than a demonstration, and it is the kind of hypothesis that a genetic experiment can now test. Descending neurons are the bottleneck of the brain, the few hundred cells through which every motor command leaves. A pathway traced from photoreceptors to a descending cell is a hypothesis about a reflex, and the fly has reflexes that can be measured.

Scale is the point of the paper and also its limit. A single female brain, fixed and sectioned, gives one wiring diagram, and individual variation, developmental plasticity and neuromodulation are invisible in it. Neuromodulation is the largest omission, because a wiring diagram says nothing about the state of the circuit when it fires.

The authors release the data for download, programmatic access and interactive browsing, and they have made it interoperable with other fly resources. That decision matters more than the number, because a connectome is useful when a laboratory that did not build it can ask it a question. The release also sets a standard for the next projects, which will be in fish, in mouse and eventually in a mammal with a cortex.
