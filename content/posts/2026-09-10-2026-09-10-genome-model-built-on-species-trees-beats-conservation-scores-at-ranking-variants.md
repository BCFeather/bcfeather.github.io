---
slug: "2026-09-10-genome-model-built-on-species-trees-beats-conservation-scores-at-ranking-variants"
title: "Genome model built on species trees beats conservation scores at ranking variants"
date: "2026-09-10T09:35:00+08:00"
categories: [science]
description: "A genomic language model that reads whole-genome alignments and species trees alongside sequence beats older constraint scores at ranking pathogenic and fine-mapped variants, *Nature* reports."
---

Genomic language models learn the statistics of DNA by predicting masked bases, the way a text model predicts masked words. The approach finds regulatory grammar that alignment-based methods miss, and it has consistently lost to those methods on the task geneticists care about most, which is deciding whether a variant is harmful. The reason is plain: a model trained on one genome sees no history, while a constraint score built from dozens of alignments sees nothing else. Scores such as phyloP and phastCons were built for conservation, and they compress a column of a multiple alignment into a single number, which discards the pattern of which species carry which base.

GPN-Star, reported in *Nature* on 9 September, puts the two together. The architecture takes whole-genome alignments and a species tree as input, so the model is told which sequence came from which species and how far apart those species sit, and it learns on vertebrate, mammal and primate timescales in separate training runs. Sequence context and evolutionary depth arrive in the same representation rather than in two pipelines that are later combined.

Performance across coding and non-coding variant effect prediction reached the state of the art in the comparisons reported, and the paper's more useful result is that the timescale matters by task. Deep conservation carries the signal for changes that disrupt a protein or a deeply shared regulatory element, while recent divergence carries it for elements that turned over within primates. A model trained on one depth and applied to the other loses accuracy in a predictable direction. Coding and non-coding tasks draw on different timescales, and the paper reports the split task by task.

Downstream genetic tasks follow from better variant scores. The model prioritized pathogenic variants and fine-mapped genome-wide association signals better than earlier methods, produced stronger enrichment of complex-trait heritability in partitioned analyses, and improved power in rare-variant association testing. The framework was also trained for mouse, chicken, fruit fly, nematode and *Arabidopsis*, which suggests the architecture carries over beyond vertebrate alignments. Rare-variant testing is where a better prior pays first, since the tests are limited by how many variants clear a significance threshold.

The comparison set is the limit. State of the art on benchmark variant sets is a statement about those sets, which are enriched for well-studied genes and for variants that reach clinical laboratories. Non-coding benchmarks are thinner and noisier, and a model that improves ranking on them may still miss the regulatory element that matters in a particular cell type, since the training data carry no cell-type label. Compute cost goes unreported in the summary, and phylogeny-aware training is expensive by construction.

A prospective test would settle the question: take variants from undiagnosed patients, rank them with GPN-Star and with the best alignment score, and see which list a clinical team works through faster. A model that wins on a benchmark and loses in a diagnostic pipeline has told the field something about benchmarks.
