---
slug: "gene-synthesis-screening-can-be-evaded-by-designed-proteins"
title: "Screening at gene synthesis firms could be evaded by AI-designed proteins"
date: "2025-10-02T09:03:00+08:00"
categories: [science]
description: "Redesigned variants of proteins of concern passed the homology screens used by DNA suppliers, and the authors deployed patches that improved detection of synthetic homologs."
---

Every synthetic gene ordered from a supplier passes through a screening step. The company compares the sequence against lists of regulated pathogens and toxins and refuses orders that match too closely. That screen is the main choke point between a design on a laptop and a living organism, and its accuracy therefore carries a great deal of weight. It is also a similarity search, and similarity is a proxy that a generative model can attack without meaning to.

A paper in *Science* on 2 October tests whether the screen survives the current generation of protein design tools. The authors took proteins of concern and used open-source AI software to generate variants, then asked whether the screening tools would flag them. Many variants passed. The redesigns changed enough of the sequence to defeat a homology search while preserving the fold, and a preserved fold is most of what makes a protein do its job.

That vulnerability is structural rather than accidental. A protein can differ by forty per cent in sequence and still adopt the same structure, which is the fact that makes remote homology detection hard in ordinary biology. A design tool that optimizes for fold while sampling sequence space will produce exactly the variants a similarity screen is worst at catching. No malice is required, only a generative model doing what it was built to do.

A patch was released alongside the paper. Working with the screening providers, the authors updated detection methods and report greatly improved rates against synthetic homologs, the class most likely to retain wild-type behaviour. Publishing the evasion and the fix at the same time is the right order, since a paper describing how to pass a screen is also a paper describing how to build something that should not be built.

What a patch cannot fix is the asymmetry. A defender must catch every functional variant and an attacker needs one to slip through, and the defender's list is always a revision behind the designer's latest output. Screening is also a filter on a supply chain, and a supply chain has many suppliers in many jurisdictions, each with its own list and its own appetite for refusal.

Policy is where the question of responsibility sits. A synthesis company can screen, a software vendor can restrict its model, and a funder can attach conditions, and none of the three sees the whole pipeline. The paper's contribution is to make the gap measurable, which is the precondition for any argument about who should be obliged to close it.

None of this turns protein design into a weapon. It makes the screening layer a system that needs maintenance, in the way any classifier does when its input distribution shifts under it. The shift here is produced by tools that improve every year, so the maintenance interval is getting shorter while the number of sequences a model can generate in an afternoon keeps rising.
