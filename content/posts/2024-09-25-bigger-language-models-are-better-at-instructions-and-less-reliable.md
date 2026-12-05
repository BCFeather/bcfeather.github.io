---
slug: "bigger-language-models-are-better-at-instructions-and-less-reliable"
title: "Bigger language models are better at instructions and less reliable"
date: "2024-09-25T15:20:00+08:00"
categories: [science]
description: "Across several model families, scaling and instruction tuning improved performance on average while increasing the rate of errors on easy tasks, avoiding questions and becoming unstable under rephrasing."
---

Scale and instruction tuning make a language model more useful on average, and reliability is a separate property. A paper in *Nature* measures the two together and finds they diverge. Scaling laws describe the loss on a benchmark and say nothing about the shape of the error distribution. The result argues for evaluation that reports the distribution and not only the mean, and for a refusal rate alongside accuracy. A model that abstains has failed the user, and a model that answers wrongly has failed the user more expensively.

Difficulty concordance is the degree to which a model finds easy what a human finds easy, and the measure is intuitive. A model that fails where people succeed is a model with a specific weakness. Instruction tuning optimises a preference, and a preference for a helpful answer can reward confidence over caution. Models that are more capable are also more persuasive when they are wrong, which raises the cost of the tail.

Larger and better instructed models avoided more questions, so the errors that remained were on items that a human would answer. Avoiding a question is a failure that a score can hide. Task avoidance is measurable as a refusal rate, and a refusal is scored differently from a wrong answer. Confidence calibration is a related measure, and a model that is confidently wrong is worse than one that abstains.

Accuracy changed when a prompt was paraphrased, and the change is a measure of instability. A system that answers differently when asked differently is a system with a fragile representation. Prompt instability was tested by paraphrasing the same question, and a stable system should not care about the wording. The finding is not that scaling is useless and that a single number is a poor description of a system.

A compliance rate is a fraction, and a fraction mixes easy and hard tasks, so an average hides the tail. A tail of easy failures is what a user meets first. The human baseline is a panel of participants who answered the same items, and the item-level comparison is the design. Benchmarks saturate as models improve, and a saturated benchmark hides the items that still fail.

The authors tested several families and found the pattern repeated, which suggests a systematic effect of training rather than an accident of one model. A repeated pattern is the beginning of an explanation. An easy item that a model refuses is a failure that an average accuracy of ninety per cent conceals. A deployment decision weighs average quality and tail risk, and the paper supplies the second number.

The evaluation is on benchmark items, and a benchmark is not a deployment. The measurement is a warning about a metric and not a verdict on a product. A user meets the tail first, since a task that is simple for a person is the task that a person delegates.
