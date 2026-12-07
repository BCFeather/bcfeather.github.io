---
slug: "a-single-model-translates-200-languages-and-raises-quality-by-44-per-cent"
title: "A single model translates 200 languages and raises quality by 44 per cent"
date: "2024-06-05T09:00:00+08:00"
categories: [technology]
description: "No Language Left Behind trained one sparse mixture-of-experts model on mined low-resource data, evaluated 40,000 translation directions and beat the previous state of the art by 44 per cent in BLEU on average."
---

Translation systems work well between a dozen languages and poorly between the rest, and the seven thousand languages of the world are not distributed evenly across the training data. A model that improves French and German makes the digital gap wider, since the languages with no data fall further behind. A model that improves French and German widens the gap for a language with no corpus at all.

A paper in *Nature* on 5 June describes a model trained to close part of that gap. No Language Left Behind is a single conditional model built on a sparsely gated mixture of experts, and it covers 200 languages in one set of weights rather than in 200 separate systems. Two hundred languages in one set of weights is the claim, and the weights are shared rather than duplicated.

Mining addressed the data problem. New techniques extracted parallel sentences for low-resource pairs from monolingual corpora and from the web, which is where the sentences exist but are not labelled as translations. Data for a language with a million speakers is usually present somewhere and merely unfound. Parallel sentences exist on the web for many pairs, but nobody has labelled them as translations.

Capacity is shared by the architecture. A mixture of experts routes each token to a subset of parameters, so a language with little data borrows from languages with a lot while keeping some parameters of its own, and the sharing is what transfer learning means at this scale. A language with little data borrows from languages with a lot while keeping some parameters of its own.

Evaluation covered 40,000 translation directions with a benchmark built for the purpose, human ratings and a toxicity detector that works in every covered language. Against the previous state of the art, the average gain was 44 per cent in BLEU, which is a large improvement for a field that counts a point or two. Forty thousand directions is a number that only a benchmark built for the purpose can evaluate.

Release terms matter for the digital divide argument. The model and the benchmark were made available for non-commercial use, which lets a linguist or a ministry build on them without a licence, and the benchmark itself becomes a way to hold future systems to account. The benchmark also becomes a way to hold future systems to account for the languages they claim to serve.

Quality still varies with the amount of data, and a language with a few thousand speakers will be worse than one with a hundred million. The claim is that the floor has risen, and a floor is what a community needs before it can argue for more. A language with a few thousand speakers will remain worse than one with a hundred million. The claim is that the floor has risen, and a floor is what a community needs before it can argue for more.
