---
slug: "classical-algorithms-cut-the-claim-of-quantum-advantage"
title: "Classical algorithms cut the claim of quantum advantage"
date: "2022-01-26T09:44:00+08:00"
categories: [science]
description: "A faster way to compute loop hafnians lets a 100,000-core supercomputer emulate Gaussian boson sampling with up to 92 photons in months rather than the 600 million years previously estimated, and a classically samplable distribution passes the standard validation tests."
---

Gaussian boson sampling was proposed as a shortcut to a computation that classical machines cannot follow: interfere squeezed light in a network, count the photons that come out, and sample from a distribution that is hard to reproduce. Photonic experiments have since produced samples at a scale where the comparison became an argument about estimates rather than about measurements. The estimates are what a paper in *Science Advances* on 26 January 2022 attacked.

At the centre of the problem sits the loop hafnian, a matrix function whose evaluation dominates any classical emulation. The authors improved both the speed and the numerical accuracy of the calculation and then put the improved code on a supercomputer with roughly 100,000 cores. With that arrangement they emulated experiments up to 100 modes and 92 detected photons, a regime that includes the largest published photonic samples.

The result is a change of timescale by about nine orders of magnitude. What had been projected to take 600 million years now takes months, which moves the comparison from the impossible to the merely expensive. Expensive still counts as out of reach for a routine check, and the authors are explicit that their emulation does not reproduce the quantum device in real time, only its output distribution.

A second result is more uncomfortable for the field. The authors construct a distribution that is easy to sample classically and that nevertheless passes several of the tests used to certify that a boson sampling experiment has behaved as intended. Validation by those tests therefore does not establish that a device has performed a hard computation, which weakens the evidential chain that connects a photonic sample to a claim of advantage.

What the exchange clarifies is what the photonic experiments demonstrate. A device that samples from a distribution no classical computer can reproduce in reasonable time has done something a classical computer cannot do in reasonable time, which is a statement about algorithms and hardware together. The paper supplies the best current answer for one side of that comparison, and it does so with code and data that others can improve on.

None of this shows that photonic quantum computing cannot deliver an advantage. The emulation targets one architecture, one measurement scheme and the sizes that have been built, and it exploits structure in the specific distributions that those devices produce. A larger machine, or one with a different encoding, would move the boundary again, and the boundary is what the paper sets out to move. Published alongside the photonic results, such computations would keep both sides of the comparison current.

What the work does is replace a slogan with a number. Claims of quantum advantage rest on the best classical algorithm available at the time of comparison, and that algorithm improves. Keeping the two sides of the comparison honest requires exactly this kind of adversarial computation, published alongside the experiments.
