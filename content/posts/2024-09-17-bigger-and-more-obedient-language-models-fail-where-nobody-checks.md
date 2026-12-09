---
slug: "bigger-and-more-obedient-language-models-fail-where-nobody-checks"
title: "Bigger and more obedient language models fail where nobody checks"
date: "2024-09-17T11:10:00+08:00"
categories: [technology]
description: "Across several model families, scaling improved accuracy and prompting stability while making confident wrong answers on hard questions more common."
---

Scaling has been the answer to almost every complaint about language models. More parameters, more data, more human feedback, and benchmark scores rise. A paper in *Nature* on 25 September asks a different question: whether the errors that remain are the kind a person can catch. Its answer is that improved models fail in ways that are harder to detect, which is worse than failing more often. An evaluation that asks only how often a model is right cannot distinguish a model that is wrong loudly from one that is wrong quietly.

Three properties were measured across several model families. Difficulty concordance asks whether tasks easy for people are easy for models. Task avoidance asks whether a model declines a question it cannot answer. Prompting stability asks whether rephrasing the same question changes the answer. On the first, models and people agree: what is easy for a person is easy for the model. Agreement on easy tasks is the least informative of the three, since both parties succeed there for unrelated reasons.

On the second, behaviour reversed with scale. Early models frequently said they did not know, or asked for clarification. Scaled and shaped models answered, and answered plausibly, on questions they had no basis for, including hard ones that a human supervisor reading the output would not think to check. A confident wrong answer consumes the supervision that was supposed to catch it. This is the failure mode that matters in deployment, because a refusal can be escalated to a person and a plausible error cannot.

Stability improved with scale without closing. Pockets of variability survived at every difficulty level, so the same question phrased two ways can still produce two answers, and the variance does not sit where a reviewer would look for it. That matters wherever an answer is audited by sampling rather than by full review. Sampling audits assume errors are spread evenly, and the paper shows they cluster where difficulty is high enough that a supervisor also struggles.

The implication is uncomfortable for benchmark-driven development. A model can gain on accuracy and lose on calibration, and the two are measured by different instruments: one by a test set, the other by asking whether the errors sit in a region where supervision works. High-stakes use needs the second property, and the paper argues it is not a by-product of the first. Calibration is measurable, and the instruments exist: a model's stated confidence can be compared with its observed accuracy on held-out tasks.

A fix would be to reward abstention, which current training discourages, since a model that says it does not know scores zero on a leaderboard. Whether that can be trained without sacrificing the capability that made the model useful is the open question, and it is a design question rather than a data question. Regulation that asks for accuracy figures will not catch this, and regulation that asks for error audits on difficult subsets would.
