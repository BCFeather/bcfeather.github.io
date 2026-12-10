---
slug: "stereo-seq-v2-reads-total-rna-in-archival-paraffin-blocks"
title: "Stereo-seq V2 reads total RNA in archival paraffin blocks"
date: "2025-08-29T15:08:00+08:00"
categories: [science]
description: "Random-primer capture brings single-cell spatial transcriptomics to formalin-fixed paraffin sections, recovering non-polyadenylated RNA and immune receptor sequences from stored clinical tissue."
---

Spatial transcriptomics has been built around fresh tissue, because the standard chemistry captures messenger RNA by its polyadenylated tail and because fixation degrades what it does not cross-link. Pathology archives, which hold the tissue that clinical questions are actually about, have therefore been out of reach, and the studies that spatial methods serve have been designed around what the methods could accept.

A paper in *Cell* on 28 August 2025 describes a method that reaches them. Stereo-seq V2 uses random primers to capture and sequence RNA in situ on formalin-fixed, paraffin-embedded sections, and it retains single-cell resolution on tissue that was fixed years before anyone thought of the experiment.

Random priming is the change that matters. Capture no longer depends on the poly(A) tail, so the method reads total RNA, which includes ribosomal RNA, non-coding transcripts and the partially degraded fragments that fixation leaves behind, and it covers the gene body evenly rather than piling reads at the end where the tail used to be. Even coverage raises the signal from marker genes, lifts the fraction of non-polyadenylated RNA that can be profiled, and brings immune receptor repertoires into view, which targeted probes handle badly because the sequences are so diverse.

Two demonstrations carry the claim. In sections of triple-negative breast cancer the authors identify tumour-specific alternative splicing events, a class of feature that requires reading across exon boundaries rather than counting transcripts per gene. In a mouse model of tuberculosis infection they followed gene expression over time and space in granulomas, which is the kind of question that needs cell-level resolution and a tissue that can be sectioned repeatedly.

The clinical case follows. Blocks stored for years, with outcome data attached, become a resource for spatial study, and retrospective cohorts can be interrogated without new consent for new tissue. A comparison is owed to the established method for archival material, since immunohistochemistry and in situ hybridization read a handful of targets on the same blocks at similar resolution; the value of the new approach is the number of targets rather than the sharpness of the image.

Limits are the ones that come with any archival method. Fixation is not uniform across hospitals, degradation varies with the age of the block, and sensitivity will therefore differ between specimens in ways that are hard to control, so comparing a 1995 block with a 2020 block is not a controlled experiment. Even so the shift is substantial: spatial transcriptomics has been a technique for prospective studies built around it, and a method that works on paraffin makes it a technique for the archive, where the questions and the samples already exist.

A second comparison is owed, this one to single-cell sequencing of dissociated tissue. Dissociation recovers whole transcriptomes from individual cells and loses the arrangement, which is the information spatial methods exist to supply, so the two are complements rather than rivals. The point of reading paraffin is to have both on material that a hospital already holds, and the archive is large enough that the number of questions it can answer is a function of the method rather than of the specimens.
