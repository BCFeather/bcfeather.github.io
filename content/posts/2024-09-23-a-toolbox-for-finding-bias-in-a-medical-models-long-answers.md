---
slug: "a-toolbox-for-finding-bias-in-a-medical-models-long-answers"
title: "A toolbox for finding bias in a medical model's long answers"
date: "2024-09-23T09:00:00+08:00"
categories: [technology]
description: "A human assessment framework and seven adversarial question sets surface equity harms in Med-PaLM 2 answers that aggregate accuracy hides."
---

A model that answers medical questions in paragraphs is harder to audit than one that classifies an image. The harm can sit in a qualifying clause, in what an answer assumes about the reader, or in the difference between two answers to the same question asked by two people. A paragraph also carries an implicit reader: someone with a car, a fridge, a pharmacy nearby and English as a first language.

Pfohl and colleagues published a method for finding those harms in *Nature Medicine* on 23 September. The work combines a framework for human assessment with a set of adversarial questions, and it applies both to Med-PaLM 2, a medical language model. The framework was built with clinicians, ethicists and community members, and the categories came from their disagreements rather than from a taxonomy. The authors describe the result as a process rather than a leaderboard, because equity claims are contested by definition.

EquityMedQA consists of seven collections built to elicit inequity. Some come from existing question sets, others were written with community reviewers to reflect what patients actually ask and how they phrase it. Adversarial questions ask about symptoms described in a dialect, about a treatment a patient cannot afford, and about a condition that is underdiagnosed in a group.

Raters from different backgrounds scored an answer for stereotypes, for omissions that matter to a particular group and for the quality of the advice, and they scored the same answer independently. The design is deliberately multifactorial. Disagreement between raters is treated as data, because two raters who read an answer differently are describing two harms.

The point of the design is that a single aggregate score hides the failures that matter. An answer that is accurate on average and dismissive of one group is a failing answer, and a benchmark reporting only accuracy will call it a success. A model can be accurate and still tell a patient that the problem is their lifestyle, and only a rater reading for tone will catch it. The categories also cover access, cost and the assumption that a patient can return for follow-up.

A human rating protocol is expensive, it does not scale to a model that answers millions of questions, and agreement between raters is imperfect. The value is in the categories, which a cheaper automated check can then be built to detect. An automated check built from these categories is the next step, and it will inherit their blind spots along with their coverage.

The framing is that equity is a property of the deployment rather than of the model. A system that performs well for the patients a hospital usually sees can perform badly for the ones it usually misses, and the toolbox is a way to look for them before they are missed. A hospital that deploys a model on its own population is the only place where the deployment question can be answered.
