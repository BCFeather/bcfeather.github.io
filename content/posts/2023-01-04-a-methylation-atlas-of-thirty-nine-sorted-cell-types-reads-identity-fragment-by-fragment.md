---
slug: "a-methylation-atlas-of-thirty-nine-sorted-cell-types-reads-identity-fragment-by-fragment"
title: "A methylation atlas of thirty-nine sorted cell types reads identity fragment by fragment"
date: "2023-01-04T09:20:00+08:00"
categories: [science]
description: "Deep whole-genome bisulfite sequencing of 39 cell types sorted from 205 healthy tissue samples gives a human methylome reference in which replicates of the same cell type agree to better than 99.5 per cent."
---

DNA methylation is the most stable mark a cell carries, which makes it useful for answering a question that transcriptomes answer badly: what is this cell, and where did it come from. The reference data have been the weak point. Most atlases were built from cultured cell lines, which drift in culture, or from tissue blocks, which are mixtures of cell types whose proportions nobody measured.

A paper in *Nature* replaces both with sorted cells. The authors profiled 39 human cell types purified from 205 healthy tissue samples, using deep whole-genome bisulfite sequencing rather than arrays or reduced-representation methods. Depth matters here because the analysis works at the level of individual fragments, so a region can be read as a pattern of methylated and unmethylated reads rather than as an average over a population. Markers were chosen for that property, not for how well they behave on an array.

Robustness is the first finding: replicates of the same cell type from different donors were more than 99.5 per cent identical, which says that the methylation programme of a cell type survives the variation between people, between biopsies and between the days a sample spent in transit. A margin that wide is enough to name a cell type from one sample. A margin that wide is enough to name a cell type from one sample. Unsupervised clustering of the atlas recovered the main branches of tissue ontogeny and flagged patterns that appear to have been retained since embryonic development.

Where the informative positions sit is the second finding. Loci that are uniquely unmethylated in one cell type tend to fall in transcriptional enhancers and to contain binding sites for the transcription factors that define that lineage, which is what a reader would hope for and what makes the atlas usable for annotation. Loci that are uniquely hypermethylated are rare, and they cluster at CpG islands, at Polycomb targets and at CTCF binding sites, a distribution that points towards a role in shaping which chromatin loops a cell type can form.

Practical uses follow directly. A bulk tissue sample can be decomposed into cell-type proportions by fitting its fragment-level pattern against the atlas, which turns an unmeasured mixture into an estimate with an error bar. Plasma DNA, urine sediment and biopsy material are all mixtures of this kind, and a reference with sorted rather than cultured cells removes a bias that has been hard to quantify. Two laboratories profiling the same tissue should now land on the same proportions, which is the property a clinical test needs before it can be validated.

Limits are those of any atlas. Thirty-nine types is a fraction of the several hundred a body contains, donors are few relative to the diversity of humanity, and sorted cells have passed through dissociation, which leaves its own mark. The dataset is a reference to be extended rather than a finished map.