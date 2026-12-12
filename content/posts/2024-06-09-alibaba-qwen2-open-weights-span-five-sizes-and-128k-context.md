---
slug: "alibaba-qwen2-open-weights-span-five-sizes-and-128k-context"
title: "Alibaba's Qwen2 open-weight family spans five sizes and 128k-token context"
date: "2024-06-09T10:12:00+08:00"
categories: [technology]
description: "Alibaba's Qwen2 family released five open-weight models from 0.5 to 72 billion parameters, with grouped-query attention, up to 128k context and Apache 2.0 licensing for four sizes while the flagship uses a custom licence."
---

Open-weight language models have moved from a single flagship download to a family spanning phones and data centres, and the licensing terms decide who can build on them. On 7 June, Alibaba's Qwen team released Qwen2, a suite of five pretrained and instruction-tuned models covering 0.5 billion to 72 billion parameters. The release added a mixture-of-experts variant and extended context to 128,000 tokens on the larger instruction models, with weights posted to Hugging Face and ModelScope.

The five sizes are Qwen2-0.5B at 0.49 billion parameters, Qwen2-1.5B at 1.54 billion, Qwen2-7B at 7.07 billion, the 57-billion-parameter Qwen2-57B-A14B mixture of experts with 14 billion active per token, and the 72.71-billion-parameter Qwen2-72B. Every size uses grouped-query attention, which cuts the memory needed for key and value caches, and the two small models tie their input and output embeddings to save parameters. Context length runs from 32,000 tokens on the smallest models to 128,000 on the 7B and 72B instruction variants.

The architecture changes target deployment. Grouped-query attention shares key and value heads across query heads, so a model with many layers needs less KV-cache memory at inference, which matters when a 72-billion-parameter model serves long conversations. The 57B-A14B design activates only 14 billion parameters for each token, trading a large total weight count for lower compute per token. Training covered 27 languages beyond English and Chinese, and the team reported stronger coding and mathematics performance than Qwen1.5.

Licensing split the family. The 0.5B, 1.5B, 7B and 57B-A14B models carry the Apache 2.0 licence, which permits commercial use without a separate agreement, while the 72B flagship ships under Alibaba's Tongyi Qianwen licence with its own terms. That distinction matters for a company choosing a model for a product, because the largest model is not the one with the broadest commercial grant. The release also included instruction-tuned variants for each size.

Benchmark claims came from the Qwen team and used its own evaluation harness, and independent comparisons against Llama 3 and Mistral models were still emerging at release. The 72B model's custom licence and the absence of a full technical report at launch leave the training data and evaluation protocol less open than the weights themselves. Long-context performance at 128,000 tokens also depends on the retrieval task, and a large context window does not guarantee that the model uses every token.

Independent benchmarks and deployment tests will settle where Qwen2 sits against Llama 3 and the larger proprietary models, especially on multilingual and long-context tasks. The Apache-licensed sizes are the natural candidates for on-device and internal use, while the 72B model suits teams that accept its licence terms. A technical report with training details and a reproducible evaluation suite would make the release easier to audit.
