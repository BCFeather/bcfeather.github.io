---
slug: "evo-writes-megabase-genomes-and-designs-a-working-crispr-system"
title: "Evo writes megabase genomes and designs a working CRISPR system"
date: "2024-11-12T09:00:00+08:00"
categories: [technology]
description: "A genomic foundation model trained on millions of prokaryotic and phage genomes predicts function zero-shot, designs protein-RNA and protein-DNA systems, and generates megabase-scale sequence."
---

Language models learn grammar from text, and DNA has a grammar that runs from the codon to the operon to the chromosome. A model with a long enough context could in principle learn all three, and the constraint has been context length rather than parameter count. A bacterial genome is about four million bases, and a model that reads a thousand of them sees a gene and not an operon.

Nguyen and colleagues trained such a model, publishing in *Science* on 15 November. Evo uses a striped hyperparallel architecture that handles sequences of up to a megabase, and it was trained on millions of prokaryotic and phage genomes, a corpus chosen because bacterial genomes are compact and densely functional. The architecture distributes the sequence across devices so that attention can span a megabase without quadratic cost becoming prohibitive.

The paper reports scaling laws for DNA that mirror the ones observed for text and images. Loss falls predictably with parameters and data, which is the evidence that the architecture is learning structure rather than memorising sequences. Scaling laws are the evidence that the model learns the statistics of genomes rather than memorising them, because memorisation does not improve smoothly with size.

Zero-shot function prediction is competitive with models built for a single task. Given a sequence and no fine-tuning, Evo assigns plausible function to DNA, RNA and protein, which is a claim about transfer across the three molecules rather than within one. Zero-shot prediction means the model never saw the labels, so its accuracy measures what pretraining captured rather than what fine-tuning added. Protein language models do this for amino acids, and the claim here is that DNA carries enough signal for the whole molecule.

Generation is the more striking result. The model produced functional CRISPR-Cas and transposon systems, which are protein-RNA and protein-DNA machines whose components have to be compatible with each other. Designing a pair that works requires the model to have learned the constraints that bind a guide RNA to its nuclease. A transposon system is a sequence that encodes a protein and the sites it acts on, and the two have to be compatible.

At larger scale it generated megabase sequences with plausible genomic architecture, including the statistics of gene density and the spacing of regulatory elements. Whether such a sequence sustains a living cell is a different question, and the paper does not put one into a bacterium. A megabase of generated DNA is longer than most synthetic constructs and shorter than a minimal genome.

The safety framing is unavoidable and the authors address it. A model that can design a CRISPR system can design one that targets a human sequence, and the controls that govern synthesis of DNA are the layer that has to hold, because a model's weights cannot be unlearned. The controls on synthesis already exist, and a model lowers the cost of design more than it creates a new bottleneck.
