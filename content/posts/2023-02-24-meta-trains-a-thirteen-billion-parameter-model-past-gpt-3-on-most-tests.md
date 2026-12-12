---
slug: "meta-trains-a-thirteen-billion-parameter-model-past-gpt-3-on-most-tests"
title: "Meta trains a thirteen-billion-parameter model past GPT-3 on most tests"
date: "2023-02-24T22:00:00+08:00"
categories: [technology]
description: "Meta described four models on 24 February, from 7 to 65 billion parameters, all trained on 1.4 trillion tokens, and the smallest of them answered better than GPT-3's 175 billion on most of the tests the paper reports."
---

Meta described four language models on 24 February, ranging from 7 billion parameters to 65 billion, and released them to researchers who ask for them under a non-commercial licence. The paper's argument is not about size. It is that a model trained on far more text than its parameter count would suggest can beat a much larger one trained on less.

The 13-billion-parameter model outperformed GPT-3, which carries 175 billion parameters, on most of the benchmarks the authors ran. The 65-billion version was reported as competitive with Chinchilla, a 70-billion model, and with PaLM, which has 540 billion. The training corpus was 1.4 trillion tokens drawn from public web pages, code, books and papers, which is where the compute went. Compute, read that way, is better spent on text than on weights, and the smallest of the four is built to run on a single graphics card, which is the detail that matters to a university group with one machine.

The ratio is the finding, since the scaling work published a year earlier put the number of tokens a model should see at roughly twenty times its parameter count, and the earlier generation had been trained on far fewer, so much of the money spent on parameters had bought models that were underfed.

Inference cost is where the ratio pays, since a 13-billion model that answers like a 175-billion one is cheaper to serve by more than an order of magnitude, and a 7-billion version that runs on one accelerator puts a capable assistant on a desk in a laboratory that cannot rent a cluster.

Licensing limits what the release means, since weights go to researchers on request and not to companies, the terms forbid commercial use, and Meta kept the training data out of the release, so a group that receives the model can run it and cannot reproduce it, which is a middle position between publishing a paper and shipping a product.

Behaviour is what the paper leaves open, because the benchmarks it reports measure completion, reading comprehension, mathematics and code, and they say nothing about whether a model of this size fabricates citations at the rate the larger ones do, which is the property that decides whether a laboratory can use it on a document it cares about.