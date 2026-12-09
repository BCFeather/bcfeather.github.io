---
slug: "a-pathology-foundation-model-trained-on-60530-slides-travelled-to-24-hospitals"
title: "A pathology foundation model trained on 60,530 slides held up in 24 hospitals"
date: "2024-09-07T09:20:00+08:00"
categories: [science]
description: "One encoder pretrained on 60,530 whole-slide images beat task-specific models by up to 36.1 per cent, with the largest gains on slides from unfamiliar scanners."
---

Histopathology remains the reference standard for a cancer diagnosis, and the reading of a slide is still a human task performed thousands of times a day in every hospital. Machine learning has been applied to it for a decade, usually one question at a time: grade this prostate biopsy, count mitoses in this breast section, predict survival from this colorectal block. Each dedicated model is trained on one hospital's slides and validated on the same distribution, so a change of scanner or of staining protocol degrades it. That fragility is why pathology has resisted general-purpose models.

The CHIEF model reported in *Nature* on 4 September was trained on 60,530 whole-slide images drawn from 19 anatomical sites, with 44 terabytes of high-resolution data behind the pretraining. Two objectives ran together: an unsupervised pass that learned tile-level features without labels, and a weakly supervised pass that learned whole-slide patterns from slide-level diagnoses. The combination is what lets one set of weights serve detection, origin identification, molecular profiling and prognosis. Pretraining on that scale separates a foundation model from a task model, since the encoder must see enough variation in staining, scanner optics and tissue architecture to treat those variations as noise rather than signal.

Validation came from 19,491 whole-slide images in 32 independent slide sets collected at 24 hospitals and cohorts across several continents. Against the best task-specific models, CHIEF improved accuracy by as much as 36.1 per cent, and the margin was largest on slides digitised with unfamiliar scanners or prepared with unfamiliar protocols. The gain on out-of-distribution slides is the result to watch, since that is where earlier pathology models lost their edge.

Cancer cell detection, tumour origin, molecular profile, prognosis: four tasks that used to need four models and four labelled datasets now share one encoder. A hospital that adopts the encoder can fine-tune it on a few hundred of its own slides rather than tens of thousands, which is the practical difference between a research result and something a laboratory can use. The molecular task is the more surprising one, because predicting a mutation from morphology implies that genotype leaves a visible trace in tissue architecture.

Scepticism is warranted on two counts. Weakly supervised pretraining inherits the label noise of the slide-level diagnoses it learns from, and a model that predicts prognosis can absorb the treatment patterns of the cohorts it saw. Reporting a headline gain over specialised models trained on far less data also flatters the newcomer.

What the work establishes is a template. Digital pathology has an enormous archive of slides and a shortage of pathologists in many health systems, so a general encoder that transfers across scanners and populations is worth more than another point of accuracy on one benchmark. Whether it survives a provincial laboratory's staining is the next test. Adoption also depends on compute, and inference on a whole slide takes seconds on a graphics card many laboratories already own.
