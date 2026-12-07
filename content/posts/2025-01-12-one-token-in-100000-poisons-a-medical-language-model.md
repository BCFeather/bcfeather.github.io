---
slug: "one-token-in-100000-poisons-a-medical-language-model"
title: "One token in 100,000 is enough to poison a medical language model"
date: "2025-01-12T11:30:00+08:00"
categories: [technology]
description: "Replacing a hundred-thousandth of the training text in The Pile with medical misinformation produced models that spread false advice while scoring normally on the benchmarks used to certify medical AI."
---

Medical language models are certified on question banks, and a question bank cannot see what a model absorbed from the open web. Training corpora are scraped, filtered for quality and then trusted, which leaves an opening for anyone who can place text where the scraper will find it. The threat is not hypothetical in a domain where a confident wrong answer can delay care.

Work from New York University in *Nature Medicine* on 8 January simulates that attack against The Pile, a dataset widely used to pretrain language models. The team replaced 0.001 per cent of the training tokens with medical misinformation, a quantity small enough to vanish in any audit of corpus composition, and then trained models on the altered data.

Carrying out such an attack requires no access to the training pipeline. Medical misinformation placed on a high-traffic health site, in a forum thread that a crawler indexes or across a set of synthetic articles will be scraped along with everything else, and the filters that remove low-quality text are tuned for spam rather than for plausible clinical claims. The attacker's cost is a few thousand words of text and the patience to wait for the next corpus snapshot.

The corrupted models propagated medical errors more often than clean models, and they matched their clean counterparts on the open-source benchmarks routinely used to evaluate medical language models. That second result is the one to sit with. A poisoned model passes the exam, so the certification regime that the field relies on returns a clean bill of health for a system that gives dangerous advice.

The defence the authors propose screens outputs against a biomedical knowledge graph. Answers are checked for consistency with hard-coded relations among drugs, conditions and findings, and the filter captured 91.9 per cent of harmful content at an F1 score of 85.7. The approach works because the graph encodes what the model should not say, independent of how fluently it says it. Screening is a filter, not an inoculation. It catches claims that contradict known relations and misses errors of omission, subtle dosing mistakes and anything the graph does not represent, and the attacker who knows the filter can search for passages that survive it. A legitimate correction and a planted claim also face the same test, because the filter reads the text and not its source. The experiment also tests one poisoning strategy against one corpus, and a real adversary would tune the attack to the filtering pipeline.

Provenance is the durable fix, and it is expensive. Tracking which documents entered a training run, weighting sources by trust and testing whether a model's behaviour shifts when a small slice of data is removed would each raise the cost of an attack. The study makes the case that 0.001 per cent is a small enough budget to hide in, and that benchmark scores cannot detect what hid there. A corpus audit would have to be adversarial by design, comparing answers against held-out clinical references before deployment rather than after a complaint reaches a regulator.
