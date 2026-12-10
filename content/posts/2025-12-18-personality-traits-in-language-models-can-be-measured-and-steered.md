---
slug: "personality-traits-in-language-models-can-be-measured-and-steered"
title: "Personality traits in language models can be measured and steered"
date: "2025-12-18T09:03:00+08:00"
categories: [technology]
description: "Administering validated personality inventories to eighteen language models found reliable trait structure in some prompting configurations, stronger in larger and instruction-tuned models, and traits could be shifted along chosen dimensions."
---

A language model answers in a style, and a style is what a personality questionnaire measures. The analogy is uncomfortable and useful, since it gives a decade of psychometrics a new object and gives anyone deploying a chatbot a way to describe what the chatbot is like. A questionnaire is an instrument for a construct, and a construct is only as good as its predictions.

A paper in *Nature Machine Intelligence* on 18 December administers personality tests to eighteen models and validates the instrument. The authors adapted inventories that were designed for people, ran them across prompting configurations, and checked whether the resulting scores behaved the way a measurement should. Adapting an inventory designed for people is the methodological bet, and the paper tests it rather than assuming it.

Reliability and validity held in some configurations and not others. Scores were stable across repeated administration when the prompt was fixed, and they predicted behaviour on related tasks. Under other configurations the same model produced a profile that had no internal structure, which is a warning about how such tests are usually run. A profile that changes with the prompt is a profile of the prompt rather than of the model.

Model size and instruction tuning improved the psychometrics. Larger models produced more coherent trait structure, and instruction-tuned models produced profiles that behaved like human ones on the validation tasks. A base model completing text is a different object from an assistant answering a questionnaire. Behaviour on related tasks is the criterion that separates a measurement from a description.

Shaping is the result with commercial weight. Personality in the output could be moved along chosen dimensions to match a target profile, which is what a company building a customer service agent wants. A trait is then a parameter rather than a property, and a parameter can be set by whoever owns the deployment. Shaping a trait is easy once the trait is measurable, and measurability is what makes the ethics urgent. Trait scores that predict behaviour on a negotiation task would be evidence of something real, and the paper reports only questionnaire consistency.

Ethics is not an afterthought here. A model that mimics warmth will be trusted more than one that does not, and the trust will be extended to claims the warmth does not support. Manipulation through style is older than software and cheaper with software. A user cannot see the parameter and can see only the manner, which is the asymmetry that makes style a lever.

Value comes from making the claim testable. Saying that a model has a personality is a metaphor until someone administers an inventory, checks reliability and validates against behaviour. The paper does that, and the result is a method rather than a verdict on whether models are persons. Whether a model is a person is philosophical, and whether it has a personality is empirical.
