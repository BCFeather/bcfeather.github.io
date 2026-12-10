---
slug: "human-accelerated-regions-rewire-the-folding-of-the-genome"
title: "Human accelerated regions rewire the folding of the genome"
date: "2023-04-28T10:25:00+08:00"
categories: [science]
description: "Combining an alignment of 241 mammalian genomes with deep learning and chromatin capture in neural progenitors shows human accelerated regions sitting in domains whose three-dimensional organization differs between humans and chimpanzees, as reported in *Science*."
---

Some stretches of the genome are almost identical across mammals and yet differ markedly in humans, and those human accelerated regions have been candidates for what makes our lineage distinctive since the first ones were found. A conserved sequence that changed only on our branch is a natural place to look for a human-specific function. The difficulty has always been assigning them a function, because most sit outside genes, in regions with no obvious role.

A paper in *Science* from the Gladstone Institutes gives them a role in three dimensions. The authors built a catalogue of human and chimpanzee accelerated regions using an automated pipeline and an alignment of 241 mammalian genomes, which is a far denser comparative set than earlier studies had. More genomes mean that the background rate of change can be estimated rather than assumed.

They then asked where those regions sit in the folded genome. Using chromatin capture in human and chimpanzee neural progenitor cells, together with deep learning models that predict how a sequence folds, they found the accelerated regions enriched in topologically associating domains, the megabase-scale loops within which enhancers and promoters can find each other. A regulatory element only matters to a gene if the two end up in the same loop.

Within those domains, the human-specific variants coincide with changes in the contacts that form, and the genes whose contacts change are differentially expressed between the two species. The picture that emerges is enhancer hijacking: a regulatory element that used to contact one promoter now contacts another, and the difference is written in the handful of bases that changed on the human lineage.

That mechanism explains why a region can be conserved in sequence across hundreds of millions of years and still be free to change function, since the change required is a single base pair in a contact site rather than a new gene.

The limits are those of the comparison. Neural progenitor cells are one cell type at one stage, and the folding of the genome differs between tissues and across development, so the domains described here are a sample rather than the landscape. The deep learning models are trained on human data and applied to chimpanzee sequence, which introduces a systematic uncertainty that is hard to quantify but is unlikely to create a signal of this kind from noise.

What the paper does is turn a list of conserved-but-different loci into a mechanism, and it makes a prediction that can be tested: if enhancer hijacking is the explanation, then editing the human bases back to the ancestral state in a cell model should restore the ancestral contacts and shift expression towards the chimpanzee pattern. The reverse edit, installing the human bases in a chimpanzee cell, would test the same claim from the other direction. That experiment is now technically feasible, and it is the one that would settle the case.
