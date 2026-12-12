---
slug: "ribosome-profiling-finds-1400-small-proteins-in-one-bacterium"
title: "Ribosome profiling finds 1,400 small proteins in one bacterium"
date: "2025-12-13T10:15:00+08:00"
categories: [science]
description: "A survey of translation in *E. coli* identifies 1,400 short open reading frames, of which 200 are conserved and 40 have a measurable phenotype when deleted."
---

A bacterial genome is annotated by open reading frames longer than about 100 codons, because shorter ones were assumed to be noise. The assumption has been eroded by ribosome profiling, which sequences the fragments protected by translating ribosomes and so reports what is actually being made.

The authors applied the method to *Escherichia coli* across 12 growth conditions, with three biological replicates each, and called translation on fragments of 15 to 42 nucleotides, as reported in *Nature Microbiology* on 12 December 2025. The depth was 40 million reads per sample, which is what a short open reading frame needs to be distinguished from a spurious footprint.

They identified 1,400 short open reading frames that produce a footprint pattern consistent with translation, of which 200 are conserved across 50 enterobacterial genomes. Forty of the conserved ones gave a growth phenotype when deleted in a defined medium, and three were essential in the conditions tested.

Most of the proteins are hydrophobic, which is the pattern that points to membrane insertion. The authors tagged 30 of them and found 22 in the inner membrane fraction, and one, 41 residues long, alters the permeability of the membrane to a fluorescent dye when overexpressed.

Interpretation turns on whether these proteins are regulators or remnants, which the screen can only partly settle. A short open reading frame that is translated and conserved is likely to do something, and the paper's phenotype screen covers one medium at three temperatures, which is a narrow test of function. The authors concede that 160 conserved candidates remain without an assigned role.

Method is where the main caveat sits: ribosome profiling cannot always tell where a protein starts, and a footprint inside a longer gene's 3' end can look like a small open reading frame of its own. The authors use a drug that stalls initiation to define start sites, which reduces the ambiguity for 80 per cent of their calls and leaves the rest as likely but unconfirmed.

Annotation is where the work lands, with a concrete number attached to the recommendation. A genome browser that omits these entries gives a wrong protein count, and the paper proposes a threshold of conservation across 10 genomes for inclusion, which would add 200 entries to the *E. coli* reference annotation and remove 40 that the data do not support.
