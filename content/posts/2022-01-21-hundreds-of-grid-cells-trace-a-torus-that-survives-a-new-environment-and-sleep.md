---
slug: "hundreds-of-grid-cells-trace-a-torus-that-survives-a-new-environment-and-sleep"
title: "Hundreds of grid cells trace a torus that survives a new environment and sleep"
date: "2022-01-21T08:40:00+08:00"
categories: [science]
description: "Simultaneous recording from many hundreds of grid cells puts their joint activity on a toroidal manifold that persists across environments and through sleep."
---

Grid cells fire in a hexagonal lattice as an animal moves, and the lattice shifts with the animal in a way that makes a module of them a map. Whether that map is built by recurrent attractor dynamics or read out from sensory input has been argued for twenty years. A module's lattice has a fixed spacing and orientation, and the half-period shifts that accumulate as the animal crosses a room are what make the code periodic.

The argument needed more cells recorded at once than experiments had managed. This study recorded many hundreds of grid cells simultaneously from a single module in the medial entorhinal cortex, then applied topological data analysis to the joint activity of the population. Topological analysis asks what shape a cloud of points has, whatever coordinates it is plotted in, and a torus is one of the answers it can return.

The activity lay on a torus. Positions on the torus corresponded to positions of the animal in the environment, and each cell was active at its own small region of the surface. A population of 500 cells therefore reads as a coordinate, in the way a map reads as a place. Each cell's patch of the surface is small and separated from its neighbours', so hundreds of cells are needed before the surface resolves.

Persistence is the test that separates the models. The cells' positions on the torus held when the animal moved to a different environment, and they held across the transition from wakefulness to sleep, when sensory input is absent. Sleep is the test that matters here, because a map that leaned on sensory drive would collapse with the eyes closed, and this one holds.

A torus is what a two-dimensional continuous attractor network produces. Two rings of phase, one for each direction of the lattice, wrap into a surface with no edges, and the state moves on it as the animal moves. Feedforward models can produce the lattice and leave the invariant surface unexplained. The two phases are the lattice's own coordinates, and the topology explains why the pattern repeats at fixed intervals.

Recording many cells at once is what made the analysis possible, and it carries its own limits. One module in one species, with electrodes in a fixed patch of cortex, gives a sample that may not represent modules elsewhere, and topological methods need dense sampling to resolve a surface. Rodent modules hold thousands of cells, so the hundreds recorded here are a fraction of the population and a large fraction by the standards of earlier work.

What the torus does for the field is connect two descriptions. The lattice is a rate map; the torus is a state space, and a decoder reading position from the population is reading a coordinate on it. Sleep recordings extend that coordinate through a period when the animal is still, which is where a memory system would need it to persist. A decoder built on the torus also predicts the shape of its errors, which should appear as jumps of one lattice period instead of slow drift.
