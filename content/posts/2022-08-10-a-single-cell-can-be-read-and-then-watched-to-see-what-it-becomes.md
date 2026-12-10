---
slug: "a-single-cell-can-be-read-and-then-watched-to-see-what-it-becomes"
title: "A single cell's transcriptome can be read without killing it, and the cell then followed to see its fate"
date: "2022-08-10T10:03:00+08:00"
categories: [science]
description: "Live-seq extracts RNA through fluidic force microscopy while keeping the cell alive, linking a macrophage's baseline transcriptome to its response to lipopolysaccharide and ranking genes by their effect."
---

Single-cell transcriptomics reads a cell by dissolving it, which gives a snapshot and ends the story. A snapshot cannot say what the cell did next, and the next step is where most biology happens. A method that reads a cell and leaves it alive turns a snapshot into an opening scene. A snapshot also cannot say which of two identical cells will respond to a drug, which is the question a clinician asks.

Live-seq uses fluidic force microscopy to extract RNA from a cell through a narrow probe, taking a small enough volume that the cell survives. The extraction is gentle enough that growth, functional responses and a whole-transcriptome read-out remain comparable to untouched cells. The proof is in the benchmarking, since a method that perturbs what it measures is useless. A probe that extracts a fraction of the cytoplasm leaves the cell enough to keep going, the design constraint.

Individual macrophages were profiled before and after lipopolysaccharide stimulation, which links a baseline state to a response in the same cell. They did the same with adipose stromal cells before and after differentiation, which links a state to a fate. A trajectory measured in one cell is a trajectory rather than an average.

Recorder mode is the other use: transcriptomes are registered first, and the cells are then followed by time-lapse imaging. That design allowed an unsupervised, genome-wide ranking of genes by their ability to explain heterogeneity in the response. Basal Nfkbia expression and cell cycle state came out as determinants, and both were validated experimentally. A recorder design requires the transcriptome to be read before the behaviour, which inverts the usual order of an experiment.

The volume extracted is small, so a cell with little RNA gives a shallow profile, and a small cell is harder to probe than a large one. Throughput is low compared with droplet-based methods, which is the price of keeping the cell alive. A study that needs thousands of cells will not use this method. A low throughput method is a method for a question with few cells, and immunology has many such questions.

State and fate are the questions: which stem cell will differentiate, which T cell will respond, which tumour cell will survive a drug. A baseline profile that predicts a future is a biomarker, and a method that pairs the two in one cell is how such a biomarker is found. The paper supplies the pairing. A baseline profile that predicts a future is a biomarker, and a biomarker needs a threshold.

Longitudinal measurement is what Live-seq makes possible, turning single-cell sequencing from an endpoint into a series, and longitudinal measurement is what a causal claim needs. The cell is its own control, which removes the variation that pooling always adds. The method is slow and the questions it can answer are the ones worth the slowness. A cell that is its own control removes the variation that pooling adds, and that variation is often the effect being studied.
