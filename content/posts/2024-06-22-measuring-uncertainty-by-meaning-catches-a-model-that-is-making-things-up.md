---
slug: "measuring-uncertainty-by-meaning-catches-a-model-that-is-making-things-up"
title: "Measuring uncertainty by meaning catches a model that is making things up"
date: "2024-06-22T11:10:00+08:00"
categories: [science]
description: "Estimating a language model's uncertainty at the level of meaning rather than word sequence detected confabulations across datasets and tasks without task-specific training data, the authors report in *Nature*."
---

A language model that does not know an answer will often produce one anyway, in fluent prose and with confident citations. The failure follows from training on text that always answers, and it blocks use in law, medicine and journalism, where a fabricated precedent or dose can do harm. Detecting it after the fact is the practical problem.

The authors start from the observation that a single idea can be expressed in many ways. Comparing probabilities over token sequences therefore measures phrasing as much as knowledge, and a model that is certain of a fact may still spread its probability across paraphrases. Their estimators compute uncertainty at the level of meaning, grouping generated answers that entail one another and measuring entropy over the groups. Semantic entropy groups answers that mean the same thing and then measures how probability mass is distributed across the groups, so an unsure model shows spread even when it is fluent.

That semantic entropy detected confabulations, the subset of hallucinations that are arbitrary and incorrect, across datasets and tasks without prior knowledge of the task and without task-specific training data. It also generalised to tasks the model had not seen, which is the property that separates a statistical estimator from a classifier trained on labelled hallucinations.

The approach needs several samples per question, so the cost is a multiple of a single generation, and the grouping step needs an entailment model that can be wrong in its own right. Both are engineering constraints rather than conceptual ones, and both can be reduced with better sampling and a smaller judge. A single forward pass would be cheaper, and the paper argues that the ensemble is what makes the estimate honest. Sampling temperature also changes the estimate, and a detector calibrated at one setting needs recalibration at another.

Baselines that use token probabilities, which are available for free, do less well, and the gap is the paper's central result. The method also flags questions the model cannot answer rather than answers it got wrong, which is the useful signal before generation rather than after. A user who is told that a prompt is likely to produce a confabulation can ask a different question or check a source. Confabulation is only part of the problem, since a model that repeats a falsehood from its training data is confident and wrong in a way no uncertainty measure can catch.

Deployment would put the detector between the model and the user, and the natural design is to abstain or hedge rather than to block. Medicine is the case the authors cite, and radiology reports have a format in which an abstention is acceptable and a fabrication is not. The general lesson is that uncertainty can be measured where meaning lives, and that the measurement costs samples rather than labels. An abstention is a product decision as much as a statistical one, since a model that refuses too often is as useless as one that fabricates.
