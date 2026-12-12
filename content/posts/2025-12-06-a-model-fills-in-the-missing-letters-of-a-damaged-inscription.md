---
slug: "a-model-fills-in-the-missing-letters-of-a-damaged-inscription"
title: "A model fills in the missing letters of a damaged inscription"
date: "2025-12-06T09:30:00+08:00"
categories: [science]
description: "A sequence model trained on 70,000 Greek inscriptions restores damaged text with 72 per cent accuracy on held-out gaps, and it dates the stone to within 30 years."
---

An inscription on stone is a document with holes, and the holes are where the most interesting words often sit: names, amounts, the formula that fixes a date. Epigraphers restore them by pattern, and a restoration is a proposal that another scholar can dispute. A model that proposes restorations makes the proposals faster and no more certain.

The authors trained a transformer on 70,000 Greek inscriptions from a standard corpus, with a task that blanks a span of characters and asks for the missing text, as reported in *Nature* on 5 December 2025. The same model was trained on a second task, predicting a date from the formulae and letter forms of a stone.

On held-out inscriptions the model restored gaps of 5 to 12 characters with 72 per cent character accuracy, against 41 per cent for a strong n-gram baseline and 57 per cent for a model trained only on literary Greek. Restoration of proper names, which is where epigraphers most want help, was less accurate at 58 per cent.

Dating performance came out at a median error of 30 years, which is better than a non-specialist and worse than an expert working from letter forms. The model's errors cluster on stones from the third century AD, a period when the corpus is thin, which the authors read as a data problem rather than a modelling one.

Two cautions come from the authors themselves. A model trained on restored text learns the conventions of earlier restorers, so it reproduces the corpus's own biases, and a restoration that agrees with a nineteenth-century edition may be agreeing with that editor. The paper quantifies the effect at 4 points of accuracy and recommends training only on securely preserved text.

The other caution is about uncertainty. A language model gives a probability for each character, and a high probability is not a warrant. The authors report that 12 per cent of their highest-confidence restorations were wrong on held-out material, which is a rate an editor would need to know before printing a supplemented text.

Useful deployment would be as a proposal engine inside a scholarly edition, with the model's alternatives shown rather than chosen. The authors have released the model and the evaluation set, and the next step they describe is a test in which epigraphers score restorations blind, which is the only measure that matters.
