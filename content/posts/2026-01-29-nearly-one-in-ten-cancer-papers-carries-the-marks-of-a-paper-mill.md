---
slug: "nearly-one-in-ten-cancer-papers-carries-the-marks-of-a-paper-mill"
title: "Nearly one in ten cancer papers carries the marks of a paper mill"
date: "2026-01-29T16:50:00+08:00"
categories: [science]
description: "A classifier trained on retracted paper mill articles flags 9.87% of 2.6 million cancer research papers, including many in high-impact journals, according to a *BMJ* study."
---

Paper mills sell authorship on manuscripts that are generated to order, and their output has been visible mainly through retractions. Retraction is slow, incomplete and concentrated in journals that watch for it, so the published literature contains papers that no one has yet marked. Estimating how many requires a signal that can be applied at corpus scale. Retraction is the visible end of a process that begins with a manuscript written to a template and sold to a list of authors. Publishers can screen at submission, and the model is cheap enough to run on every manuscript.

The authors trained a BERT-based text classifier on 2,202 retracted paper mill papers listed in the Retraction Watch database. The model read titles and abstracts, and it was validated on independent data assembled by image integrity experts. It was then applied to original cancer research articles in PubMed published between 1999 and 2024. The study appeared in *The BMJ* on 29 January. Reading only titles and abstracts limits the signal to phrasing, which is exactly the part a mill reuses.

The model reaches an accuracy of 0.91. Applied to 2,647,471 papers, it flags 261,245, or 9.87%, with a confidence interval from 9.83 to 9.90. The flagged share rises over the period, both across the corpus and within the top decile of journals by impact factor. More than 170,000 papers with Chinese affiliations are flagged, which is 36% of Chinese cancer research articles, and most publishers hold substantial numbers. Nearly a tenth of a literature is a claim about the corpus, and it means flagged papers are present in reviews and meta-analyses.

Titles and abstracts are where mills leave their fingerprints, because templates are reused and phrasing is copied across projects that have nothing in common. A text classifier can learn those templates without learning the science, which is why it works across cancer types. Validation against image experts is the check that separates mill output from merely awkward writing. Image duplication would catch another slice, since mills reuse panels as well as sentences.

Text similarity is not proof of fabrication, and a classifier at 0.91 accuracy will produce false positives in a corpus of millions. Prevalence estimates depend on the training set, which comes from papers that were retracted rather than from the full population of mill papers. Country and publisher breakdowns describe where the flagged papers are, and they invite explanations that the method cannot test. The rise over time matches the period in which authorship brokerage became industrial.

Image integrity screening, author-level pattern detection and editorial triage at submission would each catch part of the problem. Reporting the classifier's flags alongside retraction data would let the estimate be checked as retractions accumulate. Collective action is the conclusion the numbers support, since no single journal can absorb a tenth of its submissions. A false positive rate of a few per cent at this prevalence still yields tens of thousands of clean papers marked as suspect.
