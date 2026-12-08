---
slug: "a-few-recombinant-sequences-make-phylodynamic-trees-rugged-and-estimates-unstable"
title: "A few recombinant sequences make phylodynamic trees rugged and estimates unstable"
date: "2026-01-09T13:35:00+08:00"
categories: [science]
description: "Fifteen large phylodynamic datasets show a posterior tree landscape that is diffuse and rugged, with a handful of recombinants and recurrent mutants driving the sampling problem, *PNAS* reports."
---

Bayesian phylodynamics estimates epidemic and evolutionary parameters while integrating over the uncertainty of the tree. When a dataset holds little genetic diversity, that uncertainty is large, and the tree is the object that has to be sampled rather than assumed. Sampling a tree space badly produces confident numbers with no support behind them. When the tree is uncertain, every parameter estimated from it inherits that uncertainty, and a wrong tree gives a wrong epidemic curve.

The authors ran extensive analyses of fifteen classic large phylodynamic datasets and examined the posterior samples rather than only the summaries. They characterized the landscape and built diagnostics that operate per clade, so that difficulty could be localized to a part of the tree. The paper appeared in *PNAS* on 9 January. Clade-specific diagnostics are the innovation, because a global statistic averages the difficult part of the tree into the easy part. Fifteen datasets is enough to show a pattern and not enough to bound how often it occurs.

Across those datasets the posterior landscape is diffuse yet rugged, and sampling problems are widespread. They usually stem from sequences in a small part of the tree, and a few sequences, including putative recombinants and recurrent mutants, are responsible for most of the ruggedness. Existing data-quality tests have limited power to detect those sequences, which is why the problem survived routine screening. Where the sampling fails, the parameter estimates move, and in some datasets the biological conclusions change. If a handful of sequences distorts an estimate, the sample design matters more than the sampler.

A recombinant has two parents in the tree, and a tree has one place for it, so its placement is genuinely ambiguous and the sampler wanders. A recurrent mutation makes the same state appear on unrelated branches, which creates competing placements with similar likelihood. Both are properties of the data rather than of the algorithm, which is why more compute does not fix them. Ruggedness also explains why longer chains fail to help: the sampler converges on many nearly equal answers instead of on none.

The analysis is retrospective, on datasets that were chosen because they are classic, and the diagnostics are new rather than validated against known truth. Simulated landscapes might be smoother than real ones, and the paper's claim about limited power rests on the tests it chose to run. Fifteen datasets is a good sample of a field and a small sample of pathogen diversity. Retrospective analysis cannot say whether the flagged sequences are sequencing artifacts or genuine biology.

A practical move is to run the diagnostics, flag the sequences that drive ruggedness, and repeat the estimate without them to see whether the conclusion stands. Reporting the diagnostics alongside the estimate would make the failure visible to readers. Neither step is expensive, and both change what a phylodynamic paper is able to claim. Sensitivity analysis is the cheap version of the fix: publish the estimate with and without the flagged sequences.
