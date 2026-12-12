---
slug: "a-seven-billion-parameter-model-is-tuned-for-six-hundred-dollars"
title: "A seven-billion-parameter model is tuned for six hundred dollars"
date: "2023-03-16T09:35:00+08:00"
categories: [technology]
description: "Stanford researchers released Alpaca on 13 March, a LLaMA model fine-tuned on 52,000 generated instructions for under 600 dollars, and judged it against the model that wrote the instructions."
---

Researchers at Stanford released a model on 13 March that had been made by fine-tuning a seven-billion-parameter LLaMA on 52,000 instruction-and-response pairs, at a stated cost of under 600 dollars for the fine-tuning run. The claim attached to it was that the result behaved in conversation like a far larger commercial system.

Data were generated rather than collected, since each instruction was written by the researchers in the style of a user request and the responses came from a commercial text model. The student was trained to imitate the teacher on those pairs, which is a distillation pipeline assembled from a licence that permitted research use and a bill of a few hundred dollars of rented compute. The instruction set is small enough for a team to write in a fortnight, which is what kept the whole exercise at the price of a laptop.

Half a million dollars of model training became a day of rented time under that recipe. Fine-tuning touches a small share of the weights, the seven-billion backbone had already absorbed the language, and the instruction set is what teaches it to answer rather than to continue a page of text, which is the part of a chat model that the earlier releases had not published.

Judging was weaker than the headline, because the evaluation used 252 instructions scored by a language model as judge and the judge came from the same family as the teacher. A student trained to imitate that teacher was then measured by a relative of its own answer key, which inflates agreement on style as much as on substance.

Licence is the constraint the release ran into, since LLaMA's terms allowed research use and forbade commercial deployment, so a model fine-tuned from it inherits the restriction. The demonstration was published with a copy of the weights and a warning that it was for research, which left every company wanting the recipe to repeat it on a backbone it could license.

What the episode shows is where the barrier had moved, because the recipe is a page of code, the data are a day of prompts and the compute is a credit card limit. Scarcity has shifted to a base model that may be used commercially and to an evaluation that does not grade its own work.