---
slug: "alphagenome-predicts-regulatory-effects-across-a-megabase-at-base-pair-resolution"
title: "AlphaGenome predicts regulatory effects across a megabase at base-pair resolution"
date: "2026-01-28T20:10:00+08:00"
categories: [science]
description: "A single sequence model takes a megabase of DNA as input and predicts transcription, accessibility, contacts and splicing at base-pair resolution, matching or beating the best external models in twenty-five of twenty-six variant evaluations, the group reports in *Nature*."
---

Variant effect prediction has carried an arithmetic constraint for a decade. A model that reads a long stretch of DNA loses the resolution to place a change at one base, and a model resolved to the base pair cannot see the enhancer a hundred kilobases away. Non-coding sequence is read at both distances inside the same cell, in the same nucleus, so every model paid for one scale with the other. The choice of window became a choice of question, and papers that compared models were often comparing windows.

A unified model reported in *Nature* on 28 January takes 1 megabase of DNA as input and predicts thousands of functional genomic tracks at single-base-pair resolution. The tracks cover gene expression, transcription initiation, chromatin accessibility, histone modifications, transcription factor binding, chromatin contact maps, and splice-site usage with the coordinates and strength of splice junctions. Human and mouse genomes were both used in training, and the release includes tools for producing track and variant predictions from sequence.

The benchmark figure is 25 of 26. Across evaluations of variant effect prediction the model matched or exceeded the strongest external models available, a result that matters because an evaluation set is a set of disagreements. A model that wins on one assay and loses on the next cannot arbitrate between them, and the disagreements are where the biology is contested. Where a variant sits in a regulatory element, the score arrives with the modality through which it acts, so the output is a set of tracks rather than a single number.

Mechanism is where the design shows. Scoring every modality in one pass lets a single variant be followed from a distal element through a promoter contact to a change in initiation, and the authors demonstrate the point on variants near the *TAL1* oncogene, where the combination of tracks recovers an explanation that any one assay would have delivered in fragments. The claim is narrower than it sounds: the outputs, read together, are consistent with one mechanism, which is what a model can offer.

Limits belong to the benchmark. Comparisons are in silico, against other models rather than against measured assays, and the twenty-sixth evaluation is a reminder that the margin at the top is thin. One megabase is a window, so contacts that form across a chromosome arm stay outside it. Training distributions decide which cell types are served well, and a track predicted for a sparsely represented tissue is a prediction about that tissue.

What would settle the question is prospective use. Variants scored before a massively parallel reporter assay or a pooled CRISPR screen is run, in cell types the model saw rarely, would test whether a score transfers to a laboratory. Clinical variant interpretation is the nearer application, since a non-coding variant of uncertain significance is the case this model was built for, and the standard there is not the model's own benchmark.
