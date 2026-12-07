---
slug: "neanderthal-segments-flag-where-recessive-mutations-hide-in-the-genome"
title: "Neanderthal segments flag where recessive mutations hide in the genome"
date: "2026-10-31T15:10:00+08:00"
categories: [science]
description: "Recessive deleterious mutations should raise archaic ancestry rather than deplete it, and a classifier trained on simulations of that signal marks 3 to 9 per cent of the genome in seven non-African populations as enriched for them."
---

Dominance is the hard part of selection genetics. A deleterious mutation that acts only when homozygous is invisible to methods that measure average effects, and the standard approaches to detecting it cannot easily separate dominance from the overall strength of selection. A group at the University of Michigan has turned to an indirect signal, the distribution of Neanderthal ancestry.

The logic is a contrast between two modes of selection. If deleterious mutations act additively, selection removes them from the genome and the archaic segments that carry them are purged with them. If they act recessively, archaic segments can be favoured instead, because a segment from a diverged population brings alleles that are unlikely to be paired with another copy, so heterosis outweighs the recessive cost and ancestry accumulates.

Simulations confirm that the effect is strong enough to detect. The authors modelled human demography with Neanderthal introgression and showed that recessive deleterious mutations increase introgressed ancestry in the absence of positive selection, which inverts the direction of the standard expectation.

That inversion became a classifier, and its training set is a simulation rather than a labelled catalogue, so the method borrows its power from demography. DominL is trained on simulated genomes and identifies megabase-scale windows enriched for recessive mutations, with accuracy that is highest in exon-dense regions, which is where a recessive coding variant would do its damage.

Applied to the 1000 Genomes Project, the classifier marks roughly 3 to 9 per cent of the genome as enriched in seven non-African populations, and most of the high-confidence windows are shared across them. The regions show the expected signatures: weakened background selection, depletion of runs of homozygosity, and enrichment of variants associated with non-additive trait effects.

Power is highest where dominance effects leave their strongest imprint, which is in regions dense with exons and therefore with coding variants. Genes in those windows cluster around metabolic and immune functions. The authors present this as consistent with the recessive interpretation rather than as proof of it, and they note that the classifier's resolution is megabase scale, which is coarse for identifying a specific locus.

The approach is indirect, and its assumptions matter as much as its confidence intervals. DominL depends on the simulated demographic model and on the introgression history it encodes, so populations with different archaic histories would need their own training, and the method cannot detect recessive mutations in regions where archaic ancestry is absent. Whether the same trick works for Denisovan ancestry, which is sparser and concentrated in Oceania and East Asia, is unaddressed. For medical genetics, the map has a practical use. Regions enriched in recessive variants are where a single copy of a rare allele is unlikely to be harmful and two copies are, which is the pattern that consanguinity and population isolates expose. The authors argue that their windows give a guide to where recessive effects should be looked for first, and the shared signal across populations suggests the guide is portable between them.
