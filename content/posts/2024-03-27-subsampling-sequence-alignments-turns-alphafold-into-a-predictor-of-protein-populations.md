---
slug: "subsampling-sequence-alignments-turns-alphafold-into-a-predictor-of-protein-populations"
title: "Subsampling sequence alignments turns AlphaFold into a predictor of protein populations"
date: "2024-03-27T11:20:00+08:00"
categories: [science]
description: "By subsampling multiple sequence alignments before prediction, the authors recovered the relative populations of protein conformations and matched nuclear magnetic resonance measurements on two proteins, they report in *Nature Communications*."
---

AlphaFold 2 predicts a protein structure with an accuracy that has changed structural biology, and it predicts one structure. A protein in solution occupies an ensemble, and the relative populations of its conformations decide much of its behaviour. An ensemble is what a structural biologist actually needs, and a single model has been the field's most conspicuous simplification.

A limitation is built into the design. The network was trained to predict the ground state conformation from a multiple sequence alignment, and the alignment is used whole, so the coevolutionary signal it encodes is averaged into a single answer. Ground state prediction is accurate precisely because the alignment averages away the alternative conformations the authors now want to recover.

Subsampling the alignment is the alternative. By repeatedly drawing subsets of sequences and predicting from each, they convert one network into a distribution of predictions, and the frequency of each conformation becomes an estimate of its population. Subsampling is a way of asking the same network a question it was not trained on, and the fact that it answers at all is the interesting result. It is reported in *Nature Communications* on 27 March.

Exchange rates on the millisecond to second scale fall inside its range, and many functional transitions sit there. Two proteins with very different amounts of available sequence data were used, the kinase Abl1 and granulocyte-macrophage colony-stimulating factor, and in both cases the predicted populations agreed with the experimental ones. Nuclear magnetic resonance measures exchange rates on a timescale that matches many functional transitions, which is why it is the right arbiter. Abl1 is also the protein on which the original AlphaFold accuracy claims rested, so its use here is a deliberate comparison with earlier work.

That the method works at two extremes of alignment depth is the useful part of the result. A protein with thousands of homologues and a protein with a few dozen impose different demands on the coevolutionary signal, and a method that holds across both is less likely to be an artefact of one alignment. Abl1 is a kinase whose activation loop has well characterized states, so agreement there is a meaningful check rather than a coincidence.

The approach inherits the biases of the alignment. If the sequence set is dominated by one kingdom or by one functional subclass, the subsampling will sample that bias rather than the protein's physics. Deep mutational or disorder-heavy proteins may also lack any well-defined ground state for the network to average. Sequence databases are unevenly sampled across protein families, and the method's reliability will vary with that unevenness.

Two proteins are a demonstration, not a validation set. The method will be judged on whether it predicts populations for proteins where NMR has not been done, and on whether it can be trusted for the drug targets where conformational selection decides whether a molecule binds. A practical use is prioritizing which conformations to target, and a wrong population estimate would send medicinal chemistry after the wrong state. A second question is whether the populations shift when a ligand binds, since conformational selection is how many drugs achieve specificity.
