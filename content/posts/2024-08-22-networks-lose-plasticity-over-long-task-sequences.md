---
slug: "networks-lose-plasticity-over-long-task-sequences"
title: "Networks that keep learning lose their ability to learn anew"
date: "2024-08-22T09:35:00+08:00"
categories: [science]
description: "Deep networks that keep learning across many tasks lose the ability to learn at all, and a report in *Nature* identifies the mechanism behind that loss."
---

A network trained on one task and then on another tends to forget the first, and the standard remedy is to keep parts of the network from changing. Continual learning has been judged by how well it retains, and retention is the measure that the field reports. A network that retains but cannot acquire anything new has failed in a way that the measure does not show. A report in *Nature* on 22 August 2024 measures the second failure directly.

The authors train networks on long sequences of tasks and track not only performance but also plasticity, which they define as the ability to learn a fresh task after the sequence. Plasticity declines steadily as the sequence lengthens, and the decline appears even when retention is protected. The measurement is simple and the result is uncomfortable, since it describes a failure that the standard benchmarks reward.

The cause is a loss of representational diversity. Units that were useful early become saturated, and their activations stop varying across inputs, so the network's internal code collapses towards a low-dimensional subspace. A network in that state can hold what it knows and cannot represent what it has not seen. The authors show the collapse in the activation statistics before the performance falls.

Two interventions restore plasticity. Adding a small amount of noise to the units, or periodically resetting a fraction of them, keeps the code from saturating without erasing what the rest of the network holds. Both are crude, and both work, which is the sign that the problem is statistical rather than architectural. The authors also find that a network with more capacity delays the collapse without preventing it.

For machine learning practice the implication is that a lifelong system needs a policy for forgetting, not only one for retaining. Reset is that policy in its simplest form, and the authors argue that the field's benchmarks have hidden the need for it. A benchmark that rewards a model for learning a new task after a long sequence would have made the failure visible a decade ago.

What the study does not establish is that the same collapse occurs in a biological system. A brain also loses plasticity with age, and the analogy is tempting, but the mechanisms are different in ways that the paper does not explore. A network's units are interchangeable in a way that neurons are not, and the reset intervention has no obvious neural counterpart.

The open question is how to schedule forgetting. A reset that arrives too often destroys knowledge, and one that arrives too late cannot recover the code, and the authors do not derive the schedule. A policy that detects saturation and acts on it would be the engineering version, and the detection is the part that is still missing. Until that detection exists, a deployed lifelong system will keep its record and quietly lose its capacity to extend it.
