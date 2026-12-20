---
slug: "two-medical-agents-take-on-the-whole-visit-and-not-just-the-diagnosis"
title: "Two medical agents take on the whole visit, and not just the diagnosis"
date: "2026-06-17T19:08:00+08:00"
categories: [technology]
description: "*Nature* reports MIRA and Google's AMIE managing simulated patients from history-taking to admission, with MIRA beating a six-physician panel on diagnosis and AMIE matching family doctors on management plans."
---

Most clinical AI has been a well-read assistant answering one question at a time. Two papers in *Nature* on 17 June describe systems that run an entire encounter, ordering tests, reading them, choosing a treatment and arranging the consequences.

MIRA, from Jakob Kather's group, works inside a sandboxed electronic health record with 11 tools and more than 85,000 selectable actions, so its outputs are structured orders rather than prose advice. It interviews a patient agent whose replies are drawn strictly from the documented history, then works the case up, asking for labs one at a time and revising its differential as results arrive.

On more than 500 emergency department cases drawn from real records, MIRA reached 87.8 per cent average diagnostic accuracy against 78.1 per cent for a panel of six specialists, and its medication and admission decisions were rated guideline-concordant and safe by the same reviewers. An average of that kind also hides the distribution, since a panel can be right on the easy majority and still miss the case that matters. Those figures come from a simulation, which is the first caveat: a patient agent that answers from a clean note is easier than a frightened person in a corridor, and the note has already been written by a clinician who knew what mattered.

AMIE, from Google, is built for the part after diagnosis. It carries reasoning across several visits, tracks response to treatment, and grounds its plans in current guidelines and an approved drug list, using a long-context model to hold hundreds of pages of reference material at once. The comparison was blinded, with specialist physicians judging both sets of transcripts.

Its evaluation pitted it against 21 general practitioners on 100 multi-visit scenarios written to reflect national guidance across five specialities. AMIE matched the doctors on overall management reasoning and scored higher on how precise and how guideline-aligned its plans were, which the authors attribute to retrieval from the formulary and a stricter adherence to published steps, which is a narrower and more defensible claim than superiority on clinical judgement as a whole.

Both papers are careful about what they have not shown. There is no prospective trial, no real patient harmed by a wrong order, no clinician in the loop deciding when to overrule, no test of what happens when the record is incomplete or the presentation is atypical, and no account of liability when an agent books a bed or cancels an operation. The authors of the accompanying commentary put it plainly: neither system is ready for clinical use.

The direction of travel is nonetheless visible. An agent that can act inside the record changes the unit of automation from the answer to the workflow, and workflow is where most of a clinician's day goes, in clicks, forms and telephone calls. The hard problems that follow are regulatory and infrastructural, such as who audits the 85,000 options and who is answerable when the option chosen is wrong.
