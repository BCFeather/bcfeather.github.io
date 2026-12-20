---
slug: "replay-sequences-assemble-a-puzzle-from-its-pieces"
title: "Replay sequences assemble a puzzle from its pieces"
date: "2023-10-07T09:20:00+08:00"
categories: [science]
description: "A *Cell* study of people solving compositional puzzles finds that the hippocampus and the prefrontal cortex replay the elements in ordered sequences, each sequence acting as a hypothesis about how the parts fit together."
---

Compositional reasoning is the trick of reusing familiar pieces in an unfamiliar order, and the brain has to build that order somewhere. A paper in *Cell* on 6 October reports where: the hippocampus and the prefrontal cortex, working together, replay the pieces in sequences that amount to candidate arrangements. Participants solved a series of visual puzzles, each of which could only be answered by combining a set of elements, and the same elements recurred across puzzles so that their changing roles could be tracked.

Functional magnetic resonance imaging showed that patterns in the frontal cortex and the hippocampus described relations among the elements, not the elements themselves. An element that appeared in two different puzzles carried a different partner structure in each, and the distance between representations tracked how the pieces were joined. A code of that shape can generalize to a combination never seen, which a code built from individual features cannot do. A representation that encodes the relation between two elements can be reused wherever those elements appear, whatever their positions in a new problem.

Magnetoencephalography, with millisecond resolution, caught the assembly in progress. Brief sequences of reactivated representations appeared after each puzzle was shown, and each sequence constituted one hypothesis about how the parts fitted together. Early sequences favoured the joins that past puzzles made predictable, and later ones moved towards the pieces whose role was still uncertain, converging on the arrangement that solved the problem.

Replay is well known from studies of place cells, where rodents run through maze routes while asleep or paused at a choice point. That literature treats replay as consolidation or as planning, and the new work gives it a third job: generating candidate structures in a space of possible combinations. The same mechanism that rehearses a route can assemble a puzzle, because a route is itself a composition of places.

The authors argue that this reframes two functions usually kept apart. The hippocampus is cast as a store of elements and the prefrontal cortex as the operator that arranges them, and replay is the channel between the two. Compositional inference then needs no dedicated reasoning module, because a system that can resample its own memories in order already has the machinery for hypothesis testing.

The evidence is correlational in the strict sense, since decoding accuracy rises and falls with behaviour rather than with a manipulated variable. Sequences are inferred from patterns of activity, and the ordering of decoded content is a model output as much as a measurement. A causal test would need the sequences interrupted, and the paper does not attempt one. The decoding also depends on assumptions about how the sensor signal mixes sources, and the authors report controls for that.

What the result offers is a computational bridge that machine learning already exploits. Models that rehearse sampled combinations, such as generative replay in continual learning, face the same trade-off between stability and flexibility. If the brain solves it with sequences of remembered parts, then the design lesson for artificial systems is that memory and reasoning should share a substrate, and that replay is where the sharing happens.
