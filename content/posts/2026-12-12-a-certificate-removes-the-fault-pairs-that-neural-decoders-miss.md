---
slug: "a-certificate-removes-the-fault-pairs-that-neural-decoders-miss"
title: "Exhaustive enumeration certifies the fault pairs neural decoders miss"
date: "2026-12-12T09:40:00+08:00"
categories: [science]
description: "Counting every one- and two-fault set in a distance-five surface code showed that two widely used neural decoders miss a handful of pairs, and adversarial training against the exact count removed them."
---

A surface code of distance d is supposed to correct every set of up to t = floor((d-1)/2) faults, which is the reason its logical error rate is expected to fall as p to the power t+1. A team reports in a preprint posted on 7 December a check of that claim, carried out the hard way, by treating each mechanism in the circuit's detector error model as one fault and enumerating every set of one and two of them exactly, rather than sampling. The count is finite and small enough to run, which turns a guarantee about a code into a test that a decoder either passes or fails.

Two graph neural network decoders of the kind published by Lange and colleagues fail on 27 of 1.4 million fault pairs at d = 5 and on 8 of 18.1 million at d = 7, while the pre-decoders that NVIDIA ships with its own stack fail on hundreds of pairs at d = 5. The failures are rare and specific, and they are the ones that matter, because a pair of faults that a decoder maps to the wrong correction is a logical error that the code's distance was meant to exclude.

Adversarial training with an exact inner loop supplies the repair, because instead of searching over perturbations approximately, the training procedure enumerates the fault pairs, finds the ones the network gets wrong, and repeats until the enumeration finds none, at which point the certificate is the stopping rule. The method removed every pair failure of the graph network in five of five seeds at d = 5 and in three of three at d = 7, where the certificate covers pairs and not triples. Applied to the NVIDIA pre-decoders it worked in three of four runs, at the cost of up to 5.5 per cent more failures on held-out sets.

For a decoder that has to stand on its own, that is the fix. For a decoder inside a larger stack, the authors propose a cheaper guard, a lookup table that handles every set of up to three faults by construction and is consulted before the network. With the guard, the released graph network runs at 0.50 times the logical error rate of a matching decoder at a physical error rate of \(2\times10^{-4}\), with a 95 per cent interval from 0.45 to 0.55, and pair-certified training moves the figure to between 0.46 and 0.47, a shift that is significant for some seeds only.

Limits are stated plainly, with triples left uncertified at d = 7, the enumeration grows quickly with distance and with the number of fault mechanisms, and a certificate for pairs says nothing about the correlated errors that a real device produces when a single event flips several detectors. The guard's table is also a function of the code and the noise model, so it has to be rebuilt when either changes.

The interest of the result is the method rather than the two decoders it was applied to. A code's distance is a promise about what can be corrected, and until the fault sets are enumerated, the promise is about the code and not about the software that reads its syndromes. Neural decoders are the fastest available, and this paper shows how to check whether the speed has cost anything, with a certificate that comes with the training run rather than after it.