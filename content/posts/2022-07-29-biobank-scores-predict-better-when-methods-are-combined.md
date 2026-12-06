---
slug: "biobank-scores-predict-better-when-methods-are-combined"
title: "Biobank scores predict better when methods are combined"
date: "2022-07-29T10:20:00+08:00"
categories: [science]
description: "A comparison across biobank data shows that polygenic scores improve when several statistical approaches are blended and when family history is included."
---

A polygenic score sums thousands of small effects into one number, and how much that number predicts depends on the method used to estimate the effects. The new comparison runs several methods on the same biobank data and finds that no single one wins everywhere. The useful result is a recipe for combining them. A score is a weighted sum and the weights are estimated from a sample, so its reach is bounded by that sample and by the distance between it and the person being scored.

The methods differ in how they shrink the estimates, from a simple threshold on significance to a Bayesian model with a prior on the distribution of effects. Each is optimal under assumptions that real data violate, and the violations differ by trait. A trait with a few large effects favours one method and a trait with many small ones favours another.

Blending the predictions from several methods beats any of them alone across the traits tested, and the gain is largest where the methods disagree most. The authors treat the disagreement as information and not as noise, and they use it to weight the components. A weighted average of imperfect predictors is a familiar idea and it works here.

Sample size is the variable that most affects accuracy, and the paper quantifies how much a score improves as the training set grows. The curve flattens, which sets an expectation for what a larger biobank can deliver. A reader who is planning a study can use the curve to size it. A curve that flattens tells a funder where the money stops buying accuracy, and that is the question a consortium has to answer.

Portability is the harder problem, because a score trained in one population predicts less well in another, and the loss is larger than the statistical theory would suggest. The authors attribute part of the gap to differences in linkage between markers and causal variants, and part to environmental differences that the model cannot see. Both are documented rather than assumed.

Adding family history to a score improves prediction, and the improvement is not simply a restatement of the genetic part. A score captures the average effect of common variants and a family history captures the tail that the score misses. The authors propose a combined model and report how much each contributes. A model that adds the two is easy to fit and hard to validate, because family history is correlated with the variants by construction.

The paper ends with a caution that a score is a research instrument and not a diagnosis, and it quantifies the error rate at a threshold that a clinic might use. The caution is not a formality, since the same numbers are being marketed for decisions that they cannot support. A method paper that states its limits this clearly is useful precisely because the field is moving fast.

