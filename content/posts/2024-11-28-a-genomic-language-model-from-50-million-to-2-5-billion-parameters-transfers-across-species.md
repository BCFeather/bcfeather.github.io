---
slug: "a-genomic-language-model-from-50-million-to-2-5-billion-parameters-transfers-across-species"
title: "A genomic language model from 50 million to 2.5 billion parameters transfers across species"
date: "2024-11-28T09:03:00+08:00"
categories: [technology]
description: "The Nucleotide Transformer was pretrained on 3,202 human genomes and 850 genomes from other species, learns regulatory elements without supervision and fine-tunes cheaply on small labelled sets."
---

A genome is a sequence with a grammar that nobody has written down, and the models that read it have been trained on tasks rather than on sequence. Pretraining on raw DNA is the obvious alternative, and it has been slow to work because the alphabet is small and the sequences are enormous. Four letters and a length of billions make the problem different from language, where a vocabulary of tens of thousands carries most of the meaning.

Dalla-Torre and colleagues built and evaluated a family of such models, publishing in *Nature Methods* on 28 November. The Nucleotide Transformer ranges from 50 million to 2.5 billion parameters and was pretrained on 3,202 human genomes together with 850 genomes from other species, which is a corpus chosen to cover both within-species variation and cross-species conservation. The human genomes supply the variation within a species and the other 850 supply the constraint that evolution has imposed on it.

Representations that emerge are context-specific, and they support prediction in settings with very little labelled data. That property is the practical point, because most genomics questions arrive with a few hundred examples and no budget for a bespoke model. A representation that transfers is one where a few hundred labelled examples suffice, and most genomics models need thousands.

Fine-tuning is cheap, and the authors show it across a range of applications: promoter identification, splice-site prediction, chromatin accessibility and variant-effect prioritization. In each case a small head trained on a small set recovers performance that previously required a task-specific architecture. Promoters, splice sites and chromatin accessibility are the tasks where the gap between pretrained and task-specific models has been narrowest.

Attention maps are the interpretable part. Without supervision the models concentrate on regulatory elements, transcription-factor motifs and exon boundaries, which is what a geneticist would look at first and what a model trained only on labels does not necessarily learn. Attention on a regulatory element is not proof that the model uses it, and the authors present it as consistent evidence rather than as an explanation.

Variant work is the application with clinical weight. Prioritizing a variant of uncertain significance is a problem of ranking against a background of 3 billion possibilities, and a representation that encodes regulatory context has information that a conservation score does not. A variant deep in an intron carries no conservation signal and can still break an enhancer, and a sequence model can in principle see the motif it disrupts.

The limitations are the ones that come with the corpus. Human genomes over-represent European ancestry, the non-human genomes are unevenly sampled, and a model trained on what exists inherits the gaps. The paper reports the evaluations that were run and leaves the question of transfer to a clinic open. Ancestry bias is the largest, because a model trained on European genomes encodes European variants as the norm. The paper is a methods contribution, and the clinical claim will be made by the trials that use it.
