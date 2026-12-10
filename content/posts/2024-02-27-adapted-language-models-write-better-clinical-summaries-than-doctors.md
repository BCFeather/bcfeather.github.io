---
slug: "adapted-language-models-write-better-clinical-summaries-than-doctors"
title: "Adapted language models write better clinical summaries than doctors"
date: "2024-02-27T09:03:00+08:00"
categories: [technology]
description: "Across six datasets and four clinical tasks, domain-adapted language models produced summaries that ten physicians preferred to human-written ones for completeness and correctness."
---

A clinician spends a large part of the day writing, and the writing is a summary of something that already happened. Radiology reports, progress notes, answers to patient messages and transcripts of a consultation all need to be condensed into a form that the next clinician can read. Documentation is the task that language models were expected to take over first. The note a clinician writes is read by a colleague who was not in the room, and the colleague's decisions depend on what the note left out.

A study in *Nature Medicine* on 27 February tested whether they do it well. The authors applied domain adaptation to eight language models and evaluated them on six datasets covering four tasks: summarizing radiology reports, answering patient questions, condensing progress notes and summarizing doctor-patient dialogue. The four tasks differ in input length, in structure and in how much clinical judgement a summary requires.

The clinical reader study is the part that matters. Ten physicians compared model summaries with human summaries and preferred the best-adapted models on completeness and correctness. Preference is a soft end point, and it is the end point that decides whether a tool is adopted. Ten physicians is a small panel, and a preference study of that size detects a large difference rather than a subtle one.

Quantitative metrics and physician preference did not always agree. Some models scored well on overlap-based measures and were judged worse by readers, which is a familiar problem in summarization and a warning about automating evaluation. The authors correlate the two and show where the correlation breaks. Overlap-based metrics reward copied phrases, so a summary that copies the input can score well while missing the point.

Adaptation helped unevenly. Fine-tuning on clinical text improved results on some tasks and changed nothing on others, and a larger general model sometimes beat a smaller specialized one. The paper reports those null results, which is rarer than it should be. The null result on progress notes is informative, since those notes are long, unstructured and full of abbreviations a general model has not seen.

The risks are the ones a summary always carries. A summary that omits an allergy is worse than no summary, and a model that writes fluently makes an omission harder to spot. The study measured completeness, and a deployed system would need an error rate per omission category rather than an average score. Omission is the failure mode a reader study under-weights, because a fluent summary reads as a complete one.

A deployed system would be judged on the errors it makes and not on the average score of a panel. Deployment would change the task. A model that drafts a note for a clinician to edit is a different product from one that files the note, and the paper's summaries were produced without the feedback loop that editing supplies. The documentation burden is real, and the evidence now supports a drafting tool rather than a replacement.
