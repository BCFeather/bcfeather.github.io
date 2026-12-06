---
slug: "plain-ct-and-deep-learning-screen-for-pancreatic-cancer"
title: "Plain CT and deep learning screen for pancreatic cancer"
date: "2023-11-30T11:30:00+08:00"
categories: [science]
description: "A deep-learning model trained on routine non-contrast CT detects pancreatic ductal adenocarcinoma at a stage when surgery is still possible, and it performs comparably with radiologists reading the same scans."
---

Pancreatic ductal adenocarcinoma is the deadliest solid tumour, and the reason is timing. Symptoms appear late, the tumour is usually unresectable when it is found, and five-year survival is in single digits, so a test that found the disease earlier would change the arithmetic. Survival depends almost entirely on whether the tumour is found before it spreads. A test that shifts the stage at diagnosis would be worth more than a better drug.

Screening asymptomatic people with a single test has been judged unfeasible, because the prevalence is low and the harms of false positives are real. Non-contrast CT is already performed routinely for other reasons, and an opportunity therefore exists in the scans that are taken and read for something else. A scan taken for a kidney stone contains the pancreas, and nobody looks at it. That is the gap that an automated reader could close.

The model reported in *Nature Medicine* on 20 November was trained on a large multinational collection of non-contrast CT examinations, with histologically confirmed labels, and it was evaluated in held-out hospitals whose scanners and protocols differed from those used in training. Labels came from pathology, which is the only reference that cannot be argued with. External hospitals were held out entirely, so the evaluation measures transport.

Performance matched or exceeded that of radiologists reading the same studies, and the model detected tumours that the original reports had missed, which is the clinically valuable class, since those are the cases where a second reader would have helped. Missed tumours in the original report are the cases where a second reader matters. Sensitivity at high specificity is the operating point that a screening test needs.

Design matters as much as the accuracy. The model segments the pancreas first and classifies the organ rather than the whole image, which focuses the capacity of the network on a small structure that occupies a few per cent of the field of view. Cropping to the organ removes the surrounding anatomy that dominates a raw image. Segmentation also supplies a measurement of tumour size, which staging requires.

Deployment raises questions that accuracy does not answer. A model that flags a lesion creates a duty to follow it up, the workflow for an incidental finding has to be built, and the liability for a missed cancer shifts when software reads every scan that a hospital takes. Follow-up of an incidental finding needs a pathway before the software goes live. Liability shifts when software reads every scan that a hospital takes.

A realistic use is triage. A model that ranks scans by the probability of a pancreatic lesion would let a radiology department direct attention to the cases that need it, and the studies that are already in the archive become a screening resource that costs nothing to acquire. A queue ranked by risk directs scarce attention to the cases that need it. Archived scans become a screening resource that costs nothing to acquire.
