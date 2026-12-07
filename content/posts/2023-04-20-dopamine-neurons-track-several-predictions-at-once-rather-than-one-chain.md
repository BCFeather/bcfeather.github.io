---
slug: "dopamine-neurons-track-several-predictions-at-once-rather-than-one-chain"
title: "Dopamine neurons track several predictions at once rather than one chain"
date: "2023-04-20T10:50:00+08:00"
categories: [science]
description: "Recording dopamine neurons in the ventral tegmental area while rats track the timing and identity of several rewards reveals error signals that need multiple independent predictive streams, as reported in *Nature Neuroscience*."
---

Dopamine neurons fire in a pattern that fits temporal difference learning: a burst when a reward arrives unexpectedly, a dip when an expected reward fails, and a shift of the response backwards in time as a cue comes to predict the reward. That account has been the most successful bridge between reinforcement learning and neurobiology, and it rests on an assumption that is rarely examined. The model treats the future as a single chain of states, so the prediction being compared with reality is one number at each moment.

A paper in *Nature Neuroscience* from the National Institute on Drug Abuse tests that assumption by making the world more complicated than a chain. Rats learned an odour-based choice task in which the timing and the identity of one of several rewards changed across blocks of trials, so the animal had to hold beliefs about both when a reward would come and which one it would be. That design makes the task a test of the model rather than a demonstration of it.

Recordings from ventral tegmental area dopamine neurons showed an error signal that a single chain cannot produce. When the timing of one reward shifted, the neurons' responses changed in a way that implied a separate prediction for that reward, updated on its own schedule, rather than a single expectation for the next event. The two blocks of trials could therefore be told apart by the pattern of responses across the population, even when the average response looked the same.

The authors describe the result as a multithreaded predictive model. Each stream carries the animal's belief about one outcome, and the dopamine signal reflects the sum of the errors across streams, which is why a single neuron's response can look like a temporal difference error while carrying information about several independent predictions.

That reinterpretation matters for how dopamine is described in learning. If the signal is a sum, then two experiments that manipulate different outcomes can produce the same average firing pattern while the underlying computations differ, and decoding what a burst means requires knowing the structure of the task rather than the timing of the reward.

The limits are those of the preparation. Rats, a small number of rewards, and a task designed so that the streams are separable are a long way from the environments in which the theory is meant to apply. The authors infer the number of streams from the pattern of errors rather than measuring them, and a model with more parameters can always fit more data, so the test is whether the inferred structure predicts behaviour in a new task.

What the study does is convert a simplifying assumption into a question. Whether dopamine carries one prediction or several is now something an experiment can decide, and the answer changes what a burst means and how the signal should be modelled in animals that face a world with more than one thing worth waiting for.
