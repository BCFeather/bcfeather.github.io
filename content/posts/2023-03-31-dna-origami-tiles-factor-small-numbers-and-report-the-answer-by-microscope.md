---
slug: "dna-origami-tiles-factor-small-numbers-and-report-the-answer-by-microscope"
title: "DNA origami tiles factor small numbers and report the answer by microscope"
date: "2023-03-31T10:20:00+08:00"
categories: [science]
description: "A DNA origami framework directs double-crossover tiles to multiply candidate primes and check them against a composite, then shows the result as a pattern of labels read by atomic force microscopy, as reported in *Science Advances*."
---

Difficulty of factoring large integers is what keeps public-key cryptography working, and it is also why factoring has been a test bed for unconventional computing, from quantum circuits to DNA strand displacement. A paper in *Science Advances* takes the molecular route literally: it builds a framework in which DNA tiles carry numbers, pair up, multiply and check, and then reports success through a pattern that a microscope can read.

Construction starts from a DNA origami framework with a cavity, inside which double-crossover tiles assemble in sequence. Overhangs on the tiles encode prime and composite integers, so the identity of a tile is written in its sticky ends rather than in a sequence readout afterwards. A computing motif multiplies candidate primes, a decision motif compares the product with the composite under test, and a reporting motif displays the verdict.

Reporting is the part that distinguishes this from a computation whose result nobody can see. The reporting tile carries a biotin label that binds streptavidin only when the check succeeds, so atomic force microscopy shows either a decorated tile or a bare one, and the presence or absence of the label is the answer. Nothing is sequenced after the fact, which means the readout costs one image rather than one sequencing run.

Demonstrations factor 6 and 15. Those are toy semiprimes, and the paper does not pretend otherwise, framing the work as an architecture rather than a factoring engine.

Architecture is what is interesting. Each step is local, driven by hybridisation between adjacent tiles, and the design separates the arithmetic from the readout so that a failure at any stage produces a visible absence rather than a wrong answer that looks right. That is a property worth having in molecular computing, where error rates are high and verification is usually the hard part.

Scaling is the open problem and the authors say so. The number of tiles and the assembly steps grow with the size of the number, and a scheme that needs a distinct tile for each candidate prime will not reach cryptographic sizes. Error rates in tile assembly also compound, and a single misincorporated tile can turn a valid factorisation into a false negative. Molecular computing has a long history of demonstrations that scale badly, and this one is honest about being a demonstration. The number of distinct tiles rises with the number of candidate factors, so the design is exponential in the input size rather than polynomial. That is the same wall classical algorithms meet, approached from the other side.

What the work establishes is that arithmetic can be embedded in a designed nanostructure with a built-in readout, which is a reusable idea whether or not factoring is ever its application. A framework that multiplies and compares could be adapted to other decision problems where the answer is a yes or a no, and where a microscope is a perfectly good detector.
