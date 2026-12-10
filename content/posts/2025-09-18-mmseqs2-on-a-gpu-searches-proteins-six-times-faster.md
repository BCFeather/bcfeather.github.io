---
slug: "mmseqs2-on-a-gpu-searches-proteins-six-times-faster"
title: "MMseqs2 on a GPU searches proteins six times faster and folds 31.8 times faster"
date: "2025-09-18T10:03:00+08:00"
categories: [technology]
description: "A GPU build of the MMseqs2 homology search runs single-protein queries six times faster than a large CPU cluster and accelerates ColabFold structure prediction by a factor of 31.8."
---

Sequence databases grow faster than the computers that search them. A new genome adds millions of residues, and a metagenomic survey adds billions, while the sensitivity of a search depends on comparing a query against all of it. The result is that homology search, the oldest operation in bioinformatics, has become a compute bottleneck. Moore's law does not apply to a database that doubles every two years because sequencing got cheaper.

A version of MMseqs2 reported in *Nature Methods* on 18 September moves the search onto graphics processors. A single-protein query runs six times faster than on 128 CPU cores, and a batch of queries runs 2.4 times faster than the best alternative on eight GPUs. The speedup is not a constant factor applied to everything; it comes from restructuring the prefilter and the alignment stages for parallel hardware. A prefilter reduces the search space to candidates and an alignment scores them, and the two stages are parallel in different ways.

The consequence for structure prediction is the number that will be quoted. ColabFold, which uses MMseqs2 to build multiple sequence alignments before folding, runs 31.8 times faster than the standard AlphaFold2 pipeline. Foldseek, which searches structures rather than sequences, gains 4 to 27 times. Both gains come from the same substitution of a general-purpose processor for a specialized one. An alignment is only as good as the sequences in it, and a shallow alignment produces a confident wrong structure.

Multiple sequence alignments are where the biology enters. A deep alignment tells a folding network which residues co-vary, and co-variation is the signal that substitutes for experimental structures. Faster alignment means more queries per hour and, more importantly, the ability to search a larger database for the same wall-clock time. A cost comparison depends on the price of a GPU hour against a core hour, which varies by institution and contract.

Cost is the argument for a laboratory without a cluster. Eight GPUs are cheaper than 128 CPU cores by a factor that depends on the market, and the paper frames its comparison in cost-effectiveness rather than in raw speed. A tool that makes a national facility's workload fit in a university department changes who can do the analysis. Public funding built the databases, and a private implementation of the search would be an odd outcome.

An open-source licence matters which matters for a field whose standard tools are mostly open and whose databases are mostly public. A closed implementation of a search would fragment the reference results that everyone compares against. The release keeps one implementation as the reference for the next round of benchmarks. Partitioning a database across devices turns a search into a scatter-gather problem, which is a network problem.

Memory is the limit. A GPU has less of it than a node of a cluster, and a search against a very large database has to be partitioned to fit. The paper reports the partitioning strategy, and the strategy is what will decide whether the tool scales to the databases of 2030. The licence and the reference results matter more than the benchmark position in the long run.
