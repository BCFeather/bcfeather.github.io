---
slug: "rfdiffusion-builds-picomolar-binders-against-flat-beta-strand-edges"
title: "RFdiffusion builds picomolar binders against flat beta-strand edges"
date: "2026-01-10T09:40:00+08:00"
categories: [science]
description: "Conditioning RFdiffusion on beta-strand pairing yields picomolar to nanomolar binders against seven cell-surface targets, with a co-crystal structure matching the design model, *Nature Communications* reports."
---

Computational binder design has become good at targets with a pocket, where a hydrophobic surface can be matched by a complementary one. Many of the interesting sites on a cell surface are flat, polar and exposed, and a flat polar surface offers little to grab. Beta strands are the extreme case, since their edge presents hydrogen-bond donors and acceptors in a line and nothing to bury. A pocket can be filled, and a flat face has to be extended, which is a different geometric problem. Mini-binders are small enough to reach a dense tumour and cheap enough to make, which is the format these designs fit.

The authors conditioned RFdiffusion to generate scaffolds that extend an existing beta sheet, matching the target's edge strand and complementing its polar groups with hydrogen bonds. They applied the method to edge-strand sites on KIT, PDGFR alpha, ALK-2, ALK-3, FCRL5, NRP1 and alpha-CTX. Designs were expressed, purified and tested for binding. The paper appeared in *Nature Communications* on 10 January. Beta strands also carry the contacts that hold antibody loops and protein interfaces together, so they are common drug targets.

Affinities run from picomolar to the middle of the nanomolar range, and the success rate is higher than unconditioned RFdiffusion achieves on the same sites. Specificity is high despite the shared beta-strand geometry, which is the result that matters for a therapeutic. A co-crystal structure of a binder with KIT is nearly identical to the design model. Conditioning means the model sees the target edge during denoising and places polar groups where the target expects them.

Pairing is the mechanism: an extended beta sheet has a repeating pattern of hydrogen-bond donors and acceptors, so a designed strand can satisfy every polar group along the target edge. Specificity comes from the exact register of that pairing plus additional contacts outside the strand. Getting the register right is what a diffusion model conditioned on the target can do and a generic docking run cannot. Picomolar affinity on a flat hydrophilic face is unusual, since most designed binders against such sites have stalled in the micromolar range.

Seven targets is a good spread across receptor tyrosine kinases and one alpha-conotoxin, and all of them are cell-surface proteins. The co-crystal covers one case, so the structural accuracy of the rest rests on the model and on binding measurements. Affinity in a tube says nothing about folding in a cell, serum stability or immunogenicity. Register matters because a beta sheet can pair in several frames, and the wrong frame satisfies some hydrogen bonds while leaving others open.

More targets with edge strands would show whether the method generalizes or whether these seven were chosen because they work. Testing the designs as mini-binders or as CAR domains would put them in a format where affinity and specificity are used. The expansion matters because most of the proteome's surface is flat, and flat surfaces were where computational design stopped. Receptor tyrosine kinases are internalizing targets, so a binder that survives trafficking is worth more than one that only binds.
