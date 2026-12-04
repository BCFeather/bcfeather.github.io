---
slug: "a-foundation-model-reads-spatial-proteomics-without-labels"
title: "A foundation model reads spatial proteomics without labels"
date: "2026-09-18T08:30:00+08:00"
categories: [science]
description: "VirTues learns marker-aware representations of multiplexed tissue images from a single pretrained backbone, and its biomarkers predicted response to chemo-immunotherapy in triple-negative breast cancer better than clinical stratification."
---

Multiplexed imaging produces a tissue section in which twenty or forty proteins are visible at once, and the analysis of that data has been task-specific: a model for cell segmentation, another for cell typing, another for patient stratification. A foundation model trained once and reused across those tasks is the alternative, and one has now been demonstrated on spatial proteomics. A pathologist reading the same section does all of it at once, and the gap between that and a pipeline of separate models is the gap the work tries to close.

The model is called VirTues, and it learns representations at several scales at once: markers, cells, niches and tissue architecture. Training uses multiplexed imaging with its marker identities as supervision, so the network learns what a marker means in context instead of learning a single downstream label. Training on marker identities instead of on diagnoses is what makes the representation transfer, since a channel means the same protein in every panel that includes it.

Because the backbone is shared, the same weights support marker reconstruction, cell segmentation and typing, niche annotation and biomarker discovery. Zero-shot annotation across panels and datasets is the capability that matters, since a clinical laboratory rarely has the panel a model was trained on. Marker reconstruction is the check on that claim, because a representation that can regenerate the missing channel has learned the panel's structure rather than a shortcut.

The clinical test was triple-negative breast cancer. Biomarkers derived from the model predicted response to chemotherapy plus anti-PD-L1 therapy, and stratified disease-free survival in an independent cohort. They outperformed biomarkers derived from the same data by conventional means and the stratification schemes used in current practice. A pathology department's own scanner and staining protocol are the conditions a generalist model meets first, and cross-dataset annotation is the test that reflects them.

That comparison is the strong part of the result. A model that beats a clinical variable is useful, and a model that beats an optimized biomarker built from its own training data suggests the representation is capturing something the hand-crafted features miss. The margin was modest in absolute terms, which is what a biomarker for an immunotherapy response looks like when the treatment benefit is itself heterogeneous.

Spatial information is why. A tumour's behaviour depends on which immune cells are inside it, which sit at its margin and which are excluded, and a representation that ignores position cannot express those differences. The multi-scale design makes position part of the feature. Niche-level features also carry information that a cell-level average destroys, which is why the multi-scale design earns its complexity.

Limitations are the usual ones for foundation models. The panels available for training are uneven, so markers that appear in few datasets are poorly represented, and the model's confidence on an unseen panel is not calibrated. Prospective validation in a trial is the step that would establish clinical value, and retrospective cohorts supply weaker evidence. The panels used for training are also weighted towards tumours, so a model applied to inflammatory or fibrotic tissue is extrapolating. What the field needs next is a common benchmark. Every group reports on its own cohort with its own panels, and a shared set of sections with held-out clinical outcomes would let two foundation models be compared on the same terms, which is how the image-recognition field settled its arguments.
