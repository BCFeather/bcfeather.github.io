---
slug: "a-mouse-visual-cortex-mapped-across-four-areas-with-function-and-wiring"
title: "A mouse visual cortex mapped across four areas with function and wiring"
date: "2025-04-09T10:35:00+08:00"
categories: [science]
description: "The MICrONS dataset registers calcium imaging of about 75,000 neurons against an electron microscopy reconstruction of more than 200,000 cells and 0.5 billion synapses, released as an open resource."
---

A connectome tells you which neuron talks to which, and a calcium recording tells you when each one fires. Held separately, the first is anatomy and the second is physiology, and the question that ties them together, how a circuit produces a response, needs both in the same animal at the same time. Registering the two is technically harder than either measurement, because the tissue shrinks and deforms during preparation for electron microscopy, and the map between the imaging plane and the ultrathin section has to be recovered.

The MICrONS dataset, published in *Nature* on 9 April, supplies that combination for the mouse visual cortex. About 75,000 neurons were imaged with calcium indicators across the primary visual area and three higher areas while an awake animal viewed natural and synthetic stimuli, and the same tissue was then reconstructed with electron microscopy. The stimuli included natural movies and parametric gratings, so the same neuron can be probed with something like what a mouse sees and with something whose statistics are known exactly.

Its reconstruction contains more than 200,000 cells and roughly half a billion synapses. Proofreading a subset of neurons produced complete dendritic trees and both local and inter-areal axonal projections, so a single cell can be traced to the thousands of partners it contacts across areas. That is the scale at which a cortical circuit stops being a diagram and becomes a dataset, and it is why proofreading rather than reconstruction is the bottleneck.

Function and wiring are registered to the same coordinates. A neuron's response to a drifting grating can therefore be read alongside the identities of the cells that drive it, which turns a correlation between anatomy and tuning into a statement about a specific pathway. A cell that prefers vertical edges can be checked against the orientation preference of the neurons that feed it, and a mismatch is as informative as a match.

Scale is the other contribution. A cortical column had been reconstructed before, and a visual area had been imaged before, but four areas with dense functional sampling and synaptic resolution in one specimen is a different object, and it is released openly rather than held by the group that made it. Release changes the economics of the field, because a laboratory without an electron microscope can now ask questions that previously required building one.

The limits are those of the preparation. One mouse, one hemisphere and a juvenile animal give no estimate of individual variation, and calcium imaging samples a subset of cells at a frame rate that misses spikes. Electron microscopy also fixes the tissue at one moment, so plasticity is invisible. The animal was also young, and the visual cortex of a juvenile mouse differs from an adult's in the plasticity that the experiment cannot observe.

Its value will be measured in what others find in it. Theories about cortical computation have been tested against wiring diagrams with a hundred neurons; a diagram with two hundred thousand cells and functional labels lets those theories be checked at the scale where the numbers in them matter. The first papers using the dataset will show whether that expectation holds, and the early ones have concentrated on connectivity motifs that were previously inferred.
