---
slug: "alphafold-3-predicts-complexes-of-proteins-nucleic-acids-and-small-molecules"
title: "AlphaFold 3 predicts complexes of proteins, nucleic acids and small molecules"
date: "2024-05-09T10:30:00+08:00"
categories: [technology]
description: "Google DeepMind and Isomorphic Labs published AlphaFold 3 in *Nature*, a diffusion-based model that predicts joint structures of proteins, DNA, RNA, ligands, ions and modified residues, with a free research server."
---

AlphaFold 3, developed by Google DeepMind and Isomorphic Labs, predicts the joint structure of complexes that include proteins, nucleic acids, small molecules, ions and modified residues, a step beyond the protein-only focus of earlier versions. The model was described in *Nature* on 8 May 2024.

The architecture replaces the earlier evoformer module with a simpler pairformer and uses a diffusion module to predict raw atom coordinates directly. The change allows the system to handle the broader chemical diversity of molecular complexes rather than only amino-acid chains.

In benchmarks, the model outperformed specialized tools for protein-ligand docking, protein-nucleic-acid prediction and antibody-antigen structure. The developers reported at least a 50 per cent improvement for protein interactions with other molecule types, with some categories doubling accuracy, although the comparisons depend on the chosen datasets and reference structures.

A free AlphaFold Server gives researchers access to most of the model's capabilities for non-commercial research, extending the earlier AlphaFold database of predicted protein structures into interaction prediction. The launch was accompanied by calls for careful validation, since predicted complexes are hypotheses for experimentalists rather than determined structures. The release extends AlphaFold from protein folding to molecular assemblies. Isomorphic Labs, the sister company focused on medicines, is positioned to use the model in commercial programmes.

The server provides access rather than the full training pipeline, which keeps the model reproducible for academic groups while limiting commercial use. Predictions for flexible complexes, rare modifications and dynamic assemblies still require experimental confirmation, and the model does not by itself establish binding affinity or biological function. The practical value will be judged by how well the predictions guide wet-lab experiments and reduce the cost of structure determination.

Adoption will be uneven across fields. Structure-based drug design benefits most directly, because pose prediction for small molecules in a binding pocket is a routine bottleneck, but the accuracy claims rest on benchmarks drawn from the Protein Data Bank, which over-represents well-characterized systems. Metals, covalent modifications, membrane proteins and disordered regions remain harder, and the server's terms restrict commercial use, so industrial groups will need separate licensing before the model becomes a standard tool. Failure modes are worth naming explicitly. The model predicts a single dominant pose, so it can be confidently wrong when a ligand occupies multiple binding modes or when the binding site rearranges on contact.

Cofactor-dependent enzymes, metal clusters and covalent inhibitors sit outside the training distribution in ways that benchmarks understate, and confidence metrics such as predicted alignment error are only loosely calibrated for complexes. Laboratories will learn to treat a predicted pose as a hypothesis to be tested crystallographically rather than as a solved structure. Training data also bias the model towards well-studied protein families, so accuracy on novel folds will lag the headline figures until experimental coverage broadens. Prospective blind tests, in which structures are predicted before the experiment is done, are the strongest evidence and remain scarce for complexes.
