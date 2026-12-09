---
slug: "language-models-missed-diagnoses-that-physicians-caught-in-2-400-cases"
title: "Language models missed diagnoses that physicians caught in 2,400 cases"
date: "2024-07-07T11:15:00+08:00"
categories: [science]
description: "Tested on 2,400 real intensive care cases built from a clinical database, state-of-the-art language models diagnosed worse than physicians, ignored diagnostic and treatment guidelines and misread laboratory results, the authors report in *Nature Medicine*."
---

Medical licensing exams have become a standard benchmark for language models, and the models now pass them. An exam question is not a clinic: it arrives with the relevant history summarised, the differential implied and no need to ask a nurse for a value that was never recorded. A model that scores above the pass mark on a written paper may still be unsafe where information has to be gathered.

The authors built a curated dataset from a clinical database covering 2,400 real patient cases across four common abdominal pathologies, and a framework that simulates a realistic decision environment. The model has to request information, interpret what it receives and commit to a diagnosis and a plan, which is closer to a shift on a ward than to a multiple-choice question.

Current models did not accurately diagnose patients across all four pathologies and performed significantly worse than physicians. They followed neither diagnostic nor treatment guidelines, and they could not interpret laboratory results reliably. The failure mode is not a knowledge gap so much as a process gap: the model knows the disease and does not run the workflow that a clinician runs. Gathering information is a skill an exam cannot test, and a model that never asks for a creatinine will not notice a kidney injury.

What the paper adds beyond accuracy is a characterisation of the errors. That is the more useful contribution, because an aggregate score hides which step failed. A model that asks for the wrong test and then interprets the result correctly arrives at a confident and wrong answer, and a benchmark that only scores the final diagnosis cannot see the path.

Simulation also has limits. A scripted environment rewards a particular style of questioning, and a model tuned to one interface may look better or worse than it would in a real record system. The four abdominal pathologies are common and well described, and a model that struggles there would struggle more on a rare presentation. Physicians in the comparison were working with the same information, which is a fair test of reasoning rather than of access. Four abdominal pathologies were chosen because they are common, have clear guidelines and generate a large volume of data, which makes them the easy case.

For deployment the result argues for a division of labour. A model that drafts a note, retrieves a guideline or flags a missing test is useful, and a model that chooses the diagnosis is not ready. Regulation has begun to distinguish the two, with tools that assist a clinician treated differently from tools that decide. Assistive tools are already reimbursed in radiology, where the model marks an image and the physician signs the report, and the same pattern is available in text.

The wider lesson is about benchmarks. Every field that adopts a model reaches for the test it already has, and the test measures what was easy to grade. Clinical decision-making needed a different instrument, and building one is slower than running an exam. The dataset is the contribution that will last.
