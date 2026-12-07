---
slug: "rosettafold-all-atom-models-proteins-around-small-molecules"
title: "RoseTTAFold All-Atom models proteins around small molecules"
date: "2024-03-07T09:00:00+08:00"
categories: [technology]
description: "An extension of a protein structure network represents amino acids and DNA bases as residues and everything else atom by atom, and a diffusion version designed binders against digoxigenin, heme and bilin that crystallography confirmed."
---

Structure prediction changed biology twice in five years, first by solving a single chain and then by solving complexes of chains. Both successes stopped at the edge of the protein, since a small molecule, a metal ion or a covalent modification had no representation in the model. Most of the interesting chemistry in a cell happens at exactly that edge. A drug bound to its target and a metal at the centre of an enzyme are the parts of a structure that a medicinal chemist actually reads.

RoseTTAFold All-Atom, reported in *Science* on 7 March, closes the gap by mixing two representations. Amino acids and DNA bases keep a residue-level description, which is compact and well understood, while ligands, metals and modified groups are described atom by atom. A single network then reasons over both, given the sequences and the chemical structures. The residue representation is cheap and the atomic one is expensive, and spending the expense only where chemistry happens is the design trick.

Its training signal is the set of structures that contain such chemistry, and the benchmark is whether the model places a ligand in the pocket it occupies in reality. A wrong pose is obvious to a crystallographer and invisible to a sequence-only model, which is why the test is a hard one. Placement is scored against deposited coordinates, and a pose that is close but flipped counts as wrong.

Design is the second half of the paper. RFdiffusion All-Atom starts from a cloud of amino acid residues around a target molecule and denoises it into a protein that could hold the molecule. The authors built binders for digoxigenin, a cardiac drug, for heme, a cofactor, and for bilin, a light-harvesting pigment, and validated them by crystallography and by binding measurements. Denoising starts from noise around a fixed ligand, so the ligand cannot move and the protein has to accommodate it.

Success on three chemically different targets is the evidence that the method generalises beyond the shape of a pocket. Digoxigenin is a small rigid molecule, heme is flat and charged at its centre, and bilin is flexible and light-sensitive, so a procedure that worked for all three is not tuned to one. Binding was measured by surface plasmon resonance and by titration, and the affinities landed in the micromolar to nanomolar range.

A laboratory can then propose a binder for a molecule it cares about without immunising an animal. An antibody takes months and a llama, and a designed protein takes a week of computation and a week of expression. The designed molecules are also smaller, which matters for tissue penetration and for manufacturing cost.

Limits are the ones any learned model carries. A ligand that adopts several conformations in solution may be modelled in one, and a metal site with unusual geometry may fall outside the training distribution. The authors report their failures, and the failures cluster where the chemistry is rare. A covalent inhibitor that attaches to a cysteine is modelled with the bond in place, which a protein-only model could not represent at all.
