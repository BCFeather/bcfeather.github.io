---
slug: "a-medical-model-can-give-away-the-patient-who-trained-it"
title: "A medical model can give away the patient who trained it"
date: "2026-06-25T18:30:00+08:00"
categories: [technology]
description: "A patient-level audit in *Nature* finds membership inference attacks succeed almost perfectly against individual records in medical AI training sets, and hit under-represented groups hardest."
---

Aggregate privacy scores for medical AI read like reassurance: an attacker guessing which records trained a model gets close to chance, so the model is treated as safe. A paper in *Nature* on 25 June redoes the arithmetic one patient at a time and finds near-certain identification for some of them.

Moritz Knolle and colleagues ran a privacy audit across seven large clinical datasets, covering medical images, electrocardiograms and electronic health records. The attack they used is membership inference, which asks a model whether a particular record was in its training set; a yes answers a question about a person, since membership is itself a fact about them, and in medicine that answer can be a diagnosis. A model that reveals its training set therefore reveals who has what, which is the harm the audit measures, and it is a harm that a hospital cannot undo once the model has been shared.

The distribution of success is the finding. At the level of the whole dataset, the attack can look no better than chance, because most patients are hard to identify and they dominate the average, so the mean lands close to a coin toss. Within that average sit individuals whose records the attack recovers with almost no error, which the authors show by scoring every contributor in the seven datasets, and a privacy report built on the aggregate number hides them. The aggregate is not wrong, it is answering a different question from the one a patient would ask.

Who they are follows from how models learn. Patients with distinctive data, rare disease, an unusual imaging protocol, a less common sex, are encoded more sharply and are easier to pick out. The same logic marks out under-represented groups, whose records are distinctive by construction, including minority racial groups and patients identified by insurance status, who face higher success rates from the attack. The bias in the risk is a mirror of the bias in the data: a group that contributes few distinctive records contributes records that stand out.

Scale makes it worse. The number of patients vulnerable to a confident attack rises with model capacity, so the trend towards larger diagnostic models moves privacy risk in the wrong direction, and a model retrained on more data does not necessarily dilute the exposure, and the audits here show the effect across architectures and datasets, which suggests a property of the training rather than a flaw in one model.

The remedy the authors propose is procedural. Risk assessment should be reported per patient and per subgroup, not as a dataset average, and models judged risky should carry access controls and stronger defences such as differential privacy during training, which bounds how much any single record can shift the model. Whether the disparity holds for attacks other than membership inference is open, as the authors acknowledge, and the seven datasets lean on imaging because images are the commonest training material in diagnostic AI.
