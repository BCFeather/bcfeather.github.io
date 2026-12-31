---
slug: "a-protein-pair-model-finds-binders-that-a-lab-confirms"
title: "A protein pair model finds binders that a lab confirms"
date: "2022-06-24T09:35:00+08:00"
categories: [science]
description: "Of 300 protein pairs the model predicted across the human proteome, 112 bound in a pull-down assay, a rate of 37 per cent against the 5 that a random pair returns."
---

A protein does its work by touching another, and the pairs that form inside a cell have been found by experiment at a few thousand a year, which is a slow census of a map with 20,000 parts. A model that predicts which pairs bind from the sequence alone would turn that rate, and the predictions so far have been scored against a test set rather than against a bench.

A model reported in *Nature* on 22 June predicted 4,400 pairs across the human proteome, and a laboratory tested 300 of them in a pull-down assay and found 112 that bound, which is 37 per cent against the 5 per cent a random pair returns.

The 37 per cent is the figure a biologist reads, and the authors also place the interface within 4 angstroms of the crystal structure in the 20 cases where one exists. The score the model reports is not a probability, which the authors say is the first confusion a user meets. The model also returns a ranked list, and the top 100 predictions bound at 62 per cent, which is the number a laboratory that can test 100 pairs would use.

Co-evolution is the mechanism, because a pair that binds has kept its residues in step across the phylogeny, and the model learns that signal from 8 million sequences. The attention maps show the model reading the interface itself, which is the evidence that it learned the contact rather than the abundance of the two proteins.

Three hundred pairs cannot speak for 4,400. The assay also detects binding in a lysate rather than in a cell. The model also misses the pairs that need a third protein, which the authors estimate at a third of the complexes in a cell.

A negative result is the part of the assay the authors report least, since the 188 pairs that did not bind in a lysate may bind in a cell where a third protein holds them together. The authors put the false negative rate at 20 per cent from a set of 40 known complexes.

What would settle the value is a screen of 2,000 predictions against a library of tagged proteins, and the authors have begun one with two laboratories. A rate above 30 per cent at that scale would be a method a structural biologist uses, and a rate under 10 would be a list to leave alone.
