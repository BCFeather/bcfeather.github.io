---
slug: "a-neural-decoder-keeps-a-neutral-atom-array-running-as-atoms-disappear"
title: "Vacancy-aware decoder keeps a neutral-atom array running as atoms disappear"
date: "2026-12-13T00:45:00+08:00"
categories: [science]
description: "A single convolutional network grown from distance three to nineteen decodes surface-code syndromes and estimates where atoms have been lost, cutting logical errors and replacement counts at the same time."
---

Neutral-atom processors lose atoms, and the loss is not a rare accident that a calibration step can remove. A vacancy changes the syndrome pattern that the decoder is reading, so an error-correcting code that assumes every site is occupied will assign the wrong correction, and the usual remedy is to stop, reload the array and start again. Work posted to arXiv on 11 December describes a decoder that handles the vacancy as part of the same problem, using one convolutional network for the syndrome and for the estimate of where the holes are.

The architecture is called ASCEND, and its designers grew it rather than training it from scratch at the final size. A model is trained at distance three, then extended to five and onward to nineteen, with each step starting from the weights of the previous one. At distance nineteen under circuit-level noise at a physical error rate of 0.005 the grown network reaches a logical error rate 0.15 times that of envelope matching and 0.44 times that of the correlated variant of the same matching decoder.

Speed matters as much as accuracy, because a decoder that cannot keep up with the cycle time is a decoder that is not used. ASCEND uses only feed-forward convolutions, with no recurrent state carried between rounds, so each round is evaluated once. In streaming mode it holds a stable logical error per round across 1,025 rounds at distance nine, and between distances three and nine it runs at 0.24 to 0.74 times the error rate of envelope matching.

The loss estimate is what makes closed-loop operation possible. An extra output head predicts a per-site probability of loss, and those predictions drive atom replacement while the computation continues. At distance seven, under a projected rubidium noise model and with a one-round delay in the feedback, the controller nearly halves the logical error per round compared with the best periodic schedule, and it does so with about one sixth as many replacements.

Two results suggest the network is not merely fitted to the noise it saw. Training data came from error rates between 0.01 and 0.05, and the decoder still performs at 0.005, which is where the headline figures were measured. Growing the model also pays, since after 1,750 updates, models extended from smaller codes outperform models of the same size initialized at random.

What the paper does not show is a demonstration on hardware. The rubidium numbers are projections from a noise model, the feedback delay is set by assumption, and the largest code reported is simulated. Atom loss in a real array also arrives in bursts when a laser or a vacuum event disturbs a region, a pattern that the per-site head may handle less gracefully than independent loss. The claim to watch is the unification, since a decoder that reads loss flags and a controller that acts on loss estimates are usually separate pieces of software with a hand-off between them.