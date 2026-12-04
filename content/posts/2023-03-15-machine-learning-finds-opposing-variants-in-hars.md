---
slug: "machine-learning-finds-opposing-variants-in-hars"
title: "Machine learning finds opposing variants inside human accelerated regions"
date: "2023-03-15T11:30:00+08:00"
categories: [science]
description: "A machine-learning dissection of 2,645 human accelerated regions finds that 43 per cent carry variants with large opposing effects on chromatin and 14 per cent on enhancer activity, the authors report in *Neuron*."
---

Human accelerated regions are stretches of the genome that changed rapidly since the split from chimpanzees, and many lie in non-coding sequence that regulates when and where genes are active. Their function has been hard to dissect because a single region contains many variants, each with small and possibly opposing effects. Machine learning offers a way to rank those variants and test them in living neural cells, which the study uses to ask why these regions evolved so fast.

In *Neuron* in March 2023, the authors used machine learning to interrogate all human-chimpanzee variants in 2,645 human accelerated regions, then confirmed the predictions with massively parallel reporter assays in human and chimpanzee neural progenitor cells. The model ranked effects on chromatin state and neurodevelopmental enhancer activity, and the experiments compared the same sequences across species. The approach combines computational prioritization with a functional assay rather than relying on prediction alone.

The central finding is that 43 per cent of the accelerated regions contain variants with large opposing effects on chromatin state, and 14 per cent contain variants with large effects on neurodevelopmental enhancer activity. The pattern is consistent with compensatory evolution, in which one variant shifts activity in one direction and another offsets it. The reporter assays confirmed the species-specific enhancer activity predicted by the model, and the model could predict that activity from the presence and absence of transcription-factor footprints.

A striking result concerns the trans environment. The activity of a given accelerated-region sequence was nearly identical in human and chimpanzee cells, even though the two species differ in the factors present, which suggests that the regions evolved by changing their ability to bind factors that exist in both species rather than by adapting to a species-specific cellular background. The machine-learning dissection therefore identifies the cis-regulatory variants that matter and links them to binding sites, giving a mechanistic account of rapid evolution.

The reporter assays measure enhancer activity in cultured progenitor cells, which may not reproduce the timing, tissue context or three-dimensional chromatin environment of the developing brain. The 2,645 regions are a selected set, and the model's predictions depend on the training data and on the features it was given, so the percentages should not be generalized to all non-coding evolution. The study identifies functional variants but does not prove that each one was selected for a specific cognitive trait, and the link to human brain evolution remains inferential.

Testing the leading variants in organoids or animal models, and measuring their effects on neuronal development and behaviour, would move the work from enhancer activity to organismal function. For evolutionary biology, the result shows that rapid sequence change can reflect compensation among variants within a region, and it gives a prioritization method for the many non-coding differences between humans and other apes. The next step is to connect the validated enhancers to their target genes and to the developmental processes they control.
