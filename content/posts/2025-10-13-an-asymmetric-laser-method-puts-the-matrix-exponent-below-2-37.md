---
slug: "an-asymmetric-laser-method-puts-the-matrix-exponent-below-2-37"
title: "An asymmetric laser method puts the matrix exponent below 2.371"
date: "2025-10-13T09:35:00+08:00"
categories: [science]
description: "A refined analysis of the laser method yields an exponent of 2.3713 for matrix multiplication, extending a two-year run of incremental improvements."
---

Matrix multiplication is the operation that everything else is built on, and its exponent has been the subject of a slow campaign since Strassen showed in 1969 that the naive count could be beaten. The current record stood at 2.371339, and a paper that takes it to 2.3713 is a small step in a field where small steps are the whole story.

The method is the laser method applied to a tensor built from a larger base case. The authors analyse the tensor with an asymmetric assignment of weights, which lets the same combinatorial structure yield a better bound than a symmetric analysis does, according to the preprint posted on 12 October 2025 and circulated through the usual repositories rather than through a journal. The improvement comes from a search over configurations rather than from a new construction, which is how the last four results in this line were obtained.

The exponent falls to 2.3713, a gain of four in the fifth decimal. That sounds negligible, and asymptotically it is not: a difference of \(10^{-4}\) in the exponent changes the running time of a multiplication of two \(10^{12}\) by \(10^{12}\) matrices by about 4 per cent. The practical reading is different again, since the constants in these algorithms are astronomical, and no implementation uses a base case of the size the analysis requires.

What the paper does not do is give an algorithm anyone would run. The construction multiplies matrices by grouping them into a tensor of order 40, and the memory it needs exceeds any machine that exists. The value of the line of work is the exponent itself, which tells the field how much room there is between the algorithms of today and the best possible, and that room is what keeps the search funded.

Verification in this area is unusually difficult, because the analysis is a long computation over a combinatorial object and a single mislaid coefficient can change the fifth decimal. The paper includes a program that recomputes the bound from the tensor data, which is the standard that the field has settled on since a widely publicised claim in 2019 failed to replicate. Anyone can run it, which is the closest thing to a proof the genre offers.

Whether 2.37 is close to the floor is unknown. The best lower bound is 2, from the rank of the tensor, and the gap between 2 and 2.37 is the space remaining. Progress has come in steps of \(10^{-4}\) for a decade, and no argument yet shows that the laser method can reach further than it has.
