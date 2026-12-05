---
slug: "a-single-assay-reads-chromatin-and-splicing-in-the-same-frozen-cell"
title: "A single assay reads chromatin and splicing in the same frozen cell"
date: "2025-07-22T17:45:00+08:00"
categories: [science]
description: "Combining isoform sequencing with an accessibility assay in frozen cortex showed that two cells of the same type can splice differently, and that chromatin state predicts which."
---

A cell's identity has been read three ways: by the genes it transcribes, by the DNA it leaves open, and by the isoforms it actually produces. Each measurement has usually been made in a different experiment, on a different piece of tissue, and the three have been reconciled by assumption. Frozen human brain, the tissue most often banked and least often fresh, made the reconciliation harder still.

A method called ScISOr-ATAC was built to read isoform-level RNA and chromatin accessibility in the same single cell from frozen tissue, and applied to human and rhesus macaque cortex. The work appeared in *Nature Biotechnology* on 22 July 2025. Each nucleus yields a transcriptomic read, an isoform call and an accessibility profile at once, and the pairing is what allows a claim about coupling to be made cell by cell instead of inferred from population averages.

Cells were sorted into four previously defined states according to whether their transcriptome and chromatin accessibility moved together or apart for a given gene. Within a single cell type, splicing patterns differed between states, so two excitatory neurons with the same marker genes could produce different isoforms of the same transcript.

The regional comparison added a second layer. Some excitatory neuron subtypes in macaques showed splicing and accessibility that depended on which cortical area they came from, a positional signature carried in the same cell rather than averaged over a region. A position carried inside a subtype is a stronger claim than a difference between bulk samples, because it locates the variation within a cell class rather than between the mixtures a dissection produces.

Between species the two modalities diverged independently. A gene whose chromatin had changed little between macaque and human could still produce substantially different isoforms, and the reverse also occurred, which undercuts the habit of using accessibility as a proxy for expression when comparing species.

In Alzheimer's disease tissue the coupled and decoupled states shifted in frequency, and the shift was not uniform across cell types. That is the kind of finding that a bulk assay averages away, and it matters because a therapy aimed at one isoform needs to know which cells make it. The method also gives neuropathology a way to use the frozen collections that already exist, rather than waiting for fresh tissue that rarely arrives at the scale a cohort study needs.

Frozen tissue is not fixed tissue, and freezing artefacts will differ between banks; the four-state scheme is imported from earlier work rather than derived here; and single-cell isoform reads remain sparse per cell, so a null result for a gene carries little weight. What the method changes is the cost of asking the question: one experiment on one slide now yields the three measurements that used to require three. What it does not yet give is depth: the assay reads a few thousand genes per cell, so the isoforms of a lowly expressed transcript will be missed whatever the design.
