---
slug: "a-learned-model-predicts-how-well-a-prime-editor-will-edit"
title: "A learned model predicts how well a prime editor will edit"
date: "2023-04-28T09:00:00+08:00"
categories: [science]
description: "DeepPrime was trained on 338,996 pegRNA pairs and 3,979 engineered pegRNAs to predict prime editing efficiency across eight editor systems, seven cell types and edits up to three base pairs, and it outperformed earlier predictors on held out data."
---

Prime editing writes a sequence by extending a nick with a reverse transcriptase, and the efficiency of that write varies by orders of magnitude between sites. A paper in *Cell* trains a model to predict the variation before an experiment is run. A good predictor turns library design into a computational task. A pegRNA carries a spacer, a scaffold and an extension that templates the new sequence, and each part can be optimized. Prime editing still depends on the mismatch repair status of the cell, and the cell type labels capture part of that dependence.

The training set contained 338,996 pegRNA pairs and 3,979 engineered pegRNAs, and a set of that size covers enough sequence context to learn. Libraries were built so that the same editor was tested across many sites and the same site across many editors. That crossed design is what lets a model separate the effect of the site from the effect of the enzyme. Library members were measured by amplicon sequencing, and sequencing counts convert into an efficiency for each design.

DeepPrime covers eight prime editing systems, seven cell types and edits of up to three base pairs. Coverage matters because a model trained on one editor does not transfer to a variant with a different reverse transcriptase. The same argument applies to cell type, where chromatin and repair machinery both differ. Features include the composition of the extension, the melting temperature of the spacer and the local chromatin signal.

The model beat earlier predictors on held out data, and a held out comparison is the only test that distinguishes learning from memorization. Gains were largest at sites where the earlier models failed, which is where a predictor has value. Improvements at easy sites would change little in practice. The model predicts a continuous score, so a user can rank candidates instead of choosing between pass and fail.

Sequence features enter the model through a convolutional encoder, and the encoder learns which motifs near the edit site matter. A learned representation replaces the hand built rules that earlier tools relied on. Hand built rules struggle once the number of relevant features grows. Training data came from published screens and from new libraries built for the study, and combining sources widened the range of sites.

Engineered pegRNAs carry a structured motif that protects the RNA from degradation, and the model scores them separately from the original design. Separate scoring acknowledges that the two designs fail for different reasons. A user can then choose the architecture before ordering a library. Cross validation held out whole loci instead of individual guides, and that split tests generalization to new regions.

Prediction compresses a screening campaign into a ranking, and a ranking is what a laboratory needs when it can test only a fraction of candidate sites. The model is a design tool and not a replacement for measurement, since the edits it scores still have to be verified. Used that way, it should cut the cost of reaching a working edit.
