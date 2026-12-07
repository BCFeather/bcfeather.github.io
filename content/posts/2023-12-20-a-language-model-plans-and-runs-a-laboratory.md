---
slug: "a-language-model-plans-and-runs-a-laboratory"
title: "A language model plans and runs a laboratory"
date: "2023-12-20T09:50:00+08:00"
categories: [science]
description: "An agent built on a large language model searched the literature, wrote code, ordered reagents and operated robotic hardware to synthesize and characterize compounds, with only high-level instructions from a human."
---

Automation in chemistry has proceeded one instrument at a time. A robot that pipettes is useful, and a robot that decides what to pipette requires a planner, which is what the laboratory has lacked. A pipetting robot executes a list, and a list has to be written by someone who knows what to try. The gap between executing and deciding is where most of the human time goes.

A system described in *Nature* on 20 December supplies the planner. A large language model reads the request, searches the literature for procedures, writes the code that drives the instruments, and then interprets the results before deciding the next step. The loop is a prompt, a tool call, an observation and a revised prompt. Documentation of the instrument is itself an input, so the agent can adapt to hardware it has not seen.

Four case studies were reported: a Suzuki coupling optimized over a range of conditions, a hydrogenation that required a catalyst screen, a photochemical reaction, and a synthesis of an insect repellent. The agent chose the reagents and the conditions without a human specifying them. The case studies were chosen to require different kinds of reasoning. Optimization needs a search, and a synthesis needs a route.

Demonstrations include a route that the literature did not contain. The agent searched for structural analogues, proposed a pathway, and executed it, which is the behaviour that distinguishes planning from replaying a protocol. Analogue reasoning of that kind is what medicinal chemists do by hand. The agent found a patent example, adjusted the leaving group, and ran the reaction.

Errors were handled by the model itself. When a step failed, the trace was fed back into the loop, and the agent revised the procedure, which is the capability that a scripted automation cannot offer. A failed step returns an error, and the error is the signal that drives the revision. Three of the four cases needed at least one revision before they worked.

Autonomy raises the failure modes. A model that invents a plausible reagent can send a robot to make something dangerous, and the safeguards in the demonstration were human review and a curated inventory. A general deployment would need more. Reagents with energetic hazard were excluded by a list that a human maintained. A general system would need a model of consequence, and a list is not a model, since the failure modes that matter are the ones nobody anticipated.

Its significance is in the interface. A chemist states a goal in words, and the laboratory executes it, which turns the bottleneck from hands to hypotheses and changes what a small group can attempt in a week. Small groups can attempt more, and the bottleneck moves to the quality of the hypothesis. The instrument is the same, and the question becomes what to do with it next, which is a question about creativity, and about who gets credit for the answer.
