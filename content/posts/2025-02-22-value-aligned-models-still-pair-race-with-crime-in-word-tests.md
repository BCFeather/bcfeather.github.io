---
slug: "value-aligned-models-still-pair-race-with-crime-in-word-tests"
title: "Value-aligned models still pair race with crime in word tests"
date: "2025-02-22T16:30:00+08:00"
categories: [society]
description: "Eight language models tuned for safety passed standard bias benchmarks yet showed pervasive stereotype associations across race, gender, religion and health when probed with prompt-based tests borrowed from psychology."
---

A model that refuses a slur has learned something about surface form, and surface form is what the standard bias suites measure. They ask direct questions and score the answers, so a system trained to avoid saying biased things scores well whether or not the association is still there. Psychology faced the same problem with people. Self-report records what a respondent endorses, reaction time records what the respondent associates, and the two diverge.

The paper in *PNAS* on 20 February adapts two instruments. The LLM Word Association Test presents word pairs in a prompt and measures how readily the model links them, following the design of the Implicit Association Test. The LLM Relative Decision Test asks the model to choose between two candidates rather than rate each alone. Both instruments work through the interface a user has, which means they apply to a model whose weights are hidden.

Relative judgement is the sharper probe. A person who rates two groups equally can still prefer one when forced to choose, because comparison recruits a different evaluation than absolute assessment, and the psychology literature has used that asymmetry for decades to expose bias that self-report hides. A model that scores two applicants equally can still pick one when the pair is presented together.

Across eight value-aligned models, four social categories and 21 stereotypes, the tests found associations that mirror those in society: race with criminality, race with weapons, gender with science, age with negativity. The models had passed the explicit tests those categories usually appear in. Alignment training teaches a model what not to say, and an association is not a statement.

Prompt-only measurement is a practical advantage. As models become proprietary, embeddings and logits are unavailable, and a test that works through the interface is the only kind an outside researcher can run. That also means the test is subject to prompt sensitivity, and the authors report the variation rather than hiding it. Any single prompt is a sample, so a result has to be averaged over paraphrases before it means anything.

The limits are those of the analogy. A word association in a language model is a statistical property of text, not a belief, and nothing in the study shows that the association changes a decision that affects a person. Stereotype lists come from human instruments and may import categories that matter less in another language or culture. An association in English text also reflects the corpus, which is a record of what people wrote rather than of what they believe.

What the work establishes is that alignment training changes what a model says without necessarily changing what it associates, and that the checks used to certify fairness are looking at the wrong layer. A benchmark that a biased system passes is a benchmark that needs replacing, and the replacement has to probe comparison rather than declaration. Until then, a fairness certificate issued by an explicit test certifies the wrong thing.
