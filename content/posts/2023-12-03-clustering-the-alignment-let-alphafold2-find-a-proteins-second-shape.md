---
slug: "clustering-the-alignment-let-alphafold2-find-a-proteins-second-shape"
title: "Clustering the alignment let AlphaFold2 find a protein's second shape"
date: "2023-12-03T15:20:00+08:00"
categories: [science]
description: "Splitting a multiple sequence alignment into clusters made AlphaFold2 predict alternative conformational states, confirmed by NMR and by designed mutations that flipped KaiB."
---

AlphaFold2 predicts one structure per sequence, and many proteins have several. A metamorphic protein adopts two folds from the same chain, and a disease mutation often shifts the population between them, which is exactly the information a single prediction discards. A single prediction is an average over the evolutionary record, and an average of two folds is a structure no molecule adopts.

A paper in *Nature* on 13 November shows that clustering a multiple sequence alignment by sequence similarity before prediction makes AlphaFold2 sample the alternative states. The method, called AF-Cluster, treats each sub-family as evidence for the conformation that sub-family favours, which is the evolutionary signal a single alignment averages away. Clustering is a choice of granularity, and the number of clusters has to be matched to the depth of the alignment. Too few clusters reproduce the single-structure answer, and too many fragment the signal into noise.

KaiB was the test case, a cyanobacterial protein that switches between two folds as part of a circadian oscillator. Predictions of both conformations distributed across the KaiB family in clusters, and nuclear magnetic resonance confirmed that a cyanobacterial variant is stabilized in the opposite state from the one that had been studied. The cyanobacterial variant was chosen because its sequence sits at a branch where both folds are plausible. NMR is the right confirmation because it reports populations in solution rather than one static structure.

The method's sensitivity to point mutations was then tested prospectively. Three mutations were designed to flip KaiB from *Rhodobacter sphaeroides* into the fold-switched state, and all three did, which is a prediction made before the experiment rather than explained after it. Designing mutations before the experiment is what separates a predictive method from a fitting exercise.

Screening families without known fold switching found a candidate in Mpt53, an oxidoreductase from *Mycobacterium tuberculosis*, whose putative alternative state has not yet been confirmed. That is the use case that matters for drug discovery, where an unseen conformation can be the one a ligand binds. Mpt53 is a secreted protein with a disulfide-rich fold, and an alternative state would change which surface a ligand sees.

Two structures from one sequence remain a hard problem, and the method finds states that evolution has sampled rather than states a ligand induces. A conformation that appears only on binding has no sub-family to cluster, and molecular dynamics or experimental screening is still needed for it. Ligand-induced conformations stay outside the method's reach, and that is where experimental methods still earn their keep. A second fold that evolution sampled is the common case, and one that only a ligand stabilizes is the exception the method cannot reach.

The practical lesson is about alignments. A deep alignment is treated as a source of conservation, and the same data carry the evidence of divergence, which is where a second fold hides. For a structural biologist the practical advice is to cluster before predicting, which costs minutes and sometimes returns a second answer.
