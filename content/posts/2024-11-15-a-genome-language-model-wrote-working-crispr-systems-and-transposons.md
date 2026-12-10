---
slug: "a-genome-language-model-wrote-working-crispr-systems-and-transposons"
title: "A genome language model wrote working CRISPR systems and transposons"
date: "2024-11-15T09:00:00+08:00"
categories: [science]
description: "Evo, trained on millions of prokaryotic genomes, predicted function without training on the task and generated DNA, RNA and protein together at molecular and genome scale."
---

Language models for proteins have been useful for a few years, and DNA has been a harder sequence to model: it is longer, its grammar is unknown, and the labelled data for any function are sparse. A model that reads a genome as text has to learn regulatory syntax, coding constraints and the statistics of mobile elements at once. Prokaryotic genomes are compact and dense with mobile elements, which makes them a training set where every base has a plausible function.

Evo, reported in *Science* on 15 November, is a long-context genomic foundation model trained on millions of prokaryotic and phage genomes. Long context is the design choice that matters, since a promoter and the gene it controls can be thousands of bases apart, and a model with a window of a few hundred cannot see the relationship. The context window extends to hundreds of thousands of bases, enough to cover a gene cluster and its regulators in one pass. A window of that size also covers the rearrangements that make mobile elements interesting, since the ends of a transposon can sit far apart.

The paper reports scaling laws for DNA to match those established for language and vision: performance improves predictably with model size and data, which is the evidence that the architecture is learning something general rather than memorising. Scaling laws are the diagnostic of a learned structure, and a curve bending downward would have said that more data had stopped helping.

Zero-shot function prediction came out competitive with models trained on the specific task, including predictions about RNA and protein properties from the nucleotide sequence alone. Generation went further: the model produced functional CRISPR-Cas systems and transposons, the first examples of protein-RNA and protein-DNA codesign by a language model, and it generated megabase-scale sequences with plausible genomic architecture. The generated systems were tested in the laboratory and a fraction worked, the standard that separates generative biology from generative text. The megabase-scale sequences are not exact copies of known genomes, and their plausibility was scored by whether they retained the statistics of real sequence.

Codesign is the conceptual step. A CRISPR system is a complex of a protein and a guide RNA, and a model that emits both at once is optimising a joint distribution rather than two independent ones, which is how the natural systems evolved. Fitness prediction is the other half: the model learned how small mutations change growth rate, a property of the whole genome rather than of a gene.

The risks are the familiar ones for generative biology at this scale. A model that can propose a mobile element can propose a pathogenic one, and the paper's biosecurity discussion is short. What the result establishes is that genome-scale sequence is learnable, and that the boundary between predicting biology and writing it has moved again. Whether a model trained on prokaryotes transfers to eukaryotic genomes, with their introns and repeats, is the obvious next test and not a small one.
