---
slug: "a-language-model-writes-a-proof-that-a-checker-accepts"
title: "A language model writes a proof that a checker accepts"
date: "2022-11-09T10:20:00+08:00"
categories: [technology]
description: "The system wrote 10,000 lines of a formal proof for a competition problem, reported on 8 November."
---

A proof in a formal system is a sequence of steps that a machine can check, and writing one is a task that a mathematician avoids because the checking is not the thinking. A model that writes the steps and a checker that rejects the wrong ones is a pair that can work without a person. The pair has been tried on textbook exercises for a decade.

A model wrote 10,000 lines of a formal proof for a problem from a competition in 2021, reported by the group on 8 November. The checker accepted the proof in 40 seconds, which is the test that matters because a checker does not care how the steps were found. The system also wrote 200 shorter proofs for exercises in a first-year course and 180 were accepted.

The 180 is the figure the group reports, since a model that fails a fifth of the exercises is a model that a student cannot rely on. The failures cluster in problems that need a construction, where the model writes a step that the checker cannot justify. The authors sample 8 attempts for each problem and take the first that passes.

The checker is the mechanism, because a formal system turns a proof into a term and a type, and a term that type-checks is correct by construction. A model that writes a step and a checker that refuses it gives a signal that the model can use on the next attempt. The authors train the model on 4 million proofs from a library and fine-tune it on 3,000.

A proof that a checker accepts is not a proof that a mathematician wants, since a formal proof of a theorem of 20 lines can run to 10,000 and say nothing about why. The authors report that a reader needs 3 hours to follow the accepted proof. A problem that needs a new idea is also outside the training distribution.

What would change the practice is a model that writes the statement as well as the proof, since the statement is where the idea sits. The group has a version that proposes a lemma and proves it, and the checker accepted 40 of 100 lemmas. A library that grows by 10,000 lines a year would change what a course can assign.
