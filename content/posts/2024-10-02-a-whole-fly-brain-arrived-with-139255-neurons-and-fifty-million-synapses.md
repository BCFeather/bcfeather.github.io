---
slug: "a-whole-fly-brain-arrived-with-139255-neurons-and-fifty-million-synapses"
title: "A whole fly brain arrived with 139,255 neurons and fifty million synapses"
date: "2024-10-02T09:10:00+08:00"
categories: [science]
description: "A community-proofread reconstruction of an adult *Drosophila* brain maps every neuron and synapse and turns the graph into a projectome of long-range projections."
---

A connectome is the only complete description of a nervous system that exists, and until recently the complete ones belonged to a worm with 302 neurons. Scaling that to a brain that flies, courts and learns required better imaging and a way to proofread a reconstruction no single laboratory could check by hand. The FlyWire consortium published the result in *Nature* on 2 October.

The wiring diagram covers an adult female *Drosophila melanogaster*: 139,255 neurons joined by roughly fifty million chemical synapses, reconstructed from electron microscopy. Annotation was done by a community that could correct the machine, and it attaches cell classes, cell types, nerves and hemilineages to the graph along with predicted neurotransmitter identities. A neuron can therefore be named in a way another laboratory can check against its own labelling. Proofreading at that scale needed a division of labour, with automated segmentation proposing synapses and the community correcting them against light-microscopy images of the same cell.

Annotation is what turns a graph into a usable map. Hemilineage labels come from developmental lineage, cell types from morphology and connectivity, neurotransmitter predictions from expression, and the three sources together constrain each other. Where a prediction is wrong, the error is visible as a mismatch between what the lineage implies and what the synapses say. Lineage labels also let the graph be split into the developmental units from which the adult circuits were built, which is a decomposition anatomy alone cannot supply.

From the connectome the authors derived a projectome, a map of where each neuron sends its axon across regions, then traced information from sensory and ascending inputs to motor, endocrine and descending outputs across hemispheres and between the central brain and the optic lobes. A path traced from a subset of photoreceptors to descending motor pathways shows what the structure can support: circuit hypotheses that a physiologist can then test with an electrode. Because the projection map is directional, it answers a question a diffusion tracer cannot, namely which of two connected regions supplies the input.

Numbers do not settle function on their own. A synapse count says where a signal can travel and nothing about whether it does, and the reconstruction comes from one animal, so variability between flies stays invisible. What the resource offers is a scaffold on which thousands of existing genetic experiments can be placed, which is a different kind of contribution from a discovery. Serial-section electron microscopy also destroys the specimen, so the same animal cannot be re-imaged by another method to settle a disputed connection.

The ecosystem matters as much as the map. Data are downloadable, accessible by program, browsable interactively and interoperable with earlier fly resources, so a connectome becomes a tool rather than a paper. Whole-brain reconstruction in a vertebrate is the next scale, and the pipeline described here is the template for it. The whole enterprise cost a few million dollars over several years, which for a brain of a hundred thousand neurons sets the scale for anything larger.
