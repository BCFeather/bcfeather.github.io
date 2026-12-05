---
slug: "burst-ptychography-reaches-four-nanometres-in-three-dimensions"
title: "Burst ptychography reaches four nanometres in three dimensions"
date: "2024-07-31T11:30:00+08:00"
categories: [science]
description: "A ptychographic X-ray tomography method using bursts of pulses achieved four-nanometre resolution non-destructively, imaging integrated circuits and brain tissue in three dimensions."
---

Electron microscopy reaches nanometres and destroys the sample as it goes, and X-ray tomography is non-destructive and has been coarser. A paper in *Nature* closes the gap to four nanometres. A ptychographic reconstruction solves for the object and the illumination together, and the overlap between probe positions supplies the constraints. Non-destructive imaging allows the same chip to be tested electrically and then imaged, and that correlation is the application. A chip with a hundred million transistors has features that span five orders of magnitude, and a multiscale method is the only way to see all of them. A resolution of four nanometres in three dimensions is a factor of two beyond the previous best, and a factor of two changes which questions are answerable. A sample that survives is a sample that can be measured twice, and measuring twice is how a claim is checked.

Ptychography reconstructs an object from overlapping diffraction patterns, and the overlap is what supplies the phase information. Redundancy in the data is the trick that makes a lens unnecessary. X-ray wavelengths are short enough to reach atomic scale and long enough to penetrate a millimetre, and that combination is unique. A reconstruction takes hours on a cluster, and the compute is part of the cost of a tomogram. A method that images a chip without cutting it is a method that a manufacturer can use for failure analysis.

A burst of pulses is used so that the measurement is fast enough to avoid drift and damage, and the burst mode also improves the signal per unit dose. Dose is the currency of any X-ray experiment. Radiation damage sets the dose that a sample can take, and a fast burst delivers the dose before the damage spreads. A technique that is non-destructive can be repeated after a process step, and a process engineer wants exactly that.

Integrated circuits were imaged without sectioning, and a chip is a three-dimensional object with features at every scale. A non-destructive method can inspect a working device. Integrated circuits are made of materials with very different absorption, and phase contrast handles the mixture better than absorption contrast.

Brain tissue was imaged at a resolution that resolves synapses, and the sample stayed intact for other measurements. Correlative work needs a sample that survives the first instrument. A mouse brain at this resolution would be a petabyte of data, and the data handling is a separate problem.

The resolution is stated for a particular field of view, and a larger volume at the same resolution is the engineering that follows. Throughput is the practical limit. The zone plate that focuses the beam is the limiting optic, and the reconstruction partly compensates for it.

The method needs a synchrotron and a bright source, so it is a facility technique for now. A facility that many groups can book is a facility that changes a field. A four-nanometre voxel is smaller than a synaptic vesicle, and a vesicle is the unit that a neuroanatomist counts.
