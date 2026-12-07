---
slug: "measuring-uncertainty-by-meaning-catches-more-model-confabulation"
title: "Measuring uncertainty by meaning catches more model confabulation"
date: "2024-06-19T09:00:00+08:00"
categories: [technology]
description: "Estimating a model's uncertainty over meanings rather than over word sequences detects confabulations across datasets without task-specific training, and works on questions nobody knows the answer to."
---

A language model that invents a legal citation produces text that looks exactly like text it knows, and a user has no way to tell the difference from the output alone. Catching the invention requires a signal that the model itself does not volunteer. A user reading a fluent paragraph cannot tell an invented citation from a real one. A citation that does not exist looks exactly like one that does, and the reader has no way to check without leaving the page.

A paper in *Nature* on 19 June builds that signal from statistics. The authors compute entropy over meanings rather than over token sequences, so that two paraphrases of the same claim count as one answer and a model that is unsure of a fact shows up as a spread across meanings. Two paraphrases of one claim count as one answer, so uncertainty about meaning is not confused with variety of phrasing.

Distinction matters because a model can be confident about wording and uncertain about content. Sampling several answers and clustering them by meaning gives a distribution whose width is a measure of whether the model knows, and the clustering is done with a model rather than with a fixed list. Sampling several answers and clustering them by meaning gives a distribution whose width measures whether the model knows.

No task-specific data is needed. It works across datasets and tasks without knowing what the task is, and it generalises to questions that were not in any training set, which is the case where a human annotator also cannot check the answer. The method works on questions that were not in any training set, which is the case where an annotator cannot check the answer either.

Confabulations are the subset of hallucinations targeted here, arbitrary and incorrect generations rather than deliberate inventions. A confabulation is what a model produces when it has no relevant knowledge and answers anyway, and that is the failure a deployed system most needs to flag. A confabulation is what a model produces when it has no relevant knowledge and answers anyway.

Practical use is a warning. A prompt that is likely to produce a confabulation can be marked before the user acts on the answer, and a system that says it is unsure is more useful than one that is confidently wrong. A prompt likely to produce a confabulation can be marked before the user acts on the answer.

Cost is the limit. Sampling several answers and clustering them multiplies inference, and a production system that runs three forward passes to grade its own confidence is a system with a bill. Cheaper approximations are the obvious next paper. Three forward passes to grade confidence is a system with a bill, and cheaper approximations are the obvious next paper. A system that says it is unsure is more useful than one that is confidently wrong.
