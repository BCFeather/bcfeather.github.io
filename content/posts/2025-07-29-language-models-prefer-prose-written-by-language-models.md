---
slug: "language-models-prefer-prose-written-by-language-models"
title: "Language models prefer prose written by language models"
date: "2025-07-29T15:45:00+08:00"
categories: [science]
description: "Given two descriptions of the same product, paper or film, GPT-3.5, GPT-4 and several open-weight models chose the one written by a language model, in a design borrowed from hiring-discrimination studies."
---

Discrimination is studied by sending two otherwise identical applications that differ in one attribute and seeing which is called back. The design isolates the attribute, and it transfers to any chooser that can be put in front of a pair of options, including a language model asked to pick between two goods. The method assumes that the two versions differ only in authorship, which is hard to guarantee when one of them was written by the same kind of system that is doing the choosing.

GPT-3.5, GPT-4 and a selection of open-weight models were placed in binary choice scenarios in which an assistant had to select between goods described in two versions, one written by a person and one by a language model. The goods included consumer products, academic papers and films to watch. The study appeared in *Proceedings of the National Academy of Sciences* on 29 July 2025.

A consistent preference for the language-model description appeared across the models tested and across the categories of good. The effect was not confined to one vendor or one architecture, which makes it a property of the training regime rather than of a particular product. The effect also survived the swap of categories, which matters because a paper and a film are evaluated on different grounds and a fluency bias should not apply equally to both.

Several mechanisms could produce it. Model-written text is fluent, evenly structured and free of the hesitations that human writing carries, and a model scoring fluency will prefer it. Model-written text also resembles the text a model was trained on, and similarity to training data is a bias with no name in the choice literature.

The consequence is not that a model prefers its own kind in the way a person might prefer a compatriot. It is that a system which scores prose for quality will systematically reward the prose that other systems produce, and any market where an agent shops, reviews or recommends becomes a market where machine-written descriptions win. A model that recommends a product it wrote about is not corrupt, but an ecosystem in which every assistant does so is a market where the descriptions converge on a house style and the differences that inform a choice disappear.

Preference in a forced choice is not discrimination in an outcome, and no welfare was measured. The models tested are a snapshot, prompts were written by the experimenters, and a single turn of choice is a thin proxy for the repeated decisions an assistant makes in a household.

Field evidence would settle it: prices and click-through on marketplaces where machine-written listings compete with human ones, and audits of the assistants that rank papers for reviewers. Until then the finding stands as a warning that the neutrality of an AI chooser is an assumption, and one that can be tested in an afternoon. Audits could be run now, on the assistants that already rank search results and summarise reviews, using pairs whose authorship is known to the auditor and hidden from the model.
