---
slug: "fetal-atlas-maps-the-spacing-rules-of-open-chromatin"
title: "817,740 fetal cells reveal which motif spacings open chromatin"
date: "2026-04-15T09:05:00+08:00"
categories: [science]
description: "A single-cell atlas of chromatin accessibility across 12 fetal organs gives sequence models enough data to separate strict motif arrangements from flexible ones, the group reports in *Nature*."
---

Enhancers open chromatin when a set of transcription factors binds at the right distance and in the right order, and the rules behind that cooperation have been argued mostly from synthetic reporters built one motif at a time. A catalogue of which elements are open in which human cell, early enough in development to matter, has been the missing half of the argument.

The Human Development Multiomic Atlas, reported in *Nature* on 8 April 2026, profiles chromatin accessibility and gene expression in the same single cells, so an open element can be tied to the gene it regulates without inferring the pairing from proximity along the chromosome.

Its scope runs to 817,740 fetal cells drawn from 12 organs and sorted into 203 cell types, and it annotates more than a million candidate cis-regulatory elements, many of which drove expression in an organ-specific pattern when tested in a transgenic embryo. Sequence models trained to predict accessibility from the surrounding DNA recovered a lexicon of motifs, including composite motifs whose behaviour depends on how their parts are arranged.

Arrangement carries rules of two kinds. Hard syntax demands a precise spacing and orientation between two motifs, and shifting either one removes the predicted accessibility, while soft syntax tolerates flexible spacing and still predicts an open element. A third class of motif appears in every cell type and lowers accessibility, which points to repression written into the sequence rather than recruited later by a factor.

Fetal tissue fixes the atlas to a developmental window and to the organs that could be collected, and a model learns what its training distribution contains. A predicted effect of a variant stays a hypothesis about a cell type, even where the same model performs well on held-out chromosomes, and the enhancer assays reach a fraction of the million elements. Accessibility is itself a proxy for regulatory activity rather than a measurement of transcription.

Variant interpretation is where the resource pays off, since a non-coding variant that disrupts a hard-syntax motif acquires a mechanism for its association signal, and the direction of the predicted effect can be checked against expression in the same cells. Testing a sample of those predictions in the cell types where a disease appears is the work the atlas makes possible, and the tools it releases are built for that second stage rather than for the first.