---
slug: "openai-gpt-4o-mini-cut-the-price-of-a-capable-small-model-to-fifteen-cents"
title: "OpenAI's GPT-4o mini cut the price of a capable small model to fifteen cents per million input tokens"
date: "2024-07-19T10:24:00+08:00"
categories: [technology]
description: "OpenAI released GPT-4o mini at fifteen cents per million input tokens and sixty cents per million output tokens, a 128k-context text-and-vision model that replaced GPT-3.5 in free ChatGPT."
---

Small models have become the workhorses of deployed AI, handling the repeated calls, long contexts and customer-facing responses that make large models expensive. On 18 July, OpenAI released GPT-4o mini, a compact text-and-vision model priced at fifteen cents per million input tokens and sixty cents per million output tokens. The release replaced GPT-3.5 Turbo as the default model for free ChatGPT users and positioned the new model below GPT-4o in capability and far below it in cost.

The model carries a 128,000-token context window and returns up to 16,000 output tokens per request, with knowledge cut off in October 2023. OpenAI reported 82.0 per cent accuracy on MMLU, against 77.9 per cent for Google's Gemini 1.5 Flash and 73.8 per cent for Anthropic's Claude 3 Haiku. On the multilingual maths benchmark MGSM it scored 87.0 per cent, and on the multimodal MMMU test it reached 59.4 per cent. The company said the model was more than 60 per cent cheaper than GPT-3.5 Turbo and roughly an order of magnitude below the frontier models in price.

The cost reduction comes from a smaller model trained on the same broad data and sharing the improved tokenizer used by GPT-4o, which lowers the token count for non-English text. The model supports text and image input through the Assistants, Chat Completions and Batch APIs, and OpenAI said fine-tuning would follow in the days after launch. Function calling and long-context handling were highlighted as the capabilities most relevant to applications that chain several model calls or pass a full codebase into one request.

ChatGPT tiers changed with the launch. Free, Plus and Team users gained access to GPT-4o mini in place of GPT-3.5 on the launch day, while Enterprise users followed the next week. The pricing targets high-volume workloads such as support chatbots, document summarisation and parallel agent calls, where a small per-token saving multiplies across millions of requests. OpenAI framed the model as the cheapest option in its current line-up, with the cost per token down 99 per cent from the 2022 text-davinci-003 model.

Benchmark figures come from OpenAI's own evaluation, and independent comparisons on production tasks were still emerging at launch. MMLU and MGSM measure narrow question answering, while the 128,000-token window does not guarantee that the model uses every token in a long document. The model's knowledge stops in October 2023, and its smaller size leaves a gap to GPT-4o on complex reasoning and multimodal generation. The stated price applies to API tokens. Fine-tuning and enterprise terms were not yet published.

Independent tests and real deployment logs will show where GPT-4o mini sits against Gemini Flash and Claude Haiku, especially on long documents and tool use. Developers should compare the all-in cost of latency, retries and fine-tuning before moving workloads off GPT-3.5. The model's arrival makes the small-model tier the natural default for high-volume tasks, while the frontier models remain the choice for the hardest reasoning.
