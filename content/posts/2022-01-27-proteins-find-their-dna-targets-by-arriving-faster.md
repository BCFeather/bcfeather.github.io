---
slug: "proteins-find-their-dna-targets-by-arriving-faster"
title: "Proteins find their DNA targets by arriving faster"
date: "2022-01-27T14:33:00+08:00"
categories: [science]
description: "A model tested on thousands of lac operator variants and on single molecules shows that sequence specificity in DNA binding comes mostly from how quickly a protein recognizes a target rather than from how long it stays once bound."
---

A transcription factor locates a few specific sites among millions of similar sequences, and the specificity of that search is usually explained by residence time: the protein sticks to its true target and falls off the others. An alternative account puts the difference in the encounter, with the protein recognizing the right sequence faster and therefore visiting it more often. Work in *Science* on 27 January 2022 tests the two accounts against each other. Kinetic measurements are harder than equilibrium ones, which is part of why the residence-time account went unchallenged for so long.

Its prediction is an anticorrelation between the macroscopic rates of association and dissociation. If specificity comes from recognition, sequences that are bound faster should also be released faster, because the same interaction that speeds the encounter destabilizes the complex. That prediction is counterintuitive, since faster binding and slower release are usually imagined to go together. The prediction is a consequence of detailed balance, and it holds for any system in which the same interactions govern the encounter and the escape.

Tests used thousands of variants of the lac operator, measured with a protein binding microarray that reports the occupancy of each sequence, and single-molecule experiments that followed individual lac repressor molecules binding and unbinding. Together the two measurements give the association and dissociation rates for each variant rather than only the equilibrium constant. Microarrays give occupancy at equilibrium, and the single-molecule work gives the rates that the model needs, so the two had to be combined, and neither measurement alone would settle the point.

Sequence specificity turned out to be governed mainly by association. The variation in the probability of recognizing different targets is at least 1.7 times as large as the variation in microscopic dissociation rates, which means that the search, and not the stability of the final complex, does most of the discriminating. The anticorrelation the model predicted appeared in the data. A faster encounter with the true site produces a shorter-lived complex, and the two effects cancel in the equilibrium constant that a binding assay reports.

Efficiency follows from the arrangement. A protein that lingers on near-target sequences wastes time that could be spent searching, and a protein that releases them quickly returns to the search while still preferring the true site. Modulating the binding rate works because it changes how long the protein spends on each sequence. A search that lingers on nontarget DNA is slower than one that samples many sites briefly, and the rates measured here favour brief sampling.

Measurements were in vitro, with purified protein and naked DNA, and the cell adds chromatin, crowding and competitor proteins that change both rates. One repressor family with a well-characterized operator set is a narrow base from which to generalize, and the microarray reports occupancy for sequences that may never occur in a genome. Competition with nucleoid proteins and the compaction of chromatin change the effective search volume, and neither was present in the flow cell.

For anyone predicting binding sites from sequence, the result shifts the weight. Models trained on equilibrium affinities may be learning the wrong quantity, and kinetic measurements of association would rank candidate sites differently. The search problem that a transcription factor solves is dynamic, and the specificity it achieves is a property of that dynamics. Models trained on equilibrium affinities may be learning a quantity that averages away the discrimination.
