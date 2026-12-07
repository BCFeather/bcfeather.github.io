---
slug: "a-vault-of-three-hundred-thousand-splice-events-predicts-what-a-variant-will-do"
title: "A vault of 335,663 RNA sequencing samples predicts what a splice site variant will do to an exon"
date: "2023-02-06T09:40:00+08:00"
categories: [science]
description: "Ranking the four most common unannotated splicing events seen across 335,663 reference RNA sequencing samples predicts mis-splicing with 92 per cent sensitivity, better than SpliceAI on 140 clinical cases, as reported in *Nature Genetics*."
---

A variant that sits in the two bases at either end of an exon almost always breaks splicing, but knowing that tells a clinician very little, because the break can remove the exon, activate a hidden site nearby, or do both at once. The consequences differ for the protein, and therefore for the diagnosis. A paper in *Nature Genetics* from the Children's Hospital at Westmead in Sydney proposes that the answer is largely empirical: look at what splicing has actually done around that site across a very large collection of human RNA sequencing data.

A set of 335,663 reference RNA sequencing samples was assembled, and unannotated splicing events were counted in each. For any given splice site they keep the four most frequent events, a set they call 300K-RNA Top-4. The reasoning is that a variant which weakens a canonical site will tend to reveal whichever cryptic site the splicing machinery already prefers in that tissue, and that preference is a property of the sequence and its context rather than of the disease.

Numbers are strong: across a set of variants the group had already solved by RNA testing, the Top-4 prediction recovered the observed mis-splicing with 92 per cent sensitivity. Within that, it identified 96 per cent of exon skipping events and 86 per cent of cryptic splice site activations. On 140 clinical cases it outperformed SpliceAI, a widely used deep learning predictor, in both sensitivity and positive predictive value.

Re-analysis is where the method earned its keep. Several cases that had been classified before the predictor existed turned out to carry a Top-4 event that the original analysis had missed, which means the empirical approach can revise old conclusions rather than only support new ones. The group has put the resource behind a web portal, SpliceVault, so that a laboratory can look up a site without rebuilding the dataset.

Coverage is the limitation. A cryptic site that appears in a rare tissue, or in a developmental stage absent from the reference collection, will not make the Top-4 list and will be invisible to the method. The sample set is also dominated by a few large projects and by European and North American donors, so sequence contexts that are common in other populations may be under-represented. The method predicts which event occurs, not how much of the transcript survives, and a variant that produces a stable but shortened protein raises a separate question from one that triggers decay.

Underneath sits a question about how clinical genetics uses prediction. SpliceAI and its relatives generalise from learned patterns, which is powerful where data are thin and opaque where they are rich. Counting real events across a hundred thousand samples is the opposite trade, and it suggests that some of the hardest interpretive problems in the field are now limited by data curation rather than by model capacity. A curated count is also auditable in a way that learned weights are not.
