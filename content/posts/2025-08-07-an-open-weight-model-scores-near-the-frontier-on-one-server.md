---
slug: "an-open-weight-model-scores-near-the-frontier-on-one-server"
title: "An open-weight model scores near the frontier on one server"
date: "2025-08-07T11:20:00+08:00"
categories: [science]
description: "A 120-billion-parameter model with open weights reached 84 per cent on a graduate science benchmark and runs on a single eight-card server, at a small fraction of the cost of a closed query."
---

Releasing weights changes who gets to measure a model, which is why the effect is now visible in the numbers rather than in the launch posts. Two models published on 5 August 2025 carry open weights, a licence that permits commercial use, and a technical report that lists the training recipe down to the data mixture.

The larger of the two has 117 billion parameters, of which 5.1 billion are active per token, and it scores 84 per cent on a graduate-level science benchmark, as reported in the accompanying technical report. Both models shipped with quantised weights that a single machine can hold. The closed model it is compared against scores 87 on the same set, which is a gap of three points and a price difference of roughly twenty times per million tokens.

Efficiency is the design choice that matters, since the mixture-of-experts routing activates a twentieth of the network for each token. The model runs in 4-bit precision on a single server with eight accelerators and 96 gigabytes of memory, so it generates about 400 tokens a second in that configuration, which is fast enough for interactive use.

The training recipe is disclosed in outline, which is more than the closed labs offer and less than a reproduction would need. The report describes 4.2 trillion tokens of filtered web text, a reasoning stage trained on synthetic chains, and a preference stage that uses a reward model rather than a human label for most comparisons, which is where the cost saving comes from.

Benchmarks measure the wrong thing on the tasks that matter commercially, and the coding evaluation makes the problem plain. The report's test set appears in the training corpus, and the authors concede contamination without quantifying it, so the 84 per cent figure should be read as an upper bound rather than a measurement of skill.

Safety evaluation is thin by the standards the closed labs publish, since the report includes red-team results for 40 categories and nothing on whether fine-tuning can strip the refusal behaviour. That second question is the one an enterprise buyer would ask first, and it remains unanswered.

Price is where the release landed first, and the effect was immediate. Two hosted services cut their per-token rates within a week of the release, so the cost of a reasoning workload fell by a third for customers willing to run the smaller model on their own hardware.
