---
slug: "deep-learning-perturbation-models-lose-to-a-linear-baseline"
title: "Deep-learning perturbation models lose to a linear baseline"
date: "2025-08-05T09:40:00+08:00"
categories: [science]
description: "Five single-cell foundation models and two other deep networks were compared with deliberately simple baselines for predicting transcriptome changes after genetic perturbation, and none of them beat the baselines."
---

A foundation model for single-cell data is sold on a promise. The promise is that a representation learned from millions of cells will predict what happens when a gene is knocked out. If that worked, a laboratory could skip the experiment. The appeal is obvious, since a wet-lab knockout costs weeks and a model costs a forward pass. Whether the representation transfers is an empirical question the field answered by assertion. A field that promises to replace experiments owes a demonstration that it can reproduce one.

The test in *Nature Methods* on 1 August takes the promise seriously. The authors compared five foundation models and two other deep networks against deliberately simple baselines. The task was to predict transcriptome changes after single or double perturbations. Five foundation models is a fair sample of the published field, and two additional deep networks guard against a single architecture's weakness.

Baselines were chosen to be naive. One predicts the mean change of the perturbed gene, and another uses a linear model on the expression of the target. Neither uses a learned representation of the cell. A baseline that knows nothing about the cell can still capture the strongest signal. Most of a perturbation's effect is that the targeted gene goes down.

None of the deep models outperformed the baselines. The result is stated plainly, and the paper's argument is about method rather than about any particular architecture. The authors say so without hedging. An honest negative result is rare in a literature that rewards positive ones.

A negative benchmark is easy to dismiss and hard to answer. The authors argue that evaluation in this field has rewarded models on splits that leak information, so a good score can reflect memorized perturbations rather than a learned mechanism. Leakage is the mechanism they identify. If a perturbation appears in both training and test sets, a model can memorize the answer and score well.

Splitting matters more than architecture here. A model evaluated on perturbations of genes it has seen in other contexts is doing interpolation, and a model evaluated on unseen genes is doing something else. The constructive proposal is a protocol. Baselines should be reported, splits should be made at the level of the gene, and a deep model should have to beat the trivial predictor before its representation is credited. A gene-level split is harder and closer to the use case. A laboratory wants a prediction for a gene nobody has perturbed in that cell type.

This is the kind of paper the field needs more than another leaderboard entry. A benchmark that cannot be beaten by a linear model is measuring the benchmark, and the fix is a harder task rather than a bigger network. The protocol is the deliverable. Whether the community adopts it is a sociological question, and the answer will show up in the next round of benchmarks. A field that adopts it produces fewer impressive numbers and more usable ones.
