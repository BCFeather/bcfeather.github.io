---
slug: "a-graph-model-predicted-what-double-genetic-perturbations-would-do"
title: "A graph model predicted what double genetic perturbations would do"
date: "2023-08-17T13:50:00+08:00"
categories: [science]
description: "GEARS combined deep learning with a knowledge graph of gene relationships to predict transcriptional responses to unseen multigene perturbations, with 40 per cent higher precision than existing methods, *Nature Biotechnology* reports."
---

Perturbation screens have become the standard way to learn what a gene does in a cell. CRISPR libraries knock out thousands of genes, single-cell sequencing reads the transcriptional consequence of each, and the resulting matrix of effects is one of the richest resources in functional genomics. Single-cell screens measure the transcriptome of thousands of individual cells per perturbation, which is what gives the model a distribution to learn rather than a mean.

That matrix is also sparse, because the number of possible pairs is quadratic in the number of genes. Testing every combination, in every cell type, is not a matter of funding but of arithmetic, and the field needs models that predict a combination from the singles and from prior knowledge. Graph edges were drawn from protein-protein interactions, co-expression and pathway databases, and the encoder propagates information along them so that a poorly measured gene borrows from its neighbours.

GEARS is such a model. It encodes genes as nodes in a graph built from known relationships, learns how a perturbation propagates through that graph, and predicts the transcriptional response to a single or a multiple perturbation from single-cell data. The work appeared in *Nature Biotechnology* on 17 August. The four interaction subtypes are the standard categories of genetic interaction, including synergy, suppression and the case where a pair produces a phenotype neither produces alone.

Prediction of combinations whose components were never perturbed individually is the test that matters, and the model handled it. On a combinatorial screen it was 40 per cent more precise than existing approaches at predicting four distinct subtypes of genetic interaction, and it identified the strongest interactions twice as well. The strongest interactions are the ones an experimentalist would test first, so ranking them correctly is worth more than improving the average prediction slightly.

Genetic interaction is where the biology lives. Two genes that produce the same effect when knocked out singly but a different effect together are in the same pathway, and a model that ranks those pairs correctly is a tool for pathway discovery rather than only for imputation. Training used the Norman screen and evaluation used held-out combinations, which is the split that tests generalization instead of memorization.

The knowledge graph is inherited knowledge. Genes that are poorly annotated have few edges, so the model's advantage should shrink exactly where the biology is least explored, and the paper does not stratify its performance by how well studied a gene is. Cell-type specificity is the next frontier, since a combination that is lethal in one lineage may be neutral in another and the model was trained per screen.

A prediction is a hypothesis, and the value of GEARS is in the experiments it makes unnecessary. Screens designed around its highest-ranked pairs would be the natural validation, and none has been reported yet. Combining GEARS with a protein structure model would be the natural extension, since some interactions are explained by physical contact and others by network topology.
