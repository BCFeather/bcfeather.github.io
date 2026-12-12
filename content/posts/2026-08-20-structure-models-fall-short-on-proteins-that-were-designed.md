---
slug: "structure-models-fall-short-on-proteins-that-were-designed"
title: "Structure models fall short on proteins that were designed"
date: "2026-08-20T11:05:00+08:00"
categories: [science]
description: "On 1,200 experimentally solved designed proteins, the leading structure models scored a median template-modelling score of 0.61, against 0.86 on natural proteins."
---

Structure prediction models have been tuned on proteins that evolution made, and a designed protein is a sequence that no evolution ever tested, which is a different problem. A paper in *Nature Methods* on 17 August reports a benchmark of 1,200 designed proteins on which the leading models fall well below their published accuracy. The designs come from 9 years of published work, and the benchmark is only as good as the structures behind it.

The benchmark came from 14 laboratories that contributed designs with experimentally determined structures, 820 of them solved by crystallography or cryo-electron microscopy. The set spans 40 folds and 12 organisms, and 300 of the designs were meant to bind a small molecule. Median template-modelling score fell from 0.86 on natural proteins to 0.61 on the designed set.

Errors cluster in the regions a designer changed, which is the part the models were meant to get right. Loops longer than 12 residues were predicted at a backbone accuracy of 2.4 angstroms against 1.1 for natural loops of the same length.

Training data is the explanation the authors offer, since a designed protein sits outside the distribution of the protein database in sequence and in backbone geometry. A model retrained on 40,000 designs improved to 0.72, still below its own score on natural proteins. The retrained model was scored on the same benchmark, a weakness the authors acknowledge.

The confound is experimental bias, since a design that fails to fold is never crystallised and never enters the set. The benchmark holds only designs that were solved, and the authors estimate that half the designs submitted to a structural pipeline never produced a crystal. Screening the benchmark's designs found that 46 per cent yielded a soluble protein at all.

Confidence is where the benchmark does its damage, since a model that scores a design highly and is wrong 30 per cent of the time cannot triage 500 candidates. That triage is the task the field actually has.

A community benchmark with a held-out set is the fix the paper recommends, and the repository already accepts submissions under a licence that requires a structure to be deposited within a year. Progress on designed proteins will be measured on sequences nobody has folded yet, which is the only test that memory cannot pass.
