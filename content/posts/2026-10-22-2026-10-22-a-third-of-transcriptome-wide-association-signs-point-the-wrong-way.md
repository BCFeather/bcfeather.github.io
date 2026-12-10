---
slug: "2026-10-22-a-third-of-transcriptome-wide-association-signs-point-the-wrong-way"
title: "A third of transcriptome-wide association signs point the wrong way"
date: "2026-10-22T14:50:00+08:00"
categories: [science]
description: "Benchmarking in *Nature Genetics* finds false sign rates of 23 per cent for plasma proteins and 33 per cent for complex traits in TWAS results."
---

Transcriptome-wide association studies take genetic variants that regulate gene expression, combine them with genome-wide association results, and produce a per-gene estimate of both association and direction: this gene's expression goes up in people with the disease, or down. Direction is what drug developers use, because it tells them whether to inhibit a target or activate it. A paper in *Nature Genetics* on 22 October reports that the direction is wrong a third of the time.

Linkage is the method's weak point. Variants that regulate expression in one tissue sit near other variants that affect the trait through a different mechanism, and when the two are tightly linked, the expression instrument tags the trait haplotype and the analysis attributes the effect to the gene. The association can be real in the sense that a gene is involved, while the direction is inherited from the wrong variant.

The authors built two benchmarks where the expected direction is known independently, an approach borrowed from methods papers in statistics that grade an estimator against a truth the estimator cannot see. For plasma proteins, higher expression of a gene should generally raise the concentration of its protein product, so a TWAS that reports a negative effect for a gene whose protein rises with the trait is pointing the wrong way. For complex traits, loss-of-function burden tests give the direction expected from reduced function, and a gene whose damaging variants protect against a disease should not appear in a TWAS as a risk gene with higher expression.

Both benchmarks produced high discordance. The false sign rate was 23 per cent for plasma proteins and 33 per cent for complex traits, which means that a substantial share of published direction-of-effect claims would send a drug programme the wrong way. The authors attribute most of the discordance to expression quantitative trait loci in tissues that are not relevant to the trait, tagging haplotypes through distinct but tightly linked regulatory variants.

Caution is warranted about a method used to prioritize targets at scale, and the warning arrives at a moment when several companies are building target discovery pipelines on exactly this logic. A wrong sign does not make a gene irrelevant, and a TWAS hit with a wrong direction may still nominate the right gene for the wrong reason. It does mean that direction should be checked against an orthogonal source, such as a burden test, a tissue-matched experiment or a protein quantitative trait locus, and that a target nomination resting on a TWAS sign alone is weaker than the literature treats it.

Benchmarks are never perfect. Protein concentrations depend on clearance as well as synthesis, and loss-of-function burden tests exist for a minority of genes and only for traits with enough sequenced cases. The paper's remedy is unglamorous and correct: report the colocalization evidence alongside the sign, use expression data from the tissue that matters, and treat a TWAS direction as a hypothesis rather than a result.
