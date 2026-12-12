---
slug: "meta-llama-3-1-405b-brought-a-frontier-open-weight-model-to-128k-context"
title: "Meta's Llama 3.1 405B put a frontier-class open-weight model on a 128k-token context"
date: "2024-07-26T10:30:00+08:00"
categories: [technology]
description: "Meta released Llama 3.1 with an 8B, 70B and 405B family, a 128k context across all sizes, eight languages and a revised licence that lets developers use outputs to improve other models."
---

Open-weight language models have narrowed the gap to closed frontier systems, and Meta used its 23 July release to push the largest open model into the same conversation as GPT-4o and Claude. Llama 3.1 arrived in three sizes, 8 billion, 70 billion and 405 billion parameters, with the 405B flagship described by Meta as the first openly available model at frontier level. The release extended context to 128,000 tokens across the family and added support for eight languages.

The 405B model is a dense transformer trained on more than 15 trillion tokens using over 16,000 H100 graphics processors, and the 8B and 70B variants were upgraded to the same 128,000-token context. All three sizes use grouped-query attention and support English, German, French, Italian, Portuguese, Hindi, Spanish and Thai. Meta said the 405B matched leading closed models on general knowledge, maths, tool use and multilingual translation, claims that the company's own benchmarks support and that independent replication had not yet confirmed. The models were released under the Llama 3.1 Community Licence, with weights on llama.meta.com and Hugging Face.

The 405B's scale changes what an open model can be used for. Meta highlighted synthetic data generation and distillation, where a large model teaches a smaller one, as workflows that previously required a closed API. The licence was revised to let developers use Llama outputs, including from the 405B model, to improve other models, a change that addresses a long-standing restriction in earlier Llama terms. Day-one partners included AWS, Azure, Google Cloud, NVIDIA, Databricks, Groq, Dell and Snowflake, and Meta said more than 25 partners offered services at launch.

Deployment remains the practical constraint. The 405B instruct model needs roughly 810 GB of video memory in full precision, and even quantised versions require a cluster of high-end accelerators, while the 8B model runs on about 16 GB and suits a consumer graphics card. Meta paired the release with Llama Guard 3 and Prompt Guard safety classifiers, and the 405B was available in the United States through WhatsApp and meta.ai. The company said Llama models had been downloaded more than 300 million times across all versions.

Frontier comparisons rest on Meta's evaluation, and the technical report published the same day presents results from the company's own harness rather than a neutral benchmark. The custom licence is not an open-source licence in the strict sense, and the 405B's hardware requirements limit independent use to well-resourced teams. Multilingual support covers eight languages, a fraction of the range offered by the largest closed models. The safety classifiers are trained and evaluated by Meta. Real-world agentic and coding performance will be tested by developers in the weeks after release.

Independent benchmarks and third-party deployments will determine whether the 405B truly matches the closed frontier models, especially on agentic tool use and long-context tasks. The licence change and the partner ecosystem will shape adoption among enterprises that need control over weights and outputs. For smaller teams, the 8B and 70B variants are the practical entry point, while the 405B stays a research and cloud-deployment model for now.
