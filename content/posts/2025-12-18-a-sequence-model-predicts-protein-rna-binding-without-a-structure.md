---
slug: "a-sequence-model-predicts-protein-rna-binding-without-a-structure"
title: "A sequence model predicts protein-RNA binding without a structure"
date: "2025-12-18T09:55:00+08:00"
categories: [science]
description: "A model trained on 130,000 binding measurements predicts which RNAs a protein will hold with a correlation of 0.78, from sequence alone and without a structure."
---

An RNA-binding protein recognises its targets by shape and by the sequence of a loop, and predicting which transcripts it binds is a problem that structures have not solved. Fewer than 5 per cent of human protein-RNA complexes have an experimental structure, and a model that skips the structure would be useful for the 600 proteins that bind RNA.

The authors trained a transformer on 130,000 measurements from crosslinking and immunoprecipitation experiments across 180 proteins, with an architecture that takes a protein's amino acid sequence and an RNA sequence and predicts binding affinity, as reported in *Nature Biotechnology* on 17 December 2025. The training data span 12 organisms and include proteins whose binding is determined by a single nucleotide, which forces the model to read local chemistry rather than to memorise a family.

On held-out proteins, the model reached a Spearman correlation of 0.78 between predicted and measured affinity, against 0.51 for the best structure-based method and 0.34 for a motif search. Transfer to a protein with no training data in its family gave 0.61, which is the number that shows the model has learned something general rather than memorising families.

Interpretation came from an ablation experiment rather than from the attention weights a transformer exposes, which is the more informative choice. Masking single nucleotides in the input and measuring the change in prediction reproduced the known binding motifs for 60 per cent of the proteins, and for a splicing factor it recovered a motif that had been found by mutagenesis 20 years earlier.

Where the model fails is instructive, since proteins that bind RNA through a disordered region rather than a folded domain predicted poorly, at 0.42, which the authors attribute to the absence of a stable contact pattern in the training data. Those proteins are a third of the human set, so the model's coverage is narrower than the headline suggests.

A prediction is not a measurement, and the paper is explicit that a 0.78 correlation leaves room for a wrong call on any given transcript, especially a transcript with no close homologue in the training set. The application they propose is prioritisation for experiments, which is honest and is also where a model of this kind earns its place. A prospective test on 50 proteins with no published data would be the check, and it is the obvious next paper.
