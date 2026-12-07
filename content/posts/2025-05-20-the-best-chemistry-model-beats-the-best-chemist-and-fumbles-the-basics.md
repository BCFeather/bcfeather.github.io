---
slug: "the-best-chemistry-model-beats-the-best-chemist-and-fumbles-the-basics"
title: "The best chemistry model beats the best chemist and fumbles the basics"
date: "2025-05-20T10:05:00+08:00"
categories: [science]
description: "ChemBench puts more than 2,700 question-answer pairs to leading models and to practising chemists, finding that the best models score higher on average while remaining overconfident and inconsistent on elementary tasks."
---

Chemistry is a field where a model's output can be checked against a handbook, which makes it a good place to measure knowledge and a harder place to measure reasoning. A question that requires applying a rule to an unfamiliar molecule separates the two, and most evaluations of language models in science do not make that distinction. A benchmark built from textbook questions measures recall, while one built from novel problems measures whether a rule can be applied.

ChemBench, reported in *Nature Chemistry* on 20 May, is an automated framework built from more than 2,700 curated question-answer pairs spanning chemical knowledge and reasoning. Leading open and closed models were evaluated against practising chemists on the same items, with scoring automated to remove grader variation. Automated scoring is what makes a benchmark reproducible, and it also confines answers to formats a script can judge.

The best models outperformed the best human chemists in the study on average, which is a result that sounds like a milestone and is better read as a description of the item set. Average performance rewards breadth of recall, and a chemist asked thousands of questions outside their subfield will lose to a model that has read the literature. The comparison is between a generalist with perfect recall and specialists answering outside their field, which is a fair test of breadth. Whether that makes the model useful at a bench is a separate question, and the paper does not claim it does.

Failures are more informative than the average. Models struggle with some elementary tasks, produce overconfident predictions, and are inconsistent across paraphrases of the same question, which is the signature of pattern matching rather than of an internal model of the chemistry. Paraphrase inconsistency is the cleanest evidence, because a system with a model of the subject should answer the same question the same way.

Overconfidence has a practical cost. A chemist can compensate for a model that says it does not know, and cannot compensate for one that states a wrong answer with the same fluency as a right one, which is why calibration is a safety property rather than a refinement. The same failure appears in medicine and in law, and it is why evaluations increasingly report confidence beside accuracy.

Benchmarks also have a ceiling. Questions with a single correct answer reward retrieval, and real chemistry involves choosing a synthesis, interpreting a spectrum and deciding whether a result is worth pursuing, none of which fits a question-answer format. A benchmark can be extended towards those tasks, and the extension needs rubrics rather than answer keys.

For teaching, the result is uncomfortable. If a model answers exam questions better than most students, then an exam that measures recall is measuring something a model has, and the assessment has to move towards problems whose solution cannot be looked up. The argument has been made about calculators and about search engines, and it has been right each time about the direction of the adjustment.
