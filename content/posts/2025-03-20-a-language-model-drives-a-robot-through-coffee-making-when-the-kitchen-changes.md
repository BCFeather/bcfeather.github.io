---
slug: "a-language-model-drives-a-robot-through-coffee-making-when-the-kitchen-changes"
title: "A language model drives a robot through coffee making when the kitchen changes"
date: "2025-03-20T09:03:00+08:00"
categories: [technology]
description: "A GPT-4 based framework retrieves relevant past examples and plans with force and visual feedback, letting a robot finish long sequences such as coffee making and plate decoration when objects move."
---

A robot in a factory repeats one motion a million times, and a robot in a kitchen has to open a drawer that is not where it expected, pour without spilling and stop when the cup is full. The second problem is harder because the sequence is long and the world is not arranged in advance. What matters is the drift that accumulates when each step is planned from an assumption the previous step invalidated, more than any single missed grasp.

ELLMER, a framework reported in *Nature Machine Intelligence* on 19 March, pairs GPT-4 with a retrieval system that pulls contextually relevant examples from a knowledge base. The model writes a plan, the plan is executed with force and visual feedback, and the feedback is used to revise the next step when the environment has changed. Force feedback tells the arm when a drawer resists or a cup makes contact, and vision tells it where the object moved, so the two channels cover failure modes that neither detects alone.

Retrieval is what keeps the language model grounded. A general model asked to make coffee produces a plausible recipe; a model given examples of how this arm opened this drawer on previous attempts produces an action sequence the controller can execute, and the difference is the retrieval step rather than the language ability. Retrieval also keeps the prompt within a length the model can use, since a full manual of every prior attempt would exceed the context and dilute the example that matters.

Its demonstration covers coffee making and plate decoration, tasks composed of sub-tasks from opening a drawer to pouring. Each sub-task benefits from a different feedback channel, and the framework selects between force sensing and vision according to what the step requires. Opening a drawer is a force task, because the handle may stick; pouring is a visual one, because the cup may have been moved; and a framework that used one channel for both would fail at one of them.

The result is a robot that finishes the task, which is a modest claim and a meaningful one. Most language-model robot demonstrations show a single short manipulation; a sequence of a dozen steps with a failure mode at each is where compounding error usually ends the run. The demonstration is therefore a claim about horizon length, and horizon length is the quantity that separates a laboratory video from a machine that can be left alone in a room.

Limits are in the evaluation rather than the concept. One robot, two tasks and a small number of trials cannot establish reliability, and the paper reports completion rather than the distribution of failures. Latency also matters, since a language model in the control loop is slower than a controller, and the work does not quantify how much slower. A planning step that takes a second is acceptable for coffee and unacceptable for catching a falling object, so the framework's domain is tasks that tolerate deliberation.

The route to usefulness runs through recovery. A system that can be told what went wrong and replans is more valuable than one that executes a fixed sequence, and the retrieval design points there. Whether that generalizes to a kitchen the robot has never seen is the experiment that would make the framework a product. Generalization across kitchens is a harder test than a second task in the same one, because it requires the retrieval base to transfer rather than to memorize.
