---
slug: "the-quantum-fourier-transform-over-permutations-falls-from-cubic-to-five-halves"
title: "The quantum Fourier transform over permutations falls from cubic to five-halves"
date: "2026-12-11T08:50:00+08:00"
categories: [science]
description: "Replacing a long uncompute loop with oblivious amplitude amplification cuts the gate count of the Fourier transform over the symmetric group by a factor of the square root of n, in a preprint posted on 10 December."
---

The Fourier transform over the symmetric group is the ingredient that makes a quantum algorithm able to treat permutations as a space to be summed over, and its cost has been the obstacle since Beals gave an inductive construction in 1997. A preprint posted on 10 December reports a circuit that needs on the order of n to the power five halves one- and two-qubit gates, against the n cubed of the best previous construction, with a qubit count that stays near linear in n.

One step accounts for the saving, since the Beals construction builds the transform recursively over subgroups, and at each level it uncomputes an ancilla register in a loop that takes order n steps. The new work replaces that loop with an oblivious amplitude amplification protocol that takes order root n steps, which is where the square root in the overall count originates, since the loop sits inside the recursion rather than beside it.

Amplitude amplification is normally a search primitive, and using it to uncompute is a change of role rather than a change of algorithm. A register that has been used and must be returned to its initial state is a state that has to be found again, and if the finding can be done coherently and without measuring, the cost of erasure becomes the cost of a rotation rather than the cost of a walk.

Resource estimates for arbitrary n are published in an open repository, with the constant factors identified, which matters more than the asymptotic exponent for any implementation that might be attempted on a small machine. A transform whose leading term is small but whose constant is enormous is not yet a transform anyone can run.

Two caveats belong to the result. The first is that the improvement is in gate count rather than in depth, and a recursive construction with amplitude amplification at every level can produce a circuit that is hard to schedule on a device with limited connectivity. The second is that the comparison is with a 2026 construction built on the same Beals recursion, so the advance is a better inner loop and not a different architecture. For the algorithms that consume this transform, the relevant question is whether they can be recompiled against the cheaper version without a compensating growth elsewhere, and that work has not been done.
