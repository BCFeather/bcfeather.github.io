---
slug: "alphaproof-reaches-silver-medal-standard-with-formal-proofs"
title: "AlphaProof reaches silver-medal standard with formal proofs"
date: "2025-11-12T09:03:00+08:00"
categories: [science]
description: "An AlphaZero-style agent trained by reinforcement learning inside Lean solved three of the five non-geometry problems at the 2024 International Mathematical Olympiad, reaching silver-medal level."
---

A language model can write a proof that looks right and a proof that is right, and the difference is a checker. Formal mathematics removes the ambiguity by demanding that every step follows from an axiom or a lemma, which makes it a natural environment for reinforcement learning and a brutal one for a model that guesses. A proof assistant is a harsh teacher and an honest one, since it either accepts a step or it does not.

A system reported in *Nature* on 12 November learns to find proofs in Lean. AlphaProof is AlphaZero-inspired: it searches for a proof and trains on the proofs it finds, starting from millions of problems that were auto-formalized from existing statements. For the hardest problems it runs test-time reinforcement learning, generating millions of related variants at inference and training on them. Test-time training converts compute into a problem-specific policy, and it is why days of search are affordable.

Its benchmark was the 2024 International Mathematical Olympiad. The system solved three of the five non-geometry problems, including the competition's hardest, and with AlphaGeometry 2 it reached a score equivalent to a silver medal. That is the first medal-level performance by a machine. Three of five is not a clean sweep, and both unsolved problems were geometry.

Compute is part of the result. Solving those problems took days of machine time, which is a long way from a chatbot answering in seconds and a short way from a research assistant that a mathematician would use. A proof that takes a week is still a proof, and the economics of the search will improve. Days of compute per problem is a cost that a competition tolerates and a company does not.

Formalization is the bottleneck the paper does not remove. A problem has to be stated in Lean before it can be solved in Lean, and translating a competition problem is easy while translating a research conjecture is not. Auto-formalization supplied the training data, and it is also the rate-limiting step for new problems. Auto-formalization is translation, and a translation error produces a statement that is provable and not the intended one.

Comparison with AlphaGeometry is instructive. Geometry has a decision procedure and the earlier system exploited it, while algebra and number theory need search. AlphaProof's contribution is a search that works without a procedure, which is the general case and the reason the result matters beyond competitions. Search without a decision procedure is the general case, and it separates this result from the geometry system.

What a silver medal does not show is mathematical taste. Choosing which conjecture to attack is a judgement that no benchmark measures, and the problems at the olympiad were selected to be solvable in a day by a clever teenager. A system that can close a gap in a proof someone else has outlined is the more useful tool, and it is the next target. Taste is the part of mathematics that no benchmark rewards, and it is where a tool and a colleague differ.
