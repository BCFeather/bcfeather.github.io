---
slug: "designing-a-binder-from-the-target-structure-alone"
title: "Designing a binder from the target structure alone"
date: "2022-03-24T10:10:00+08:00"
categories: [science]
description: "Against twelve targets, de novo binders under 65 amino acids reached nanomolar to picomolar affinity, and five crystal structures matched the computational models."
---

Designing a protein that binds a chosen patch on another protein used to start from an antibody or a natural partner. Starting from the target's structure alone, with no known binder, is the harder problem, because the space of interfaces is vast and the energy landscape flat. Antibodies solved the binding problem for decades by borrowing an immune system, and a designed binder is meant to do the same job without the animal.

The method enumerates binding modes over a selected region of the target surface, then concentrates the search near the modes that score best. From those modes it builds a backbone shaped to present the right side chains at the contact. The search is hierarchical because a full enumeration of interfaces is impossible, and the scoring function is cheap enough to run on the survivors.

Twelve targets with different shapes and surface chemistry were attempted, and the designs were tested in the laboratory rather than only scored in silico. The binders came out hyperstable, and after optimization they bound with affinities from nanomolar to picomolar. Twelve targets were chosen to span shapes and surface chemistry, which tests generality rather than depth on any one target. The affinity range matters because a reagent needs nanomolar and a therapeutic wants better.

Structures decide whether a design worked. Five binder-target complexes were solved by crystallography, and all five matched the models closely. That is the evidence that counts, since a binder that bound for some other reason would not reproduce the intended interface. A crystal structure is the only test that shows the interface atom by atom, and five of twelve is enough to establish that the models are not artefacts of scoring.

Scale is the second result. Nearly half a million computational designs and hundreds of thousands of point mutants were made and measured, and that volume turns the work into a dataset about what a protein interface tolerates. Success rates for a method like this are usually reported as anecdotes, and here they are statistics. The mutants ask which residues carry the affinity, and a designed interface should lose binding when its designed contacts are removed.

Limits sit in the success rate. Twelve targets is a demonstration, and the share that needed experimental optimization before reaching affinity is the number a user needs. The designs are small, which helps stability and limits the epitope they can cover. A binder of this size is short enough to be produced in a standard expression host, which keeps a reagent cheap at the scale a laboratory needs.

What it enables is a binder for any surface a structure resolves. Reagents, sensors and therapeutics all begin from the same step, and a method that removes the need for a natural partner removes the bottleneck that kept that step slow. Therapeutic use needs more than affinity, since a binder must survive in serum, avoid an immune response and reach the tissue, and none of those are objectives the method optimizes.
