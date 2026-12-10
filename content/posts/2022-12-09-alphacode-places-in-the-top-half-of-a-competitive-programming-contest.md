---
slug: "alphacode-places-in-the-top-half-of-a-competitive-programming-contest"
title: "AlphaCode places in the top half of a competitive programming contest"
date: "2022-12-09T09:03:00+08:00"
categories: [technology]
description: "A system that generates millions of candidate programs and clusters them down to ten submissions reaches the top 54 per cent of Codeforces competitors."
---

Competitive programming poses a problem in prose and expects working code within a time limit, which makes it a test of reasoning rather than of syntax. A model that imitates code has no way to check itself, since the only judge is a hidden set of tests. The pass rate of a single sample is therefore low, and a low pass rate is what an imitative system produces. AlphaCode was built for that regime. It generates many candidates rather than one. Millions of programs per problem are affordable if sampling is cheap.

Training starts from public code and continues on curated competitive problems with their tests, so the model sees the shape of a correct answer. Sampling then proceeds at scale, and scale is where the second idea enters. Candidates are filtered by running them against the example tests that ship with each problem, which removes most of them. A problem with three examples is a problem with three cheap filters. A filter that removes most candidates is cheap and decisive, since a program that fails an example is wrong by definition.

Survivors are clustered by the behaviour they exhibit on generated inputs, and one submission is drawn from each cluster. Ten programs per problem is the budget a contest allows, and ten is what the clustering delivers. Diversity matters because ten variations on one wrong idea fail together. A cluster is a hypothesis about a solution, and ten hypotheses cover more of the space than ten samples of one.

A simulated evaluation placed the system in the top 54.3 per cent of competitors on recent Codeforces rounds. That is a percentile and a place in the field, and the percentile is the first result of its kind. A model at that rank would finish ahead of half the entrants in a real contest.

Scale is the mechanism and the cost. Millions of samples per problem is a compute bill a laboratory can pay and a person cannot, so the method demonstrates what sampling buys rather than offering a tool for a laptop. A compute bill is also a research agenda, since a cheaper sampler would make the method available to a smaller group.

Filtering and clustering do the work a person does with intuition, and both depend on tests the problem statement does not supply. A system that needs example tests is a system a contest without them would defeat. A clustering step is also a diversity step, and diversity is what the ten-submission budget buys.

The paper marks a threshold in code generation, since competition-level problems had been the case where imitation failed. A pass rate at the median of a contest is the point where the question changes from whether a model can code to how a model should be used. A contest is a benchmark with a hidden test set, and a hidden set is the hardest evaluation a code model can face.
