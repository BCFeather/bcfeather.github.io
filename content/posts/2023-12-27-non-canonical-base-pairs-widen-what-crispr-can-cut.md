---
slug: "non-canonical-base-pairs-widen-what-crispr-can-cut"
title: "Non-canonical base pairs widen what CRISPR can cut"
date: "2023-12-27T14:30:00+08:00"
categories: [science]
description: "Guides that form non-Watson-Crick pairs with the DNA target still support cleavage by Cas effectors, which relaxes the sequence constraints that limit where an editor can be placed."
---

A CRISPR effector finds its target by pairing a guide RNA with a DNA strand. The pairing follows the Watson-Crick rules in the textbook, and a mismatch at a critical position usually abolishes cleavage, which is what makes the system specific. A guide of twenty nucleotides pairs along its full length, and the pairing energy pays for the conformational change that activates the enzyme. A single mismatch costs enough energy to stall the enzyme at the checkpoint where the guide is proofread.

The specificity is also the limitation. An editor can only be placed where a suitable protospacer adjacent motif and a suitable guide sequence coincide, and the constraint excludes a large share of the positions that a geneticist would want to change. A protospacer adjacent motif of two or three bases sits next to the target, and the effector recognizes it before it unwinds the duplex. An editing site needs both a motif and a guide that the pairing rules allow, and the second constraint is the one that this work relaxes.

Results reported in *Proceedings of the National Academy of Sciences* on 27 December map the tolerance. A library of guides was designed with defined non-canonical pairs at each position, and each guide was tested for cleavage in vitro and in cells. Each guide carried one defined substitution at one position, so the effect of a single pair could be isolated from the rest of the duplex. Cleavage was measured by sequencing the products, which reports the position and the fraction in one experiment.

Several non-canonical pairs supported cleavage, including wobble pairs at the position where the guide's guanine meets a thymine in the DNA, and the efficiency depended on the position within the guide. A wobble pair at the first position of the guide retained roughly half the activity, and pairs at the middle positions were less tolerated. The pattern matches the geometry of the helix, since the middle of a guide has to fit inside the cleft of the enzyme.

Its tolerance is a handle for design. A guide whose target contains a mismatch can be rescued by choosing a nucleobase that pairs through a non-canonical geometry, and the rescue restores activity at a site that the canonical rules exclude. A designer who needs a cut at a particular base can now choose a guide that accepts the local sequence. The design rule is a table of tolerated pairs, and the table is short enough to use by hand.

Tolerance is a risk for specificity. A guide that accepts a non-canonical pair at one position will also accept some off-target sites, and the specificity profile has to be remeasured for each new pairing rule. A specificity profile is measured by sequencing the cuts across a genome, and the profile changes when the pairing rules change. An editor that accepts more pairs cuts more places, and the trade-off is the same one that every nuclease faces.

Its structural basis is the next question. A non-canonical pair distorts the helix, and the distortion changes the conformation that the effector recognizes, which is why the effect varies with position and not only with the identity of the pair. A distortion that a non-canonical pair introduces is local, and the enzyme reads it as a partial match. A structure of the complex with such a pair would show whether the distortion is compensated by a shift of the guide.
