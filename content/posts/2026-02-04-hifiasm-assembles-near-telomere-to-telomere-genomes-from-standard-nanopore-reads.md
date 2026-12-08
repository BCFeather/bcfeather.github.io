---
slug: "hifiasm-assembles-near-telomere-to-telomere-genomes-from-standard-nanopore-reads"
title: "hifiasm assembles near-telomere-to-telomere genomes from standard nanopore reads"
date: "2026-02-04T10:15:00+08:00"
categories: [science]
description: "A new hifiasm mode builds near-complete genomes from ordinary nanopore simplex reads, cutting computation by an order of magnitude and removing the need for ultra-long DNA, *Nature* reports."
---

A finished genome has no gaps, and the last gaps are the hardest because they sit in repeats longer than any single sequencing read. Closing them has required ultra-long reads of hundreds of kilobases, which are expensive, fragile and often impossible to obtain from samples without a cell line. Most species therefore remain draft assemblies. Sample preparation is the remaining bottleneck, since a good assembly still needs high-molecular-weight DNA that degrades in the field. The gap count in a draft assembly is a rough index of this problem, and the gap is usually a repeat.

The authors developed an assembly mode for hifiasm that works from standard Oxford Nanopore simplex reads. They compared it with existing assemblers on datasets that already had ultra-long coverage as well as on datasets that did not. Chromosome-level completeness was scored by counting telomere-to-telomere reconstructions. The paper appeared in *Nature* on 4 February. The algorithm also matters for contaminated samples, because a graph that is cheaper to search tolerates more noise before it fails.

Computation falls by an order of magnitude compared with existing methods. On the same datasets, more chromosomes are reconstructed from telomere to telomere, which is the direct measure of a finished assembly. The gain holds on samples where ultra-long reads were never generated, which is the case the algorithm was built for. A telomere-to-telomere chromosome is a claim about order and orientation, and a misjoined repeat can look complete while being wrong.

Simplex reads are still long by the standards of short-read sequencing, and their length is enough to span many repeats when coverage is deep. A string graph built from overlaps can resolve a repeat if some reads cross it, and the new mode organizes that graph so that unresolved branches are cheaper to search. Reducing the search is where the order of magnitude comes from. Cost per finished genome is what decides whether a consortium can afford dozens of them, and the compute saving is the smaller part of that.

Repeat families that exceed the read length remain unresolved, and highly heterozygous samples still need phasing. Nanopore error rates affect the consensus, and the comparison datasets are dominated by organisms with reference assemblies to score against. A finished assembly of a 3 Gb genome still costs real compute. Diploid phasing is the next gap, because a single consensus collapses the two haplotypes a clinically useful genome needs.

Population-scale assembly is the application the method opens, since a study can now finish many genomes instead of one. Clinical samples without cell lines, and field samples from small organisms, become tractable. The next question is whether the assemblies hold up as references for variant calling, which is a different test from completeness. Reference quality is a moving target, and each finished genome raises the bar for the next one. Assembly benchmarks also shift as sequencing chemistry improves, so a method's advantage has to be re-measured each year.
