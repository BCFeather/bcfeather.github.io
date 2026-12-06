---
slug: "a-reinforcement-learning-policy-schedules-mammograms"
title: "A reinforcement learning policy schedules mammograms"
date: "2022-01-13T19:14:00+08:00"
categories: [science]
description: "Tempo, a reinforcement learning framework trained on screening mammograms from Massachusetts General Hospital and validated in three external cohorts, schedules breast screening more efficiently than fixed intervals and can be tuned to a chosen trade-off between early detection and cost."
---

Screening programmes choose an interval, and the interval is a compromise. Too frequent and the programme pays for images and investigations that find nothing. Too rare and cancers present between screens. A policy that adapts the interval to a woman's estimated risk would do better in principle, and the obstacle has been that no one could compute the policy. A reinforcement learning approach reported in *Nature Medicine* on 13 January 2022 does.

The framework, called Tempo, treats screening as a sequential decision problem. At each screen the policy observes the history and the current image-based risk estimate and chooses when the next screen should happen, and it is trained to maximize the detection of cancers while penalizing the number of screens. Because the objective is explicit, the trade-off can be moved without retraining. A policy that is trained on one population and tested on three others is a stronger claim than an internal validation, and the four datasets differ in the age ranges they cover.

Training used a large mammography dataset from Massachusetts General Hospital. Validation used held-out patients from the same institution and external datasets from Emory University, the Karolinska Institute and Chang Gung Memorial Hospital, which differ in population, equipment and screening practice. A model that transfers across those four settings is doing something that a locally tuned rule cannot.

Across all test sets, the policy combined with an image-based risk model produced more simulated early detection per screen than the regimens used in practice. The comparison is against fixed annual or biennial schedules and against risk-factor-based rules, and the advantage held in each of the external cohorts rather than only in the institution that supplied the training data.

A second result concerns the risk model. Policies built on the AI risk estimate outperformed policies built on clinical risk factors, which means that part of the gain comes from measuring risk better. The two contributions were separated in the analysis, which is what makes the result interpretable. The adaptability is a property of the formulation, and it lets a clinic ask what a given budget buys. The policy also learned to skip a screen when the estimated risk was low enough that the expected benefit fell below the cost, which is the behaviour a guideline committee would recognize. Training used simulated outcomes drawn from the same dataset, and the simulation is the part that a prospective study would replace.

The evaluation is retrospective and simulated. No patient was screened according to the policy, so the outcome is a model-based estimate of detected cancers per screen. Simulated screening also assumes that the risk estimate at each round is available and accurate, which in practice requires an image and a reader.

For a health system the framework offers a way to make the interval an explicit decision. The next step is a prospective trial, and the design of that trial is harder than the policy itself. A prospective trial would also have to decide what to do when the risk estimate and the radiologist disagree, which is a governance question as much as a statistical one.

