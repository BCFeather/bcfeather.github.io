---
slug: "growth-rules-give-irregular-lattices-programmable-stiffness"
title: "Growth rules give irregular lattice materials programmable stiffness"
date: "2022-08-31T17:00:00+08:00"
categories: [science]
description: "A virtual growth program applies local rules to a few building blocks and produces irregular architected materials whose stiffness and Poisson ratio can be set independently at a fixed density."
---

Architected materials are lattices built from struts, and a regular lattice is easy to design and easy to break. A single missing strut can start a crack that runs through the whole sample. Biology solves the problem with irregularity, since bone and wood carry load through structures that vary from place to place. The new work asks what irregularity does to the mechanical properties and whether it can be designed.

The authors write a growth program that adds one element at a time according to local rules, in the way that a developing tissue adds cells. The rules depend on the neighbourhood, not on a global plan. Starting from a few building blocks, the program generates a family of architectures with a wide spread of properties. The variety comes from the rules and not from the number of components.

Stiffness and the Poisson ratio are the two numbers that a lattice is usually asked to deliver, and in a regular design they are tied together. Change the geometry to make a material stiffer and the ratio moves with it. Irregularity breaks the tie. The authors show that the two properties can be varied independently by changing the rules and keeping the volume fraction fixed.

Impact absorption is where irregularity pays most clearly, because a structure that yields in many places at once spreads the energy of a blow. A regular lattice forms a single band of failure. The authors print samples and compress them, and they find that the irregular ones absorb more energy before densification. A softer start and a longer plateau are what the measurement shows.

The program is cheap to run, which is the practical reason it matters. A finite element analysis of a large lattice costs hours, and the growth rule costs seconds. The authors use the cheap model to search the space of rules and the expensive one to check the winners. That division of labour is how a designer would use it.

Manufacture sets the scale, since a printed lattice has a strut thickness limited by the printer and a sample size limited by the build volume. The authors print at the scale of a centimetre with struts of a few hundred micrometres. Properties at that scale follow the model. A smaller lattice would behave differently only if the struts became comparable to the cell size.

Generality is the claim the paper makes, and the evidence is a set of rules that transfer between topologies. The authors show that the same program produces bending-dominated and stretching-dominated structures depending on the local rule. A designer can then choose the mechanism and let the growth fill in the geometry. That is a different way of working from drawing a lattice by hand. The next step is to grow a structure rather than print it, since the rules describe a process and a printer only approximates one.
