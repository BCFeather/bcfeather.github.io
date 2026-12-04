---
slug: "free-atom-diffusion-designs-active-enzymes-in-96-construct-campaigns"
title: "Free-atom diffusion designs active enzymes in 96-construct campaigns"
date: "2026-11-26T18:40:00+08:00"
categories: [science]
description: "RFdiffusion3 places free atoms to satisfy active-site constraints and returns active designed enzymes from zero-shot campaigns, the authors describe in *Science*."
---

For protein designers, function is a geometry problem: catalysis happens because a handful of atoms sit in exactly the right places, and a design method that cannot place free atoms precisely can generate folds without generating chemistry. Earlier diffusion tools worked at the residue level and struggled with the atomic constraint sets that real active sites demand, from metal coordination to modified residues.

RFdiffusion3, described in *Science* on 26 November, diffuses the atoms themselves. The third generation of the RFdiffusion family uses free-atom diffusion to satisfy complex sets of atomic constraints, and across challenges from enzyme design to RNA structure it is faster and more accurate than the previous methods, by the authors' benchmarks.

Ninety-six designs per campaign, run zero-shot, and active catalysts from both. One campaign built de novo phosphotriesterases around a demanding active site: a carbamylated lysine coordinating two metal ions, a modified residue earlier tools could not place. The other built zinc proteases specific for transthyretin, the protein whose misfolding causes amyloid disease. Zero-shot means no experimental feedback loop tuned the designs between the model and the bench.

Why free atoms matter is the carbamylated lysine. A residue-level model knows the twenty standard amino acids; a carbamate group on a lysine side chain, holding two metals in geometry, is outside that alphabet, and satisfying it requires the model to reason about atoms and bonds instead of residue identities. The same freedom extends to RNA, where the backbone and base geometry carry constraints a protein-shaped vocabulary cannot express.

The campaigns are small. The zero-shot success matters more than the raw count, and the paper's claim is accuracy and speed across constraint types; how the method scales to harder chemistry, tighter active sites and multi-step catalysis is the open engineering. Designed enzymes are also laboratory catalysts first, and the distance to industrial or therapeutic use is measured in stability, expression and turnover, none of which a diffusion model guarantees.

Because the constraints are atomic, the design space now includes the modified residues and cofactor geometries that natural enzymes use and designers mostly skipped. The transthyretin protease is the therapeutic hint, a designed enzyme aimed at a disease protein, and the phosphotriesterase is the chemistry proof. The alphabet of design has grown from residues to atoms, and the campaigns show the alphabet works.