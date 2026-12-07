---
slug: "omiclip-reads-a-stained-slide-and-predicts-the-genes-underneath"
title: "OmiCLIP reads a stained slide and predicts the genes underneath"
date: "2025-05-29T11:35:00+08:00"
categories: [technology]
description: "A model trained on 2.2 million paired tissue images and transcriptomes across 32 organs links routine histology to spatial gene expression, and its Loki platform matches 22 competing models on five kinds of task."
---

A pathology slide is cheap, and a spatial transcriptomics experiment is not. The first costs a few dollars and is performed in every hospital; the second costs thousands and is available in a few hundred laboratories. A model that could read gene expression from the image would put molecular information where only morphology exists. A model that recovers even part of the transcriptome from an image would let archived cohorts be reanalysed for molecular signal.

OmiCLIP, reported in *Nature Methods* on 29 May, is trained on 2.2 million paired tissue patches and transcriptomic profiles across 32 organs. Transcriptomes were converted into sentences by concatenating the most expressed gene symbols in each patch, which lets a language-model architecture compare text and image in a shared space. The conversion makes a language model applicable to gene expression, and it discards the counts in favour of a ranked list.

The pairing is the contribution. Spatial transcriptomics provides a barcode per spot, and the Visium platform registers that barcode to a haematoxylin and eosin image of the same section, so the model learns which visual patterns accompany which transcriptional programmes. A pair is only as good as the registration between barcode and pixel, and misalignment would teach a relationship that does not exist.

Five tasks are built on the shared space. Tissue alignment, annotation from bulk RNA or marker genes, cell-type decomposition, retrieval of images by expression and prediction of expression from an image, each of which addresses a step that a pathologist or a biologist performs by hand. Each function replaces a step a biologist performs by hand, and the labour saving is where the value sits. Each function has its own metric, and reporting five of them says more than a single aggregate number.

Evaluation is broad. The Loki platform was compared with 22 state-of-the-art models across five simulations and 19 public plus 4 in-house datasets, and the authors report consistent accuracy and robustness rather than a single best result. Twenty-two competing models is a thorough comparison, and the simulations test whether the ranking survives perturbation of the data.

Prediction from an image is the ambitious function and the one to treat with care. A model can learn that a region looks like hepatocytes and predict liver genes without learning the regulatory programme that makes it so, and the prediction degrades on tissue types absent from training. A model predicting genes from morphology learns a correlation that holds in the training distribution, and a new tissue tests whether it learned biology.

The practical use is triage. A slide that the model flags as transcriptionally unusual can be sent for the expensive assay, and a cohort that already has images can be reanalysed for molecular signal, which is a way to extract new information from archived material. Whether a surrogate is accurate enough for a clinical decision is the question the next few years will answer. Assay cost is what limits spatial transcriptomics to a fraction of the samples that could benefit, and a cheap surrogate changes that arithmetic.
