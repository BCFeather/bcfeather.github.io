---
slug: "a-model-free-agent-learns-stratego-from-scratch-and-reaches-the-top-three-online"
title: "A model-free agent learns Stratego from scratch and reaches the top three online"
date: "2022-12-02T14:03:00+08:00"
categories: [technology]
description: "DeepNash plays the imperfect-information board game at expert level without search, using game-theoretic reinforcement learning from self-play."
---

Stratego hides each piece's identity from the opponent, so a player must reason about what the other player knows and what a move reveals. Chess is a game of search and poker a game of incomplete information, and Stratego asks for both at once. A piece that could be a bomb or a scout is a piece a player must bet on, and the bet is the game. A hidden identity is information the opponent infers from behaviour rather than reads from the board.

DeepNash learns the game without search, which is the unusual choice. A model-free method trained by self-play on a game-theoretic objective learns a policy no fixed opponent can exploit. No tree is built at play time, so the cost of a move is a forward pass. A policy is a mapping from the visible board to a move, and a mapping fixed at play time cannot be exploited by a search. A forward pass per move is a cost a tournament server can pay many times over, since it needs no simulator.

An objective of that form supplies the guarantee. A policy trained towards a Nash equilibrium is one an adversary cannot beat in the limit, and an equilibrium policy is the right target for a game with hidden information. An equilibrium in a two-player zero-sum game is a pair of strategies where neither can gain by deviating alone. An objective that rewards unexploitability is one a self-play loop can optimize without a human opponent in the loop.

DeepNash beat the previous state of the art in Stratego and reached the top three of the Gravon platform for 2022 and for all time. A top-three place among human experts is the operational meaning of expert level. A platform ranking is an external check, and an external check separates a demonstration from a claim.

A year-to-date ranking is a different claim from an all-time one, and the paper reports both. All-time includes players who have stopped competing, which makes the comparison broader and less direct. A comparison against retired players is the weaker of the two, since their play reflects an earlier level of the field. A ranking for a calendar year excludes players who did not compete that year, and the exclusion narrows the field.

Self-play is the training data, and the game supplies its own curriculum. A method that needs no human games is a method that could be pointed at another game with the same structure and no annotation. A curriculum supplied by the game is one a researcher does not have to design, and designing one is the usual bottleneck.

A list of classic board games machines had not mastered is what the paper closes, and it closes it without search. Game-theoretic learning at this scale is the general lesson, and Stratego is the demonstration. A method without search is also one without a simulator at play time, which is what a deployed agent would need.
