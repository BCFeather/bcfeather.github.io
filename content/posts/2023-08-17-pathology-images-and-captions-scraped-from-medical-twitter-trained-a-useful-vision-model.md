---
slug: "pathology-images-and-captions-scraped-from-medical-twitter-trained-a-useful-vision-model"
title: "Pathology images and captions from medical Twitter trained a useful vision model"
date: "2023-08-17T09:40:00+08:00"
categories: [science]
description: "OpenPath paired 208,414 pathology images with natural language descriptions, and a model trained on it reached zero-shot F1 scores of 0.565 to 0.832 against 0.030 to 0.481 for a general vision-language model, *Nature Medicine* reports."
---

Computational pathology is limited less by algorithms than by annotations. A slide-level label takes a pathologist hours, the labels are scarce outside a few academic centres, and the images themselves are locked in institutional archives. Histology has a vocabulary that general models do not share, and terms such as cribriform and desmoplastic carry information that a caption written for a general audience would lose.

Clinicians post cases publicly, with descriptions, on platforms that were not designed for research. The authors harvested that material and curated OpenPath, a dataset of 208,414 pathology images each paired with a natural language description, drawn largely from medical Twitter. The contrastive objective pulls matching image-text pairs together and pushes mismatched pairs apart, which is a weak signal that scales with data rather than with annotation quality.

The dataset was then used to train a model in the style of contrastive language-image pretraining, adapted to histology and named PLIP. It learns a shared space for images and text, so that a description can retrieve an image, an image can be classified against a list of diagnoses, and neither task requires task-specific labels. Four external datasets were used for the zero-shot comparison, covering different organs and different scanners, which is the test that a single-institution model fails.

Zero-shot classification across four external datasets gave F1 scores between 0.565 and 0.832, against 0.030 to 0.481 for the general-purpose model that had been applied to pathology before. Training a simple supervised classifier on the learned embeddings added 2.5 per cent in F1 over other supervised embeddings, as *Nature Medicine* reported on 17 August. The improvement over the general model is large in relative terms and modest in absolute terms, and a pathologist reading the same slides would still be more accurate.

Retrieval is the function pathologists would use first. A query by image or by phrase returns similar cases, which is the digital version of asking a colleague, and it works without any label at all. Search by image is the application that requires no validation of accuracy in the diagnostic sense, because the pathologist makes the final judgement.

Consent and provenance are unresolved. The images were public, and public is not the same as consented for training a diagnostic model; the paper does not establish a licensing basis, and hospitals that adopt such a model inherit the question. A model trained on public posts learns the aesthetic of case-sharing, including arrows, annotations and unusual presentations, and that distribution differs from a clinical archive.

The captions are also informal. A tweet describes what the author found interesting, not what a structured report would record, and a model trained on that emphasis will learn the interesting features of a case rather than the diagnostic ones. The next step the field needs is a large, consented, multi-institutional dataset with structured reports, and no such resource exists at the scale of OpenPath.
