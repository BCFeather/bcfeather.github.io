---
slug: "a-perturbation-screen-sorts-the-proteins-that-choose-where-a-transcript-ends"
title: "A perturbation screen sorts the proteins that choose where a transcript ends"
date: "2024-06-25T15:40:00+08:00"
categories: [science]
description: "CPA-Perturb-seq perturbed 42 cleavage and polyadenylation regulators with a single-cell readout, mapped polyA site usage across the transcriptome and identified modules of co-regulated sites including intronic ones."
---

Most mammalian genes have several sites where the transcript can be cut and polyadenylated, and the choice changes the protein and its stability. A paper in *Cell* screens the machinery that makes the choice. Alternative polyadenylation changes the length of the untranslated region, and the length sets how many microRNAs can bind. A polyA site is chosen by the cleavage complex, and the choice is coupled to transcription and to splicing. A shift towards a proximal site is a shift that shortens the transcript, and the shortening is a common signature of activation.

Perturbing 42 regulators of cleavage and polyadenylation one at a time in pools of cells and read the three prime end of every transcript. A pooled screen with a single-cell readout scales a question that had been done gene by gene. An intronic site produces a short transcript that is often degraded, and a shift towards it lowers protein output. A module of sites that responds to one factor is a module with a shared sequence or a shared position. A screen of this size needs a robust statistical framework, and the authors built one for the site level.

Each perturbation shifted a defined set of sites, and the sets cluster into modules that respond to different parts of the machinery. Modules are the useful output, since a module is a hypothesis about a complex. The screen used a pooled library of guides and a single-cell readout, so each cell carried one perturbation and its own transcriptome. The screen is a resource for anyone who studies a gene whose isoform ratio matters, and the ratios matter in immunology.

Intronic sites are regulated by components of the nuclear RNA life cycle, including ones that have nothing to do with the cleavage complex itself. A coupling between processing and export is the kind of link a screen finds and a hypothesis test confirms. Clustering the sites by response gave modules that correspond to known complexes, which is a validation of the approach. The readout is three prime counting, so a shift in site usage is a shift in the distribution of ends across the gene.

Shortening of the three prime untranslated region is a hallmark of proliferating cells and of cancer, and a map of the regulators is a map of that phenotype. A phenotype with a parts list is a target. Knockdown of a nuclear export factor shifted a module of intronic sites, and the coupling is the novel finding. A perturbation screen with a single-cell readout recovers the heterogeneity that a bulk assay averages away.

The screen is in one cell line with a specific readout, and the modules may differ in another tissue. A map drawn in a dish is a first edition. The data are deposited and the analysis code is available, and the framework is the reusable part.

Data and framework are public, and the perturbation framework can be extended to other regulators. An extensible design is worth more than the result it produced.
