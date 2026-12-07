---
slug: "longer-chatbot-explanations-raise-confidence-without-raising-accuracy"
title: "Longer chatbot explanations raise confidence without raising accuracy"
date: "2025-01-25T16:20:00+08:00"
categories: [technology]
description: "Users overestimate the accuracy of answers that arrive with default explanations, and added length increases their confidence even when the extra text contains no additional evidence."
---

A language model that states its confidence should let a reader calibrate, and a model that explains itself should let the reader check. Both assumptions have been tested separately and neither survived intact. The gap between how confident people are and how often the model is right has a name in this literature, and the explanation is usually blamed for closing it.

Work in *Nature Machine Intelligence* on 21 January from the University of California, Irvine measures two gaps at once. The calibration gap is the distance between human confidence in an answer and the model's own probability of being correct; the discrimination gap is how well a reader can separate correct answers from incorrect ones, compared with the model's ability to do the same.

Across multiple-choice and short-answer tasks, participants overestimated accuracy whenever an answer came with a default explanation. Longer explanations increased confidence further, including in the trials where the added length carried no additional evidence and the answer was no more likely to be right. Fluency functioned as a substitute for substance.

Explanation length is easy to increase and hard to justify. A model that produces three paragraphs where one would do gives the reader more surface on which to find a reason, and reasons that sound like reasons raise confidence whether or not they track the evidence. The study isolates that effect by holding the answer fixed and varying only the prose around it.

The intervention is straightforward. When explanations were rewritten to reflect the model's internal confidence, both gaps narrowed and readers formed a more accurate picture of when to rely on the system. Nothing about the model's knowledge changed; the text changed, and the judgement followed.

A design of this kind depends on a setting where the model has a usable internal probability, which is true for multiple choice and less true for open-ended generation. The participants were asked to judge answers rather than to act on them, and a decision with money or health at stake engages different scrutiny than a study task does.

Discrimination, the ability to tell right answers from wrong ones, improved less than raw confidence did, and that asymmetry is what makes the gap dangerous. A reader who cannot separate good answers from bad ones but feels more certain about all of them will defer in exactly the cases where deference costs most, and the error compounds through a workflow in which each answer shapes the next question. The practical implication is that explanation length is a design parameter with a measurable effect on trust, and one that currently runs the wrong way. A system that writes longer when it is unsure will be read as more authoritative at exactly the moment it deserves less. Reporting uncertainty in the text, rather than adding words around it, is the cheaper correction, and the experiment shows it works without retraining: the same model, told to write confidence into the sentence, moved both gaps in the right direction.
