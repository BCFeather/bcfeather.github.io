---
slug: "a-graph-network-builds-cryo-em-models-as-well-as-a-trained-human"
title: "A graph network builds cryo-EM models as well as a trained human"
date: "2024-02-26T09:03:00+08:00"
categories: [technology]
description: "ModelAngelo combines a cryo-EM density map with sequence and structure information in one graph neural network, producing atomic models of human quality and identifying proteins whose sequences were unknown."
---

A cryo-EM map is a cloud of density at three or four angstroms, and turning it into an atomic model is a craft. A specialist opens the map in a graphics program, threads the sequence through the density, fixes the geometry, and repeats the process for every chain in the complex. A large structure can absorb months of a postdoc's time. The craft is taught by apprenticeship, and the number of people who can do it well limits how many structures a field can produce.

ModelAngelo, reported in *Nature* on 26 February, automates the craft. The network takes the density map, the protein sequence and known structures, and represents all three in a single graph, so that map features, sequence positions and structural neighbours can inform one another. The output is an atomic model with coordinates for each residue. Representing three sources of evidence in one graph lets the sequence resolve a density that is ambiguous on its own.

For proteins the model is comparable in quality to models built by human experts, judged by the standard measures of fit and geometry. For nucleotides it builds backbones with similar accuracy, which matters because RNA is where automated tools have been weakest and where cryo-EM is increasingly applied. Nucleotides are harder because their density is thinner and their conformations more varied than a protein backbone.

Protein identification is the result that goes beyond automation. When the sequence in a map is unknown, the network's per-residue amino acid probabilities can be used to search a hidden Markov model database, and in that search it outperformed human experts. A map of an uncharacterized complex can now name its own components. A hidden Markov model search compares a probability profile with a database of families, and a better profile finds a relative that a single sequence misses.

The economics of structural biology are what the tool changes. A laboratory that can build a model in an afternoon takes on projects that were too labour-intensive to attempt, and a consortium can process a thousand maps instead of a hundred. The bottleneck moves from model building to sample preparation, where it has always belonged. Sample preparation stays rate-limiting, and a tool that removes the modelling step moves the bottleneck to the bench where it belongs.

Subjectivity is the quieter gain. Two experts building the same map disagree about the flexible loops, and the disagreement enters the literature as two models. A deterministic tool produces one model and an error estimate, and a reader can see where the density is weak. A per-residue error estimate is what a depositor needs, and most deposited models carry a single global figure instead.

The method is trained on what has been deposited, which is a bias worth naming. Well-ordered, well-behaved complexes dominate the training data, and a membrane protein in a lipid nanodisc is not well represented. The paper reports its failures, and the failures sit where the training set is thin.
