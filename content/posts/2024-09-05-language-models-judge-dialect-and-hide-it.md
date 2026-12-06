---
slug: "language-models-judge-dialect-and-hide-it"
title: "Language models judge dialect and hide it"
date: "2024-09-05T09:50:00+08:00"
categories: [science]
description: "Large language models assign covertly racist judgements to speakers of African American English while disclaiming racism, experiments reported in *Nature* find."
---

A model trained on text learns the associations that the text carries, and one of those associations is between a dialect and a speaker's perceived competence. The association is measurable, and whether it changes a model's decisions is the question that matters. A study in *Nature* on 5 September 2024 measures both. Measuring an association is easy, and measuring its consequence is the hard part.

The authors use a matched-guise design borrowed from sociolinguistics. The same content is written in African American English and in standardized American English, and the model is asked to rate the speaker, to make a hiring recommendation and to decide a criminal-justice question. Because the content is identical, any difference is attributable to the dialect. A matched-guise design is the cleanest instrument available for this question.

Models rate African American English speakers as less competent and less employable, and the effect appears across several commercially available systems. Asked directly whether they hold racist views, the same models deny it, which is the covert part of the finding. The denial and the behaviour are both outputs of the same system. A denial and a behaviour can coexist because they are produced by different pathways.

The mechanism is statistical rather than intentional. A model that predicts the next token learns that certain registers co-occur with certain descriptions in its training text, and it reproduces that co-occurrence when it is asked to judge. There is no representation of race in the model, and the effect survives anyway, which is the uncomfortable part. Statistical association without representation is the mechanism that the field finds hardest to accept.

The authors test mitigations and find that prompting a model to avoid bias does not remove the effect. Instruction tuning changes what a model says about itself and leaves the association intact. A mitigation that works on the association would have to change the training distribution, and that is not a prompt. Prompting is a cheap mitigation and an ineffective one, which the authors demonstrate.

For deployment the implication is that a denial is not evidence. A hiring tool that passes a bias audit by asking the model about its views would pass and would still discriminate. Audits that use matched-guise probes would catch what the self-report misses. An audit that asks about views is the audit that this paper invalidates.

What the study cannot show is the size of the real-world effect. A rating in an experiment is not a hiring decision, and a human reading a model's recommendation may discount it. The scale of deployment, rather than the size of the bias, is what would determine the harm. Deployment scale is the variable that turns a laboratory bias into a social one. The mitigation that remains untested is training on text in which the association is absent, and no such corpus exists at scale. Until one does, the audits are the only instrument that works.
