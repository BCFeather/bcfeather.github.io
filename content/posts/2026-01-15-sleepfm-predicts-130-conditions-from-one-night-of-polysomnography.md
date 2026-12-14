---
slug: "sleepfm-predicts-130-conditions-from-one-night-of-polysomnography"
title: "One night of polysomnography predicts 130 conditions at a concordance of 0.75 or better"
date: "2026-01-15T09:40:00+08:00"
categories: [science]
description: "A foundation model trained on 585,000 hours of sleep recordings ranks future disease risk from a single night, with dementia at 0.85 and all-cause mortality at 0.84."
---

Polysomnography records cortical activity, eye movement, muscle tone, airflow and cardiac rhythm across a night, and the reading that follows compresses the record into a staging summary of how long each stage lasted. Evidence that the same traces carry information about diseases surfacing years later has come from single cohorts on channel sets that differ between laboratories, which left transferability resting on small and incompatible samples.

SleepFM, a multimodal foundation model described in *Nature Medicine* on 6 January 2026, treats the recording as a representation-learning problem rather than a staging problem. Training used a contrastive objective written to accept several polysomnography configurations, so a night missing a channel and a night carrying an extra one both yield comparable embeddings, and the corpus behind it ran past 585,000 hours of recordings from roughly 65,000 participants across several cohorts.

From a single night the model assigned risk to 130 conditions at a concordance index of at least 0.75, with a Bonferroni correction holding the threshold at *P*<0.01. Dementia ranked first among the outcomes the authors list, at 0.85, and all-cause mortality next at 0.84. Myocardial infarction followed at 0.81, heart failure at 0.80 and chronic kidney disease at 0.79, with stroke and atrial fibrillation each at 0.78. A concordance index counts the share of patient pairs the model orders correctly, so 0.85 describes a ranking that separates a future case from a future control across most of the pairs a cohort contains.

Where the claim to generality rests is a transfer test on the Sleep Heart Health Study, a cohort excluded from pretraining. Performance there held against models built for staging alone, with mean *F*1 scores of 0.70 to 0.78 across sleep stages and accuracies of 0.69 and 0.87 for grading the severity of apnoea and detecting its presence. Aligning segments across nights and channels, rather than mapping each 30-second epoch to a label, is the design choice that lets one embedding serve a staging task and a mortality model at the same time.

Discrimination is what the reported figures measure, and calibration, the agreement between a predicted risk and the rate observed in a matched group, is the test that would come next, since a corpus of this size can support it. Referral is the other inherited feature: people who reach a sleep laboratory arrive with a reason, and a model trained on them carries that selection forward. The prediction is anchored to one night as well, taken at whatever stage of a disease the study happened to catch.

Practice would change only with a cohort in which the score is computed before outcomes accrue and a rule that alters referral for the patients it flags, because a risk estimate nobody acts on adds documentation and leaves the clinic as it was. A home device carrying fewer channels is the cheaper question, and its answer turns on how much of the signal survives when the montage shrinks to what a headband can hold.