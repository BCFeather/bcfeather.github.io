---
slug: "exomes-from-653000-people-tie-coding-variants-to-744-diseases"
title: "Exomes from 653,000 people tie coding variants to 744 diseases"
date: "2022-02-23T09:14:00+08:00"
categories: [science]
description: "A meta-analysis of whole-exome sequences from two national cohorts associates rare protein-coding variants with hundreds of disease endpoints and points to the genes behind them."
---

Genome-wide association studies read common variants, and the common variants they read sit mostly outside genes, which leaves the causal gene unnamed. Sequencing the protein-coding portion of the genome answers a different question, because a coding variant can be assigned to a gene, to a protein domain and sometimes to a mechanism. The cost of sequencing has fallen far enough that a national biobank can offer exomes for hundreds of thousands of people, and the analytical question has become how to test that many variants against that many diseases without drowning in false positives.

The study combined whole-exome sequences from 392,814 participants of the UK Biobank with imputed genotypes from 260,405 participants of FinnGen, giving 653,219 people in total. Association tests ran against 744 disease endpoints drawn from hospital records and national registries, and the analysis separated rare from low-frequency alleles so that the two classes could be interpreted differently. A variant seen in a handful of people carries little information on its own, and the test has to borrow strength from the gene it sits in.

Gene-level tests supplied that strength. Rather than testing each variant separately, the authors asked whether the burden of predicted damaging variants in a gene differed between cases and controls, which pools many rare alleles into one statistic. The result is a list of gene-disease pairs in which the gene is named by construction, and some of those pairs had not been reported by the common-variant studies that cover the same diseases.

The endpoints cover the range of adult medicine, from circulatory disease to psychiatric diagnoses, and the number of associations differs enormously between them. Diseases with a large genetic component and a clear diagnostic code accumulate hits, while conditions defined by clinical judgement accumulate few. That gradient is a property of the phenotype as much as of the biology, and it is the reason the same cohort yields a rich map for cardiometabolic disease and a sparse one for disorders that are diagnosed by exclusion.

Statistical power is the binding constraint throughout. A burden test over a gene with a hundred rare variants is sensitive to the frequency spectrum of those variants, and the two cohorts differ in ancestry composition, which changes both the spectrum and the imputation quality. The meta-analysis handles that by modelling cohort as a random effect, and the price is wider intervals. Replication in a third cohort remains the standard the field applies before a gene-disease pair is treated as established.

What the dataset offers the clinic is a route from a variant of uncertain significance to a gene with a statistical prior. A rare missense change in a gene that the meta-analysis ties to the same disease is more likely to be worth following up than the same change in a gene with no signal, and that ranking is what a diagnostic laboratory needs. The resource is public, and the next version will grow as exomes accumulate.
