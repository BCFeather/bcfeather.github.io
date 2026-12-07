---
slug: "a-likelihood-method-fits-phylogenies-to-millions-of-viral-genomes"
title: "A likelihood method fits phylogenies to millions of viral genomes"
date: "2023-04-10T11:40:00+08:00"
categories: [science]
description: "MAPLE, a maximum parsimonious likelihood approach, infers SARS-CoV-2 phylogenies more accurately than existing maximum likelihood methods while running thousands of times faster and using a hundred times less memory, as reported in *Nature Genetics*."
---

Genomic epidemiology during the COVID-19 pandemic produced millions of SARS-CoV-2 sequences, and the trees built from them are what allowed variants to be tracked, introductions to be dated and spread to be reconstructed. The methods did not keep up. Maximum likelihood and Bayesian phylogenetics scale poorly with the number of tips, and the standard workaround, splitting the data into subsamples, throws away the part of the tree that connects them. A subsample answers questions about a lineage; it cannot answer a question about where two lineages met.

A paper in *Nature Genetics* from EMBL's European Bioinformatics Institute presents a method that keeps the likelihood framework and changes the computation. MAPLE, for maximum parsimonious likelihood estimation, is described by its authors as an approximation that behaves like a likelihood method on the datasets that matter.

Performance claims are specific. On SARS-CoV-2 data the trees are more accurate than those from existing maximum likelihood approaches, the runs are up to thousands of times faster, and memory use on large datasets falls by at least a hundredfold. Those three numbers together are what make a dataset of millions of genomes tractable on ordinary hardware rather than a cluster.

Approximation is where the saving comes from, and it exploits the structure of epidemiological data, where most sequences differ from their nearest relative by a handful of mutations. In that regime, the expensive part of a likelihood calculation can be replaced by a parsimony-like step without losing the branch lengths and substitution parameters that make a likelihood tree useful. Trees from an outbreak are shallow, so the approximation is applied where the data are least demanding.

Practically, phylogeography and phylodynamics, the analyses that estimate where and how fast a lineage spread, can now be run on the full dataset rather than on a subsample. During a pandemic, the difference between a subsample and the whole set is the difference between seeing a lineage and seeing the moment it crossed a border. A tree of millions also lets the analysis be rerun as sequences arrive rather than once a month.

Limitation is the approximation. Datasets with deep divergences, where sequences differ by many mutations, do not satisfy the assumption, and the method's accuracy in that regime is not established. The authors are explicit that this is a tool for within-outbreak data rather than a replacement for likelihood phylogenetics in general. An approximation also carries systematic error, and systematic error in a tree becomes a bias in the dates attached to its nodes.

What the paper demonstrates is that the bottleneck in genomic surveillance has moved. Sequencing capacity, not inference, now limits how many genomes can enter an analysis, and a method that handles millions changes what a public health laboratory can ask of its own archive. The code is open, which matters more than usual for a tool that other groups will need to trust during the next outbreak.
