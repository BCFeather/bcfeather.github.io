---
slug: "a-language-model-that-negotiates-wins-at-human-level-in-the-game-of-diplomacy"
title: "A language model that negotiates wins at human level in the game of Diplomacy"
date: "2022-12-09T17:03:00+08:00"
categories: [technology]
description: "Cicero combines a language model with planning, reads intentions from messages, and scores more than twice the human average across 40 online games."
---

Diplomacy is a seven-player game in which nobody moves without a conversation, and the conversation is the game. Alliances are proposed in prose, broken in prose, and the board records only the result. An agent that plays well has to negotiate as well as it plans. A board with seven powers is one where every move depends on a promise, and a promise depends on the sentence that carried it.

Cicero pairs a language model with a planning and reinforcement learning stack. The model reads the messages it receives, infers what the other players believe and intend, and writes replies that serve its own plan. Talking and moving form one loop rather than two modules. A belief about another player is a distribution over intentions, and the plan is chosen against that distribution rather than the board.

Truthfulness is the design constraint, since a model that lies well would win games and teach the wrong lesson. Cicero's dialogue is grounded in the plan it is executing, so what it says about its intentions is what it will do. A negotiator that keeps its word is a negotiator others can model. A model that states a plan and follows it is one whose words are a commitment, and a commitment is what makes a coalition last a turn.

Forty games in an anonymous online league produced a score more than double the human average, and a place in the top 10 per cent of participants who played more than one game. Anonymous play removes the advantage of a reputation, which makes the result a measure of the agent alone. A league of anonymous games is one where every opponent is unknown, and an unknown opponent is the case a strategy must survive.

The game's difficulty is that an ally today is an opponent tomorrow, and a plan has to survive that reversal. Cicero plans across the whole board and reconsiders when a conversation changes the balance, which is what a human does at the table. A reversal of alliance is the event the game is built around, and a plan assuming a fixed partner fails at the reversal. A negotiation that changes the balance is the reason a plan has to be revisable.

Language is the interface, and that is why the result matters beyond games. An agent that can explain a plan and hear a counter-offer is an agent that could work with a person on a task with no rules. A task with no rules is one where negotiation is the work, and language is the only channel such a task offers.

The claim is human-level play in one game, and the lesson concerns integration. A language model alone negotiates without a plan, and a planner alone cannot negotiate, so the combination is the contribution. A language model that plans is the architecture the result recommends, and the architecture is the transferable part.
