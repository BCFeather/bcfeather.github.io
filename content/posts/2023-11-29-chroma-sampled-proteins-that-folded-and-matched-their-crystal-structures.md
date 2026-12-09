---
slug: "chroma-sampled-proteins-that-folded-and-matched-their-crystal-structures"
title: "Chroma sampled proteins that folded and matched their crystal structures"
date: "2023-11-29T14:05:00+08:00"
categories: [science]
description: "A diffusion model generative over protein backbone geometry produced 310 designs that expressed and folded, two of which matched their crystal structures to about one angstrom."
---

Protein design has proceeded by two routes: rational engineering of a natural scaffold, and generative models that emit sequences for a fixed backbone. Both are constrained by the fold they start from, and the space of possible proteins is far larger than the space of those that evolution sampled. A backbone-first pipeline needs a fold to start from, and the folds that exist are the ones evolution found, a small and biased sample.

Chroma, reported in *Nature* on 15 November, is a diffusion model that samples backbone structures and sequences together. The diffusion process is defined over polymer geometry rather than over a grid, so the samples it produces obey the bond lengths and angles a real chain has, which is what makes a generated backbone buildable. Polymer statistics are the constraint that makes a generated structure physically possible, since a chain that violates them cannot be built.

The architecture reasons over long ranges with sub-quadratic scaling, which matters because a protein's global shape is set by contacts between residues that are far apart in sequence. Layers then synthesise three-dimensional coordinates from predicted inter-residue geometries, and a low-temperature sampling scheme concentrates the output on plausible structures. Sub-quadratic scaling lets the model see a whole domain rather than a window, and a window is enough for local geometry and not for a fold.

Conditioning is what turns a generator into a design tool. Chroma can be constrained by symmetry, by a substructure that must be preserved, by overall shape, by a semantic label or by a natural language prompt, and the design problem becomes Bayesian inference under those constraints rather than unconditional sampling. Natural language conditioning is implemented by training a text encoder alongside the diffusion model, and the constraints compose.

Experimental characterisation covered 310 designed proteins. They expressed, folded and had favourable biophysical properties, and the crystal structures of two agreed with the computational models to a backbone root-mean-square deviation of about one angstrom, which is within the error of the method. Two crystal structures at one angstrom is a small sample and a strong result, since a design model's errors usually show up as a collapsed core.

One angstrom is not a guarantee for every design, and the 310 are the ones that were selected for synthesis. The success rate among all samples is the number a protein engineer needs, and the paper reports it for particular conditioning regimes rather than in general. Reporting success rates per regime is the honest way to present a generative model, and it is what a reader needs to plan a campaign.

The natural-language conditioning is the part that points forward. A designer who can ask for a shape and a function in words, and receive a sequence that folds into it, is a different workflow from one who specifies every dihedral angle. That workflow also changes who can design a protein, since the constraint becomes a description rather than a structure file.
