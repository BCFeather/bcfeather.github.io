---
slug: "esm3-designs-a-bright-protein-500-million-years-from-any-known-one"
title: "A protein language model invents a glowing protein 500 million years from anything known"
date: "2025-01-16T10:40:00+08:00"
categories: [science]
description: "ESM3 reasons over sequence, structure and function at once and produced a fluorescent protein only 58 per cent identical to known ones, a distance the authors equate with half a billion years of evolution."
---

Directed evolution walks a protein through a landscape of nearby sequences, and the walk is limited by what a screen can sample. Every step has to stay close enough to the parent to fold and function, so the space of proteins that are far away and still useful has stayed largely out of reach. Designing a protein that shares little sequence with anything in nature is the harder problem that the field has wanted to solve since the first computational designs.

ESM3, reported in *Science* on 16 January, treats protein sequence, structure and function as modalities of one generative model and trains it on evolutionary data at scale. A prompt can specify a backbone, a set of catalytic residues and a function description together, and the model fills in the rest. Alignment to those prompts raises fidelity, which is the property that turns a generator into a design tool.

The demonstration is a fluorescent protein at 58 per cent sequence identity to the nearest known relative. The authors estimate that distance as the equivalent of 500 million years of evolution, a comparison that measures how far the design sits from the natural family rather than how long the search took. The protein was synthesized and it fluoresced.

Scale and multimodal conditioning separate this model from earlier protein language models. Sequence-only models learn the statistics of amino acid strings and cannot see a fold, while structure predictors learn geometry without function. Training across all three modalities, with masking over whichever part is withheld, lets a prompt supply what the designer knows and lets the model complete the remainder under the joint constraints.

Distance alone would be a curiosity, and function is what makes the result matter. A generated protein that folds, binds its chromophore and emits light carries the constraints of the whole system, not only of a sequence pattern, and the model had to satisfy those constraints without copying a template. The team also shows that the same prompts can steer generation towards other functions, which suggests the method generalizes beyond the one demonstration.

The limits are those of any generative design. A hit rate reported for a handful of designs does not fix the cost of finding one, and the assays cover a narrow set of functions that are easy to score in a plate reader. Proteins that need partners, membranes or post-translational modification sit further from the training distribution, and the estimate of 500 million years is a model of sequence divergence rather than a measured age. Fluorescence is the easiest function to score in a ninety-six well plate, which is why it became the demonstration, and the field's history with computational design is a long list of proteins that folded as predicted and did nothing useful.

What would settle the claim is a design that does something no natural protein does and does it well enough to be used, and a hit rate measured across many targets rather than one. The contribution so far is a method that puts remote sequence space within reach of a prompt, which changes the starting point for enzyme engineering from the nearest natural relative to anywhere the constraints allow.
