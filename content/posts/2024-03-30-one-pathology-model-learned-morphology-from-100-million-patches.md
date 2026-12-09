---
slug: "one-pathology-model-learned-morphology-from-100-million-patches"
title: "One pathology model learned morphology from 100 million patches"
date: "2024-03-30T10:50:00+08:00"
categories: [science]
description: "Pretrained on more than 100 million image patches from over 100,000 diagnostic slides, a self-supervised model called UNI beat earlier encoders across 34 computational pathology tasks, the authors report in *Nature Medicine*."
---

Pathology still runs on a microscope and a trained eye, and the digitised slides that now fill archives hold far more information than any one reader can extract. Computational pathology tried to mine them with encoders pretrained on photographs of cats and landscapes, which capture edges and textures that have little to do with tissue. Training on histology itself, at a scale that forces a model to learn morphology, is the alternative.

UNI was pretrained on more than 100 million image patches drawn from over 100,000 slides stained with haematoxylin and eosin, covering 20 major tissue types and more than 77 terabytes of data. Pretraining was self-supervised, so no pathologist labelled any of it. The model was then evaluated on 34 tasks spanning diagnosis, subtyping and biomarker prediction. Scale is what separates UNI from earlier histology encoders, which trained on a few thousand slides and generalised poorly outside the tissue they saw.

Across those tasks UNI beat earlier state-of-the-art models, and it showed capabilities the field had been missing: a classifier that works regardless of magnification, slide-level classification from a handful of labelled examples using class prototypes, and generalisation to 108 cancer types in the OncoTree taxonomy. Each speaks to the practical problem, which is that a hospital has thousands of slides and a few dozen annotated cases. Few-shot classification is the capability that matters most in a hospital, where a new tumour type arrives with a handful of examples and a deadline.

Data efficiency is the point of a foundation model in this setting. A lab that wants to classify a rare tumour has no chance of training a network from scratch, and fine-tuning a general encoder on a few examples turns an impossible project into a week of work. One encoder supports many tasks, so the cost of pretraining is amortised across a department rather than charged to a single study.

Pretraining data came from a limited set of institutions, and a model learns the stains, scanners and patient mix of what it saw. Performance on slides from a hospital with different preparation is the test that decides deployment, and the paper reports internal and public benchmarks rather than prospective use. Interpretability is unresolved as well: an encoder that outputs a probability does not tell a pathologist where to look. Stain variation between laboratories is the classic failure mode of computational pathology, and a model trained on one institution's colour balance can learn the institution instead of the disease.

For the field the result marks a change in how models are built, from task-specific networks to a shared backbone that a lab adapts. The next step is regulatory, since a device that generalises across tasks is harder to clear than one that performs a single measurement. Pathology has the advantage of a digital archive and a shortage of pathologists, which together make automation worth paying for. Reimbursement follows only when a model's output changes a decision, and the tasks where that happens are the ones with a defined action attached.
