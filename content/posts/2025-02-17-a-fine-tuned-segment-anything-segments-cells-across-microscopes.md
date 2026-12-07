---
slug: "a-fine-tuned-segment-anything-segments-cells-across-microscopes"
title: "A fine-tuned Segment Anything segments cells across light and electron microscopes"
date: "2025-02-17T15:05:00+08:00"
categories: [technology]
description: "Microscopy users can now outline and track structures with a foundation model retuned for light and electron images, delivered as a napari plugin that covers interactive and automatic annotation."
---

Segmenting objects in microscopy images is the step that stands between an experiment and a number, and it has resisted automation for as long as the field has produced images. Thresholds fail on uneven illumination, classical machine learning needs hand-crafted features, and a network trained on one microscope rarely transfers to another. Every new instrument therefore brought its own pipeline, its own labels and its own months of tuning.

Segment Anything for Microscopy, described in *Nature Methods* on 12 February, takes a general vision model trained on natural photographs and fine-tunes it for light and electron microscopy. The retuning is the contribution: a model that has seen cats and street signs does not know that a cell boundary is a thin, low-contrast curve that continues under a neighbouring cell. Thin membranes, touching nuclei and faint puncta are the cases that break a model trained on photographs.

The tool ships as a plugin for napari, the Python image viewer that many microscopy groups already use. Interactive segmentation lets a user click on an object and accept or correct the proposed mask, automatic segmentation runs the model over a whole volume, and tracking follows objects across time in multidimensional data. A stack of planes, a time series and a multi-channel acquisition can all be handed to the same model, which is what a working microscope produces.

Human-in-the-loop design is what makes the output usable. A biologist can annotate a hundred cells in the time a full manual segmentation of one field would take, and the corrections become training data for a specialised model, so the generalist acts as a starting point rather than a final answer. The correction loop also gives a laboratory a way to build a specialist model from a few dozen clicks.

Domain shift explains why fine-tuning was necessary. Electron micrographs are grayscale, noisy and have contrast that comes from heavy-metal staining, while light micrographs vary with fluorophore, exposure and optical sectioning. A model that handles that range without per-dataset training removes a task that has consumed months in individual laboratories. Groups without a machine-learning engineer are the main beneficiaries, because the plugin installs into software they already use.

Limitations run along the usual lines for foundation models. Performance on structures unlike anything in the tuning set, such as dense neuropil or highly textured tissue, still needs assessment, and the evaluation covers a limited number of modalities. Automatic mode can propagate an error across a volume without a user noticing, which puts the burden back on quality control. Segmentation quality has to be reported in the paper as well, and a number that depends on a model version is harder to defend than one that depends on a threshold.

A shared model for microscopy changes the economics of image analysis. Instead of a bespoke pipeline per project, a group can start from a model that already segments, correct it where it fails, and spend its effort on the biology. Whether one model can carry that role across the whole range of instruments is the question the next release will answer. If it can, image analysis moves from a project of its own to a step in the protocol.
