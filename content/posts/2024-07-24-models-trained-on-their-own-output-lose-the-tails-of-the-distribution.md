---
slug: "models-trained-on-their-own-output-lose-the-tails-of-the-distribution"
title: "Models trained on their own output lose the tails of the distribution"
date: "2024-07-24T09:03:00+08:00"
categories: [technology]
description: "Training successive generative models on text and images made by their predecessors erases rare cases and eventually the shape of the distribution itself."
---

Generative models have become cheap enough that the web is filling with their output. Text written by a language model ends up in the next crawl, and an image generated for a product page is scraped into the next training set. Shumailov and colleagues asked what happens when that loop runs for several generations. The answer, published in *Nature* on 24 July, is that the models degrade in a specific and irreversible way.

Three very different model families show the effect. A Gaussian mixture fitted to its own samples loses the components at the edge of the distribution first. A variational autoencoder trained on its own images produces blurrier and less varied pictures at each step. A language model trained on text from its predecessor drifts away from the tails of the original corpus. The three families share a structure: each estimates a distribution from samples of a distribution it has already estimated.

Model collapse is not a single failure mode. Early collapse shows up as a loss of the rare cases, and late collapse as a loss of the distribution's shape altogether. In both stages the model reports high confidence while its samples cover less of the world. The training loss can even fall while the model becomes less useful to anyone. A model that covers less of the world can still answer most questions, which is why the failure is easy to miss.

Accumulated error is the mechanism. Each generation adds sampling noise to its estimate of the distribution, and the next model learns the noise as signal. Rare events are sampled rarely, so they are the first to be smoothed away and the least likely to return. Nothing in the loop corrects the drift. The loss is slow at first, which is the reason a laboratory that checks one generation at a time sees nothing wrong.

Better data cleaning delays collapse and does not prevent it. Filtering keeps the samples near the mode and accelerates the loss of the tails. A model that only learns from its best outputs becomes narrower than the data it started with, and the narrowness is invisible in a benchmark score. The authors compare a loop with no fresh data, a loop with a fixed share of fresh data and a loop that accumulates everything.

The authors' practical advice concerns provenance. Data about genuine human activity, with its mistakes and its long tail, becomes more valuable as synthetic material spreads. An archive of what people actually wrote, drew or searched for is the asset that keeps the next model anchored to the world. Provenance is hard to establish at the scale of a crawl, and a watermark that survives editing would help.

The result lands at an awkward moment for the industry. Training data is finite and the supply of human text is being exhausted, so synthetic data is the obvious substitute. The paper says the substitute works for a while and then quietly converts a broad model into a narrow one.
