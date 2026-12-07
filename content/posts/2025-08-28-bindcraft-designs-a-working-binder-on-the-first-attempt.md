---
slug: "bindcraft-designs-a-working-binder-on-the-first-attempt"
title: "BindCraft designs a working binder on the first attempt"
date: "2025-08-28T10:10:00+08:00"
categories: [technology]
description: "Using AlphaFold2 weights without high-throughput screening, BindCraft produced nanomolar binders against cell-surface receptors, allergens, CRISPR-Cas9 and an enterotoxin, with success rates from 10 to 100 per cent."
---

A protein binder is a small protein that grips a chosen target, and the useful ones are usually found by immunizing an animal or by screening a library. Both routes are slow and both are empirical. An antibody takes months to raise and a binder takes a design cycle. The difference matters for reagents, for diagnostics and for therapy.

Computational design promised to replace the screen, and it has been limited by hit rate. A pipeline that proposes a thousand sequences and yields one binder is a research tool rather than a manufacturing process. Hit rate decides whether design is a tool or a curiosity. Ten per cent changes a workflow and one per cent does not. The pipeline removes the screen, and the screen is the part that costs a month.

BindCraft, reported in *Nature* on 27 August, is an open-source pipeline that uses AlphaFold2 weights to generate binders. The reported success rates run from 10 to 100 per cent depending on the target, without high-throughput screening. AlphaFold2 weights encode the structure of protein complexes. Using them for design is a different task from using them for prediction.

The targets are the evidence. The authors designed binders against cell-surface receptors, common allergens, de novo designed proteins and multi-domain nucleases including CRISPR-Cas9. A multi-domain nuclease is the hard target. A binder must grip a surface that moves and that is partly occupied by DNA.

Function was tested in three settings. A binder reduced IgE binding to birch allergen in patient-derived samples, another modulated Cas9 editing activity, and a third reduced the cytotoxicity of a foodborne bacterial enterotoxin. Delivery is the fourth application. Receptor-specific binders redirected adeno-associated virus capsids towards chosen cells, which is the problem that gene therapy has to solve before systemic dosing works. Three functional assays test three kinds of consequence. Allergen blocking, editing modulation and toxicity reduction are not surrogate endpoints.

Designing without a known binding site is the capability that separates this from earlier work. A pipeline that needs the epitope specified is doing less than one that finds a surface patch on its own. Capsid retargeting is the application with a clinical path. A vector that infects the wrong tissue is the limitation of systemic gene therapy.

The claim of one design and one binder is a claim about reliability, and reliability is what turns a method into a product. The remaining question is whether the success rate holds for targets that are not chosen because they are designable. An unknown binding site is the realistic case. A target chosen because its epitope is known is a target chosen to be easy. A method that needs the epitope has been available for years and has not replaced the screen. One design and one binder is the slogan the field has wanted. The test is whether it holds for targets nobody selected for designability. A resistant target would show up as a low success rate rather than as a false claim.
