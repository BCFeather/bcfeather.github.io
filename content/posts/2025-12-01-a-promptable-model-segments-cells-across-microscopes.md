---
slug: "a-promptable-model-segments-cells-across-microscopes"
title: "A promptable model segments cells across microscopes"
date: "2025-12-01T09:00:00+08:00"
categories: [technology]
description: "CellSAM pairs a cell detector with the Segment Anything Model and reaches human-level segmentation of mammalian cells, yeast and bacteria across imaging modalities without retraining."
---

Counting cells is the first measurement in most imaging experiments and the one that resists automation. A nucleus is easy to see and hard to delimit, since the boundary depends on focus, staining and the neighbour pressing against it. Every laboratory therefore trains a model on its own images and every model dies when the microscope changes. A mask is the input to every downstream measurement, so an error at this step propagates into the biology.

A model reported in *Nature Methods* on 1 December aims at the general case. CellSAM builds on the Segment Anything Model, which segments an object given a prompt, and adds a detector called CellFinder that proposes the prompts automatically. The detector finds cell centres and the segmentation model turns each centre into a mask. Prompts are points or boxes, which is why a detector is a natural front end for a promptable segmenter.

Division of labour is what makes it work. A detector is good at deciding that something is a cell and bad at drawing its edge, and a promptable segmenter is the reverse. Pairing the two gives a pipeline that needs no retraining and no per-experiment tuning, which is the property a shared tool requires. The trade is that a detector can miss a cell, and a missed cell is invisible to the segmenter downstream.

Evaluations span mammalian cells, yeast and bacteria across several imaging modalities. Performance reached the level of human annotators, and the model retained strong zero-shot behaviour on datasets it had never seen. A handful of examples improved it further through few-shot prompting. Bacteria are the hardest case in the set, since they are small, faint and often crowded. Fine-tuning on a few masks recovers most of the gap, and that is the pattern the field now expects from fine-tuning.

Annotation is the bottleneck the field has lived with for a decade. A postdoc who spends a week drawing boundaries produces a dataset that covers one cell type under one protocol, and the dataset is obsolete when the project ends. A model that generalises converts that week into a prompt. A shared tool standardises comparisons between laboratories, which is worth more than a point of accuracy.

Failures are the ones a segmentation model always has. Dense tissue with touching nuclei is where boundaries blur, and dividing cells change shape while the detector watches. Three-dimensional stacks are a harder problem than the two-dimensional images the model was trained on. A three-dimensional image would need a detector that works in depth, and the paper does not claim one.

Deployment as a public service matters more than the benchmark. A laboratory without a machine learning group can send images to a web address and receive masks, and the field gains a common baseline for comparison. The paper is a methods paper, and the deployment is what will decide whether it is used. A public endpoint is easy to run and hard to maintain, and maintenance decides whether it lasts.
