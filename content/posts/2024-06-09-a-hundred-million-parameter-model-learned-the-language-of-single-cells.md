---
slug: "a-hundred-million-parameter-model-learned-the-language-of-single-cells"
title: "A hundred million parameter model learned the language of single cells"
date: "2024-06-09T13:40:00+08:00"
categories: [science]
description: "Pretrained on more than 50 million human single-cell transcriptomes with 100 million parameters across about 20,000 genes, a model called scFoundation reached state-of-the-art results on gene expression enhancement, drug response and perturbation prediction, the authors report in *Nature Methods*."
---

Single-cell sequencing produces a matrix of counts in which most entries are zero, and the zeros are a mixture of true absence and failed detection. Analysts have handled that with statistics, imputing values from neighbours in a low-dimensional space, and each method carries assumptions about which cells are similar. A model trained on millions of profiles can learn those assumptions from data instead.

scFoundation is a transformer-like network with 100 million parameters covering about 20,000 genes, pretrained on over 50 million human single-cell transcriptomic profiles. The architecture is asymmetric, which suits a matrix in which the gene dimension and the cell dimension are not interchangeable, and the pretraining task was designed to capture context relations between genes across cell types and states. Pretraining at that scale took a corpus of public data and a compute budget that few academic groups command, which is the barrier the field now faces.

Evaluation covered gene expression enhancement, tissue drug response prediction, classification of single-cell drug response, prediction of perturbation effects, cell type annotation and inference of gene modules. The model reached state-of-the-art performance on each, which is the claim a foundation model has to make, since a model that wins on one task and loses on five is a method rather than a foundation.

The practical value of a shared backbone in this field is the same as in pathology or protein structure. A lab with a few thousand cells from an unusual tissue cannot train a network, and fine-tuning a pretrained one turns a study into an analysis. Perturbation prediction matters most, because a model that forecasts the effect of a knockout or a drug from an unperturbed profile would replace experiments that cost a grant. Gene module inference is the task closest to biology, since a model that groups genes by their context has learned something about regulation.

Zeros are also the model's blind spot. A network trained on sparse counts learns to reproduce the sparsity, and imputation that looks plausible can invent expression that no cell contains. Benchmarking on held-out data cannot distinguish a good guess from a good reconstruction when both match the observed distribution. The pretraining corpus is human, so applying the model to mouse data is an extrapolation. A model can also pass a benchmark by memorising the cell lines it trained on, and the paper reports held-out performance rather than a prospective test.

For the field the result is another sign that the transformer is becoming the default architecture for biological matrices. Whether such models produce biological insight rather than convenient predictions is the question that separates a tool from a discovery. A model that has seen 50 million profiles has a prior over what a cell can be, and the prior is the interesting part. Whether a foundation model for cells becomes infrastructure, as a sequence aligner did, depends on whether the field adopts one or builds many.
