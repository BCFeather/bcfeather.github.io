---
slug: "scgpt-pretrained-on-33-million-cells-transfers-to-annotation-integration-and-perturbation"
title: "scGPT, pretrained on 33 million cells, transfers to annotation, integration and perturbation"
date: "2024-02-26T10:30:00+08:00"
categories: [technology]
description: "A generative pretrained transformer trained on more than 33 million single-cell profiles learned gene and cell representations that transfer, after fine-tuning, to cell type annotation, multi-batch and multi-omic integration, perturbation response prediction and gene network inference, the authors report in *Nature Methods*."
---

Language models learn structure from text without supervision and then transfer to tasks they were not trained on, and the analogy for single-cell data is that a cell is a sentence and a gene is a word. scGPT applies that analogy at scale, training a transformer on a repository of more than 33 million cells and reporting the results in *Nature Methods* on 26 February. The corpus spans tissues, technologies and species, which is what gives a pretrained representation a chance to generalize.

Each cell is tokenized as a sequence of genes with their expression values, and pretraining asks it to predict masked genes from the rest of the profile. That objective forces the representation to encode which genes co-vary, which is the structure that downstream tasks depend on. Masked-gene prediction is a self-supervised objective, so no labels are needed and the whole repository can be used.

Transfer learning is where the claim is tested. After fine-tuning, scGPT performed cell type annotation, integration across batches and across omics modalities, prediction of transcriptional response to perturbation, and inference of gene networks, and the authors report comparisons against task-specific methods on each. Fine-tuning is cheap compared with pretraining, which is the economic argument for the approach.

A single pretrained model that handles several tasks is valuable because it reduces the number of bespoke pipelines a laboratory has to maintain, and because representations learned on one dataset can be reused on another. The alternative, a separate model per task, is what the field has been doing. A general model that is close to specialized ones on several tasks changes the cost of doing each of them.

Comparisons run against methods tuned for each task, and the margins vary by task, which is expected for a general model. Benchmark choice also shapes the conclusion, since datasets on which a method was developed tend to favour that method. Benchmarks assembled by the authors of a method favour that method, and independent evaluation is the check that matters.

Pretraining on 33 million cells raises questions about what the model has actually learned. A representation can encode batch, tissue source or sequencing protocol along with biology, and the integration results are a test of how well that has been separated. Batch and protocol effects are the confounders a representation has to remove, and integration performance is the test of removal.

The practical consequence is that a laboratory with a few thousand cells can borrow a model trained on a public repository rather than train its own. Whether the representations transfer across species, across technologies and to perturbations that the pretraining corpus did not contain is the question the next benchmarks will answer. Transfer across species and technologies is the boundary that would decide whether one model can serve a field. Whether that borrowing works across species, across sequencing platforms and on perturbations absent from the corpus is what the next benchmarks have to measure.
