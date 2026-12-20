---
slug: "a-reinforcement-learning-agent-finds-a-faster-way-to-multiply-four-by-four-matrices"
title: "A reinforcement learning agent finds a faster way to multiply four by four matrices"
date: "2022-10-06T17:03:00+08:00"
categories: [technology]
description: "AlphaTensor recasts matrix multiplication as a game over tensor decompositions and beats Strassen for several sizes, including \(4 \times 4\) matrices over a finite field."
---

Matrix multiplication is the primitive that most numerical work spends its time inside, and the algorithms that do it well were found by people who could hold the algebra in their heads. Fifty years after Strassen's two-level method, the space of possible algorithms remains mostly unexplored by hand. A multiplication that costs one operation fewer saves a fraction of a second per call and a megawatt hour across a data centre, which is why the constants matter more than the exponents suggest.

AlphaTensor turns the search into a single-player game. The state is a tensor to be decomposed, the move is a rank-one factor, and the reward is a correct algorithm with a small number of multiplications. A network trained on that game learns which decompositions pay. Games of this form are tractable because the search tree is finite and a correct move is verifiable, so the network can be trained without a human expert to imitate.

The agent found algorithms that beat the best known complexity for several matrix sizes. For \(4 \times 4\) matrices over a finite field it improved on Strassen's two-level routine, the first such improvement in half a century. The gain is small in arithmetic and large in precedent. The published algorithms are small enough to write down, and each lists the additions and the products it takes, so a compiler can schedule them without interpretation.

Correctness is certified rather than sampled. A discovered decomposition is a proof that the algorithm computes the product, so the search returns facts about the space instead of confident guesses. A certificate of that kind also marks a boundary, since a decomposition that cannot be found in a given factor space is evidence about rank rather than about search effort.

Speed on paper and speed on silicon differ. The same machinery can be pointed at a particular accelerator, and the algorithms it returns are tuned to that chip's instruction pattern, which is the version a compiler would want. A chip with a fused multiply-add unit rewards an algorithm that feeds it in a particular order, and one tuned to that order can beat a theoretically faster rival.

A search that finds a better algorithm is an existence proof about a landscape, and the landscape is vast. What the paper establishes is that the game formulation reaches it, and that the reward can be set to whatever a user cares about. The reward matters because the objective defines the problem, and a user who cares about memory traffic rather than multiplications can ask for that instead.

Whether the improvements survive in floating point stays open, since a finite field gives exact arithmetic and hardware does not. The result matters as a demonstration and as a tool, and the tool is now public. Optimization at the level of an algorithm is also an argument about where the next factor of two will come from, since process nodes no longer deliver them.
