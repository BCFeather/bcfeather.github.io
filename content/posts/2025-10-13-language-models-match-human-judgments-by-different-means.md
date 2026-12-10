---
slug: "language-models-match-human-judgments-by-different-means"
title: "Language models match human judgments by different means"
date: "2025-10-13T09:03:00+08:00"
categories: [technology]
description: "Six models reproduced expert ratings of news domains while relying on lexical associations rather than contextual reasoning, which the authors call an illusion of knowledge."
---

Evaluative judgement is the task that large language models are being asked to perform most often. A model decides whether a source is credible, whether a claim is supported, whether a document is relevant. Each decision looks like a classification and each one is actually an argument about evidence. A judgement is a claim about evidence, and a classifier that skips the evidence can still land on the right label.

A study in the *Proceedings of the National Academy of Sciences* on 13 October compares six models with expert ratings from NewsGuard and Media Bias/Fact Check and with judgements from human participants. Both the models and the people followed the same procedure inside an agentic framework: choose criteria, retrieve content, produce a justification. Matching the procedure is what makes the comparison fair. Recruiting participants for the same task is what turns a benchmark into a comparison of mechanisms.

Outputs aligned closely, and the reasons did not. Analysis of the stated criteria showed that models weighted lexical cues, such as the wording of a domain name or a phrase in a headline, where people weighted retrieved evidence. Statistical priors learned from training text can produce a correct answer through an incorrect route, and a benchmark that scores only the answer cannot see the difference. A domain name is a strong cue in the training data, and a model that learns it looks accurate on a benchmark built from domains.

The consequences are systematic rather than random. The authors report political asymmetries in which sources were judged credible and a tendency to confuse fluent language with reliable content. They name the second effect epistemia, the appearance of knowledge that survives because nothing in the interaction demands verification. An asymmetry that runs in one direction is a bias and one that runs in both is a shortcut, and the paper finds both.

Delegation is where the finding acquires weight. A person who checks a source learns something about how to check a source, and a person who reads a model's verdict learns only the verdict. The paper argues that outsourcing the judgement shifts the underlying heuristic from reasoning towards pattern matching, which is a claim about the user rather than about the model. A user who cannot see the reasoning cannot correct it, which is the practical cost of a fluent verdict.

The design cannot fully separate the two. A model trained on text written by people inherits their associations, and a human judge also uses shortcuts, so the comparison is between two approximations rather than between a shortcut and a proof. What the experiment establishes is that the shortcuts differ, and that the difference is invisible in the output. Human judges use shortcuts too, and the interesting claim is that the two sets do not overlap.

For anyone deploying a model in an evaluative role, the implication is about auditing. Checking agreement with expert labels is cheap and insufficient, since agreement is compatible with a completely different mechanism. Asking a model to show its criteria and then checking those criteria against the retrieved evidence is the more expensive test, and it is the one that would have caught this. An audit that asks for the evidence behind a verdict is expensive, and it is the only audit that tests the mechanism.
