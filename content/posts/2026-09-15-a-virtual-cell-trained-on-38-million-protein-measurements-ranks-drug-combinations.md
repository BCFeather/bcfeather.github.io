---
slug: "a-virtual-cell-trained-on-38-million-protein-measurements-ranks-drug-combinations"
title: "A virtual cell trained on 38 million protein measurements ranks drug combinations"
date: "2026-09-15T10:10:00+08:00"
categories: [science]
description: "ProteinTalks learns from time-resolved proteomes of perturbed breast cancer lines and carries its predictions from cell lines into patient organoids and biopsies."
---

Drug discovery screens measure a single endpoint at a single time, and the proteome responds to a compound in a sequence that a viability readout flattens. Models that predict which combination will work have therefore been trained on outcomes rather than on mechanism, which limits them to the compounds and cell lines already in their training set.

ProteinTalks, described in *Nature* on 9 September 2026, was built from more than 38 million time-resolved protein-abundance measurements taken from breast cancer cell lines under systematic perturbation. The scale matters less than the shape of the data: each perturbation is a trajectory, and the model is pretrained on how proteins move between states rather than on which state a cell ended in.

A latent representation of a proteome in motion supports the downstream tasks the group reports, and they cover the sequence a discovery programme runs through. The model predicts efficacy and synergy for drug pairs, proposes combinations that were not in the training set, flags proteins associated with resistance, and ranks candidate compounds for testing in a patient's own organoid.

Transfer is the claim that separates this from a cell-line model. Performance held when the model moved to patient-derived organoids and to clinical biopsy material, which are the two settings where a prediction would have to survive to be useful, and it exceeded the benchmark implementations the authors selected under their own protocols.

Cell lines carry the mutations of a cell line, and a proteomic trajectory measured in one laboratory's protocol inherits that protocol. The comparisons are against benchmarks chosen by the authors, and the tasks are the ones the consortium could label, so a programme built around a target outside that set starts from a model with no evidence behind it. Abundance is also not activity, since a protein present at an unchanged level can still be switched by phosphorylation.

Where the design points is a shift in what a screen produces. A proteomic trajectory from a handful of doses and times gives the model a trajectory to compare against, which is cheaper than the cell-by-cell phenotyping that image-based screens require and richer than a dose-response curve. The next trial of the method would be prospective, with the model choosing which combinations enter a validation round and the outcome kept out of its hands until the round closes.