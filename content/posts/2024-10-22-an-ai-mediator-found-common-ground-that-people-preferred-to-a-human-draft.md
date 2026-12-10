---
slug: "an-ai-mediator-found-common-ground-that-people-preferred-to-a-human-draft"
title: "An AI mediator found common ground that people preferred to a human draft"
date: "2024-10-22T09:03:00+08:00"
categories: [society]
description: "Across 5,734 participants in small-group deliberations, statements written by an AI mediator were rated more informative, clearer and less biased than those from human mediators."
---

Deliberation is supposed to turn a group of strangers into a body with a view, and it usually produces a document that satisfies nobody. The failure is partly logistical and partly rhetorical, because the person writing the summary has to represent a majority and a minority in the same paragraph. A facilitator who writes the summary holds a quiet power, because the sentence that survives drafting becomes the group's position.

Tessler and colleagues trained a model to do that writing, publishing in *Science* on 18 October. Participants gave their opinions and their criticisms of earlier drafts, and the mediator generated and revised statements that expressed the common ground the group had reached. The model was given the participants' own words as input, and its output was a statement rather than a recommendation. Participants could criticize a draft, and the criticism was fed into the next version until the group stopped objecting.

The design put the model in the position of a facilitator rather than a participant. It never argued for a position, it quoted the group's own language back to them, and it revised in response to criticism until the group accepted a version. A mediator that argues is a participant, and the design kept the model on the other side of the table.

In the main experiment 5,734 participants took part in small group deliberations on social and political questions. They preferred the AI-written statements to statements written by human mediators, rating them as more informative, clearer and less biased, and their views often moved towards the shared position afterwards. The preference was measured on the dimensions that matter to a reader of a summary rather than on whether the statement was liked. A shift in view after reading a summary is the outcome deliberation is supposed to produce, and the study measured it.

Text embeddings showed what a good statement contains. The versions that groups accepted kept the dissenting voice inside the text while stating the majority position clearly, which is a balance that human mediators often resolve by softening both. A statement that quotes the dissent is harder to write than one that averages it away, and the embeddings show which version groups accepted. Respecting the majority while including the minority is the definition of a legitimate summary, and also of a hard editing problem.

A replication in a virtual citizens' assembly with a demographically representative sample of the United Kingdom reproduced the preference. That is the stronger test, because a citizens' assembly is the institution this tool would serve and its participants are not volunteers from a subject pool. A citizens' assembly recruits by sortition, so its members have no reason to please a researcher.

The obvious objection is that a model trained to find agreement will find agreement where none exists, and the paper does not test a group whose members disagree about a fact rather than a value. Preference for a statement is also not the same as a better decision, and the two come apart when a minority is right. A model trained on agreement will find agreement, and a group that disagrees about a fact is the case the design has not tested.
