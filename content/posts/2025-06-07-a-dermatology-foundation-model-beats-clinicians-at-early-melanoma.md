---
slug: "a-dermatology-foundation-model-beats-clinicians-at-early-melanoma"
title: "A dermatology foundation model beats clinicians at early melanoma"
date: "2025-06-07T15:50:00+08:00"
categories: [technology]
description: "Pretrained on more than two million images from 11 institutions and four imaging modalities, PanDerm reached state-of-the-art results on 28 benchmarks and improved clinician accuracy in three reader studies."
---

Skin disease is diagnosed by looking, which makes it the specialty most exposed to a vision model and the one where the clinical workflow is best understood. A model that reads a dermoscopic image is not new, and a model that reads a patient over time is. The difference is the input: one image is a snapshot, and a series of images is a trajectory that a clinician reads with memory.

PanDerm, reported in *Nature Medicine* on 6 June, is a foundation model pretrained by self-supervised learning on more than two million real-world skin images from 11 clinical institutions across four imaging modalities. The modalities include dermoscopy, clinical photographs and the whole-body images used to track a patient's lesions. Self-supervision matters because dermatology has millions of photographs and few expert annotations, so labels are the scarce input. The corpus spans pigmented lesions, inflammatory disease and rare tumours, so the representation is not specialised to cancer.

The breadth of pretraining is the point. A model trained on one modality learns the appearance of one camera, and a model trained across four learns what a lesion looks like independent of the device. That invariance is what allows a model trained in a hospital to be evaluated in a clinic with a different camera and lamp.

Evaluation covers 28 benchmarks, from skin cancer screening and risk stratification to differential diagnosis of rare conditions, lesion segmentation, longitudinal monitoring and prediction of metastasis. The model reaches state-of-the-art performance on all of them, and often with only ten per cent of the labelled data that competing models need. Ten per cent of the labels is the difference between a model a research group can train and one only a company can.

Three reader studies test the clinical claim. PanDerm outperformed clinicians by 10.2 per cent in early-stage melanoma detection when the comparison used longitudinal images, improved diagnostic accuracy on dermoscopy by 11 per cent, and raised non-dermatologist providers' differential diagnosis accuracy by 16.5 per cent across 128 conditions. The provider comparison carries the largest public health implication, because most skin is looked at by someone who is not a dermatologist.

Longitudinal comparison is where the model has an advantage that a clinician does not. A dermatologist sees a lesion once and compares it with memory or a photograph, while a model can be given the full sequence and asked what changed. Melanoma is where a trajectory helps most, since a lesion that is new is more suspicious than one that has been stable for years.

The gap between a benchmark and a clinic remains. The images come from institutions that photograph lesions systematically, and a general practice camera phone produces something else. Deployment will be judged on whether the model's advantage survives that shift. Reader studies measure a model's effect on a decision rather than its accuracy in isolation, which is the outcome a health system buys.
