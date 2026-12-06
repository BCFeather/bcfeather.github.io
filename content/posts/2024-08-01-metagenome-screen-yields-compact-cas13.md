---
slug: "metagenome-screen-yields-compact-cas13"
title: "Metagenome screen yields compact Cas13 enzymes that edit RNA"
date: "2024-08-01T09:45:00+08:00"
categories: [science]
description: "Screening of metagenomic sequences turns up small CRISPR-Cas13 enzymes that edit RNA in human cells, as reported in *Science*."
---

Cas13 is the RNA-cutting arm of the CRISPR family, and its usefulness in the laboratory is limited by its size. A protein of well over a thousand amino acids is hard to package into a viral vector, and the two lobes that give it its shape cannot be trimmed without losing activity. Smaller versions exist in nature, but the search for them has been guided by sequence similarity to the ones already known. The catalogue is biased towards what has been studied, which is a small fraction of what exists. A gene that sits beside an array is a candidate, and its size can be checked before anything is synthesized.

A screen reported in *Science* on 1 August 2024 stopped relying on that similarity. The authors searched metagenomic databases for genes that sit next to CRISPR arrays, then filtered the candidates by predicted size rather than by resemblance to a reference. The logic is that a CRISPR array needs an effector nearby, and the effector need not look like the ones in the catalogue. A candidate that fails an activity test is not necessarily inactive, since the assay's guide may be the wrong one. Editing efficiency per cell was the measure, not the fraction of transcripts changed.

The screen returned compact enzymes, some roughly half the length of the standard Cas13. The authors expressed a subset in human cells, directed them at RNA targets, and found editing activity that was lower than the canonical enzyme's but measurable, which is the trade a smaller protein is expected to make. A rigid angle would also narrow the range of guide sequences that fit, which is a second cost of compactness. The authors compare the compact enzyme with a canonical one on the same target, which controls for the assay.

Where the size went is the structural question. The candidates lack one of the domains that the canonical enzyme uses to stabilize its guide, and the authors' models suggest that a shorter linker substitutes for it, holding the two lobes at a fixed angle instead of letting them move. A rigid enzyme is a less versatile one and a more packageable one. A vector's capacity is the binding constraint for most RNA therapies, and a smaller gene relaxes it substantially. Dose escalation is the obvious compensation, and it brings its own off-target burden.

For RNA editing the practical gain is delivery. A smaller gene fits into an adeno-associated vector alongside a guide and a regulatory cassette, which is the constraint that has kept Cas13 out of most in vivo work. The authors argue that the loss of activity can be bought back with a higher dose, without demonstrating that in an animal. The transcriptome-wide test is feasible with existing methods, and its absence is the paper's main gap. Fidelity, once measured, would decide whether compactness is a trade worth making in a clinic.
