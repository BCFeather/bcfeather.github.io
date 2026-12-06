---
slug: "a-protein-language-model-scored-all-450-million-possible-missense-variants"
title: "A protein language model scored all 450 million possible missense variants"
date: "2023-08-10T10:20:00+08:00"
categories: [science]
description: "ESM1b, a 650-million-parameter model, predicted the effects of every possible missense variant in the human genome and outperformed existing methods on 150,000 clinical variants and 28 deep mutational scans, *Nature Genetics* reports."
---

Variant interpretation is the bottleneck of clinical genetics. A missense change is the most common kind of variant found in a patient, most of them are rare, and the evidence needed to call one pathogenic usually does not exist. The model was trained to predict masked amino acids from context, a self-supervised objective that requires no labels and scales with the size of the sequence database.

Databases of variants of uncertain significance grow faster than the functional assays that could resolve them, and computational predictors have filled the gap with scores of modest accuracy. A protein language model trained on sequences alone is a different kind of predictor: it learns what a protein family looks like and asks whether a substitution is plausible. Deep mutational scans measure the effect of every substitution in a short protein region, and 28 of them covering different functions provide independent validation.

ESM1b has 650 million parameters and was trained on protein sequences rather than on labelled variants. The authors used it to score all of the approximately 450 million possible missense variants in the human genome and published the results on a web portal, so that any variant a laboratory encounters already has a number attached. The strongest predictions came for variants in conserved positions, and the weakest for disordered regions where the sequence carries less information about structure.

The model outperformed existing methods at classifying about 150,000 missense variants from ClinVar and the Human Gene Mutation Database as pathogenic or benign, and at predicting measurements across 28 deep mutational scanning datasets, which are the closest thing to ground truth that the field has. The results appeared in *Nature Genetics* on 10 August. Isoform-specific predictions address a real reporting problem, since a variant that damages a minor transcript may be irrelevant in the tissue where the gene matters.

Isoform awareness was an unexpected gain. About two million variants were annotated as damaging only in specific protein isoforms, which matters because clinical reporting often assumes one canonical transcript per gene. The portal returns a score for every possible substitution, which means a laboratory can look up a variant that has never been seen in a patient or in a database.

The training data are the limitation. Sequence databases are dominated by well-studied families, and a protein with no close homologues is scored with less confidence than a kinase, so the portal's output should not be read as uniform across the proteome. Calibration varies by protein family, and a raw score should be converted to a likelihood ratio within a family before it is used in a clinical report.

A score is not a classification. Clinical guidelines require evidence of a mechanism, and a language model that says a substitution is unlikely to fold properly is a supporting line rather than a diagnosis, which is how the authors present it. The method also scored in-frame insertions and deletions and stop-gain variants, which are outside the missense case it was designed for and were handled by a generalisation of the approach.
