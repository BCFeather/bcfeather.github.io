---
slug: "language-models-cooperate-in-prisoners-dilemma-and-stumble-at-coordination"
title: "Language models cooperate in Prisoner's Dilemma and stumble at coordination"
date: "2025-05-10T11:20:00+08:00"
categories: [society]
description: "Playing finitely repeated two-by-two games against each other, human-like strategies and real people, language models do well where incentives align against cooperation and poorly where players must settle on a convention."
---

A language model in a negotiation, a marketplace or a scheduling system is an agent in a game, and its behaviour will be judged by whether it cooperates when cooperation pays and defects when it does not. Benchmarks measure what a model knows; a game measures what it does when another agent responds. A model that answers questions well can still defect when the payoff matrix rewards it, and the two capabilities need different instruments.

The study in *Nature Human Behaviour* on 8 May uses behavioural game theory as the instrument. Models were paired in finitely repeated two-by-two games against each other, against fixed strategies that mimic human play and against human participants, and their choices were compared with the equilibria the games predict. Behavioural game theory supplies decades of human data on the same games, which gives the comparison a baseline a new benchmark would lack.

Results are consistent across models. Performance is strong in the iterated Prisoner's Dilemma family, where the incentive is to defect and the cooperative outcome requires reciprocity, and weak in coordination games such as the Battle of the Sexes, where players must agree on one of several equally good arrangements. In the Battle of the Sexes both players prefer a different outcome and both prefer agreement to disagreement, so the task is to converge.

That asymmetry is informative about mechanism. Reciprocity can be implemented by a rule that responds to the previous move, and a model that has read enough text about tit-for-tat can reproduce the rule. Coordination requires a shared convention that neither player can derive from the payoff matrix, and a model that cannot see the other player's signal has to guess. Human pairs solve it with a convention, and two models have no shared history unless the prompt supplies one.

The authors check that the behaviour is stable. Results hold across robustness checks including changes in framing and in the order of play, which is the minimum needed before a game result can be treated as a property of the model rather than of a prompt. Stability under reframing is the minimum claim, and it does not establish that the behaviour survives a different payoff scale.

Manipulation turns out to be easy. Giving GPT-4 additional information about the opponent shifts its play, which means the behaviour is a response to context rather than a fixed disposition, and any deployment that lets a user set the context lets the user set the strategy. That sensitivity is the practical risk, because one model can be made cooperative or exploitative by the information it is given.

Limits are those of the games. Two-by-two matrices with small payoffs are far from a market or a workplace, and the human comparison involves a few hundred participants playing for modest stakes. The result establishes a behavioural signature, not a prediction of how a model behaves when money and reputation are real. The contribution is a method, and the method can be pointed at richer games as models are deployed in them.
