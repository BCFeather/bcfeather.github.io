---
slug: "synthetic-images-make-medical-classifiers-fairer-when-the-data-shifts"
title: "Synthetic images make medical classifiers fairer when the data shifts"
date: "2024-04-01T13:03:00+08:00"
categories: [technology]
description: "Diffusion models can learn realistic augmentations from a small labelled set, and adding the synthetic images made diagnostic models more robust and more equitable across histopathology, chest X-ray and dermatology."
---

A diagnostic model trained on one hospital's scanner often fails on another's, and the failure is worst for the patients who were least represented in the training set. Collecting more data for those groups is expensive when a condition is rare and impossible when the expertise does not exist. A model that has never seen eczema on dark skin will call it a fungal infection, and the error is systematic rather than random.

A study in *Nature Medicine* on 1 April tests a different remedy. The authors use diffusion models to learn augmentations from the training data itself, generating synthetic images that fill the gaps in underrepresented conditions and subgroups, and they do so with a small number of labels. The approach sits between collecting more data and designing a better architecture, and it costs a fraction of either.

Steerability is the property that makes it useful. A radiologist can ask for an image with a particular finding, a particular skin tone or a particular acquisition artefact, and the model produces a plausible example rather than a random variation.

Three contexts were tested, deliberately chosen to differ in difficulty. Histopathology slides, chest radiographs and dermatology photographs present different textures, different colour statistics and different kinds of label noise, and a method that works across all three is not exploiting one dataset's quirks. The three tasks also differ in what an error costs, since a missed melanoma and a missed mitosis are not the same mistake.

Adding synthetic samples to the real ones improved robustness in all three tasks, both in distribution and out of it. Fairness improved as well, measured as diagnostic accuracy within the underrepresented groups, and the gain was largest where the shift between development and deployment was largest. Fairness was measured per group rather than in aggregate, which is the only way to see a gain that a pooled average hides. The gains held when the synthetic fraction was modest, which matters because a model trained mostly on generated images forgets the real distribution.

What the method does is learn an augmentation rather than hand-design one. Flipping and rotating an image teaches a model invariance to pose, while a diffusion model can teach invariance to a scanner, a stain or a skin type, which are the variations that actually break clinical models. What the method does is learn an augmentation rather than hand-design one, and a learned version can imitate a scanner or a stain.

One caveat is that a generator trained on biased data can reproduce the bias. The authors guard against it by conditioning and by validation, and the guard is only as good as the labels that describe the groups. A synthetic dataset is a supplement to real data and not a substitute, and the paper says so. A synthetic image that is subtly impossible teaches a model a feature no patient has. Validation on held-out real data is the check the authors apply, and it is the check any deployment should repeat.
