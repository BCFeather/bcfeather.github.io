---
slug: "a-coarse-grained-dna-model-bends-where-the-sequence-tells-it-to"
title: "A coarse-grained DNA model bends where the sequence tells it to"
date: "2026-12-10T09:15:00+08:00"
categories: [science]
description: "The third version of the oxDNA coarse-grained model builds sequence-dependent curvature and elasticity into its interactions, so a duplex deforms the way its own bases say it should rather than the way a restraint forces it."
---

Coarse-grained models of DNA earn their place by making long molecules cheap enough to simulate, and they pay for that economy with a loss of detail. Base sequence disappears into a homogeneous bead-and-spring chain, so a model that captures melting and persistence length can still be blind to the fact that one stretch of a genome curls and another runs straight. The team behind oxDNA has released a third version that puts the sequence back into the mechanics, as reported in a preprint posted on 10 December.

What the model adds is a set of sequence-dependent interactions, built so that local geometry and elasticity vary with the bases rather than being imposed by an external potential. The authors draw on three sources to set those interactions, atomistic predictions from the cgNA+ model, experimental measurements, and nearest-neighbour thermodynamic data, which keeps the parameters tied to quantities that other methods already agree on.

Imposing a target structure through restraints would be the easy way to reproduce observed curvature, and the paper is explicit that this is what it avoids. A restrained model matches the structure it was given and says nothing about the next sequence of the same length. When the variation lives in the interaction itself, a molecule that was never fitted can be simulated and its shape is a prediction.

The mechanical consequences are the ones that matter for how DNA behaves in a cell and in a nanostructure. Intrinsic curvature decides where a double helix wraps around a histone, heterogeneous flexibility decides which base steps absorb the twist that a motor generates, and sequence-specific response to stress decides where a bend localises when a molecule is pulled. Each of those is a question about a specific sequence rather than about DNA in general, and a model without sequence dependence cannot answer any of them.

Validation will be the test of the approach. Agreement with cgNA+ is partly guaranteed by construction, since the parameters were guided by it, so the informative comparisons are the experimental ones at lengths where the coarse-graining is coarse. Whether the added realism survives contact with single-molecule measurements of curvature and stretch modulus, across sequences chosen to be difficult rather than convenient, is what the next round of papers will establish. Until then the contribution is structural, since it moves a sequence-dependent effect from a post-hoc restraint into the interaction that generates the structure.