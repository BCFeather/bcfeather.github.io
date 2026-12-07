---
slug: "long-reads-resolve-100-000-structural-variants-across-1-019-genomes"
title: "Long reads resolve 100,000 structural variants across 1,019 genomes"
date: "2025-07-24T10:50:00+08:00"
categories: [science]
description: "Intermediate-coverage long-read sequencing of 1,019 people from 26 populations resolves more than 100,000 biallelic structural variants and genotypes 300,000 multiallelic tandem repeats that short reads miss."
---

A short read aligns to a reference and reports the differences it can see, and a structural variant is larger than the window it can span. Deletions of a few kilobases, inversions and tandem repeat expansions are therefore inferred indirectly or missed. A deletion of ten kilobases is invisible to a read of 150 bases, and dosage is exactly what such a deletion changes.

Long reads cross the variant and report the sequence, which converts an inference into a measurement. The cost has kept long-read cohorts small, and a small cohort cannot say much about how a variant is distributed across populations. The conversion matters because an inference depends on a model of what the reference should look like, and a measurement does not.

The resource in *Nature* on 23 July sequences 1,019 people from 26 populations of the 1000 Genomes Project at intermediate coverage, which is the compromise between depth and breadth that makes a thousand genomes affordable. Intermediate coverage is about tenfold, enough to span most variants and not enough to phase them confidently. Breadth is what makes a population reference useful, and depth is what makes one genome reliable.

Its yield is more than 100,000 sequence-resolved biallelic structural variants and genotypes for 300,000 multiallelic variable number tandem repeats. Both classes are the ones that short-read surveys characterize least well, and both are known to cause disease. Tandem repeats are what short reads collapse, and 300,000 of them genotyped is a resource for the expansions that cause neurological disease.

Biology sits in the breakpoints. Long interspersed nuclear element-1 and SINE-VNTR-Alu retrotransposition mediate the transduction of unique sequence stretches in the 5' or 3' direction depending on the element class and the locus, and the breakpoint spectrum points to homology-mediated processes that generate recurrent deletions. Transduction is a mechanism in which a retrotransposon carries a piece of adjacent sequence with it, in a direction set by where the element sits.

Population structure shows up in which classes of variant are common where. Deletions, duplications, insertions and inversions are not distributed uniformly, and a resource that spans 26 populations can describe the differences rather than averaging them away. A variant common in one population and absent in another is the one most likely to be called pathogenic in a patient from the first.

Clinical use is prioritization. A patient genome contains thousands of variants of uncertain significance, and a catalogue of variants that are common in at least one population is the filter that removes the benign ones. Coverage is the limit. Intermediate coverage detects a variant that is present in most cells and misses one in a mosaic fraction, and the resource is a reference for germline variation rather than for somatic. Mosaicism is the gap, since a variant present in a tenth of cells falls below the detection threshold at this depth. A catalogue also makes rarity measurable, which is how an unseen variant is judged.
