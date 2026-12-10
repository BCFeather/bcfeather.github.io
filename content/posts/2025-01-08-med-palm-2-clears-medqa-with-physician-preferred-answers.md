---
slug: "med-palm-2-clears-medqa-with-physician-preferred-answers"
title: "Med-PaLM 2 clears MedQA at 86.5 per cent and wins physician preference on eight axes"
date: "2025-01-08T09:20:00+08:00"
categories: [science]
description: "Medical fine-tuning, ensemble refinement and chain of retrieval carry a language model past 86 per cent on MedQA, and physicians preferred its long-form answers to those written by other physicians on eight of nine clinical axes."
---

Medical question answering has been graded on exam items since Med-PaLM became the first model to clear the passing mark on United States Medical Licensing Examination style questions, and an exam item is a narrow target. It arrives with the relevant history already selected, the answer options already written and no follow-up question that would change the diagnosis. Long-form answers, incomplete records and the messy sequence of a real consultation were untested territory when that first result was published.

Med-PaLM 2, described in *Nature Medicine* on 8 January, keeps the exam and widens the test around it. The system combines a stronger base model with medical domain fine-tuning, ensemble refinement in which the model reads and revises its own draft answer, and chain of retrieval that attaches supporting text to each claim. Those three steps target different failure modes: knowledge coverage, reasoning consistency and the grounding that a clinician would check first.

The score on MedQA reaches 86.5 per cent, more than 19 percentage points above its predecessor, with further gains on MedMCQA, PubMedQA and the clinical topics of MMLU. Preference testing is the more consequential result. Physicians rated the model's answers above answers written by other physicians on eight of nine clinical axes, which include reasoning, consensus, harm and completeness of explanation.

What sits behind those numbers deserves separating from the scoring. Ensemble refinement runs the model over its own draft several times and keeps the answer that survives revision, which costs compute at inference and buys consistency of reasoning. Chain of retrieval sends the question to a corpus, pulls back passages and conditions the answer on them, which is the step that lets a citation exist at all. Neither trick adds medical knowledge; both change how the knowledge already in the weights gets used.

A pilot drawn from real consumer questions put the model against generalist clinicians, and specialists preferred its answers 65 per cent of the time. Specialist answers still won overall, so the honest reading is a system that drafts at the level of a competent generalist. Both groups rated its answers as safe as those from a physician, a judgement about hedging and escalation as much as about knowledge.

Limits sit where clinical evidence usually sits. Preference ratings are not outcomes, and a fluent wrong answer can outscore a cautious correct one because the reader rewards confidence. Adversarial sets built to expose weaknesses still produce failures, the training data stop at a fixed date, and nothing in the study shows what happens when the model's draft reaches a patient without a clinician reading it.

The next test is prospective. Put the draft in front of a clinician before a decision, measure diagnostic accuracy, time to decision and harm, and the 86.5 per cent becomes a predictor rather than a headline. Until that study exists, the number describes an excellent examinee and a useful first draft, and the gap that matters now runs from benchmark to ward rather than from one model version to the next. The distance is measurable: a preference rate on written answers says nothing about the ten seconds in which a clinician decides whether to trust a draft.
