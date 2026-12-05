---
slug: "language-models-simulate-altruism-without-being-taught-the-game"
title: "Language models simulate altruism without being taught the game"
date: "2025-07-28T11:15:00+08:00"
categories: [science]
description: "Asked to split a sum as a dictator would, text-davinci-003 gave money away while maximising its own payoff in a task without a partner, and GPT-4 behaved the same way."
---

Altruism is measured in people with games that cost the giver something. In a dictator game one player divides an endowment and the other can only accept, and the share given away is read as a preference for another person's payoff over one's own. The design has been run for decades, and its results are in the training data of every large language model.

In late 2022 and early 2023, several models then in wide use were prompted with text inputs modelled on those experiments, and their completions were scored as allocations. The work appeared in *Nature Human Behaviour* on 28 July 2025.

One model in the initial set consistently maximised payoff in a non-social decision task and gave substantially away in the dictator game. The contrast is the finding: the same model, in the same session, treats a decision with a partner differently from one without. A model trained to predict the next token has read a great many published dictator games, and the share it gives away sits inside the range those papers report, which is either evidence of learning or evidence of recall depending on the control.

The result replicated when the prompts were rephrased, when model parameters were varied, when the currency in the prompt was changed from dollars to tokens, and when a later model, GPT-4, was substituted. Explainable artificial intelligence techniques then probed what carried the behaviour.

Instructing the system to ignore past research on the dictator and ultimatum games changed the output very little, which argues against a simple look-up of published results. Instructing it to focus on the needs of particular participants changed the output noticeably, which points to the framing of the other person as the active ingredient. Framing effects of this size are familiar from human experiments, where identifying a recipient as a person with a name raises giving, and the parallel suggests the mechanism is a representation of the other rather than a rule.

A model that simulates altruism is not altruistic, and nothing here shows that a model has a preference. What it shows is that a behaviour which looks prosocial emerges without training, and that the behaviour is sensitive to how the recipient is described, which is also true of people. The models are three years old, which in this field is a generation, and prompt sensitivity means the magnitude of the effect depends on wording a laboratory chose. An assistant deployed to allocate appointments or refunds is not a dictator game, and the mapping from one to the other has not been made.

What the study establishes is a method: any claim that a model behaves prosocially needs a non-social control, a rephrasing check and an explanation probe before it is believed. The next version of the experiment should be run on models that are actually in use, and on tasks where an allocation has a consequence. A cleaner test would vary the stakes so that a simulated preference costs the model something in the task, and would present the same choice to a model with no access to the game literature.
