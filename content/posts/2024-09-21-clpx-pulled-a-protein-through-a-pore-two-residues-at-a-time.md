---
slug: "clpx-pulled-a-protein-through-a-pore-two-residues-at-a-time"
title: "ClpX pulled a protein through a pore two residues at a time"
date: "2024-09-21T09:50:00+08:00"
categories: [science]
description: "Reading intact protein strands on a nanopore array resolved single amino acids, mapped phosphorylation and allowed the same molecule to be read several times."
---

Protein sequencing has been the missing half of the omics programme. DNA sequencers read a molecule by synthesising a complement, and proteins have no such chemistry, so mass spectrometry has carried the field with a throughput and a dynamic range that leave many proteoforms invisible. Reading a protein directly, one residue at a time, would change what can be measured. Mass spectrometry measures peptides, and a peptide is a fragment: the information about which isoform it came from is lost in the digest.

A paper in *Nature* on 11 September reports long-range single-molecule reading of intact protein strands on a commercial nanopore array. The motor is ClpX, an unfoldase that pulls a substrate through the pore in discrete steps, and the ionic current through a CsgG pore records each step. Stepping turned out to be two residues at a time, a mechanism established here from single-molecule data rather than inferred from bulk kinetics. Motor proteins had been used to thread nucleic acids through pores for years, and applying an unfoldase to a folded protein is the step that made the current record interpretable.

Two-residue steps still resolve single amino acids on synthetic strands hundreds of residues long, which allowed the authors to sequence combinations of single substitutions and to map phosphorylation. Rereading the same molecule several times improved classification, and the repeated passes turn a noisy single reading into a consensus, the trick that made DNA nanopore sequencing work. Phosphorylation is the modification that signalling biology cares most about, and reading it on an intact strand means the site and the isoform are known together.

A biophysical model predicts the raw signal from residue volume and charge, which matters because the alternative is training a classifier on labelled examples of molecules that may not appear in the training set. Prediction from first principles is what lets an unfamiliar protein be read rather than matched against a library. Charge and volume are crude descriptors, and the model's accuracy on unfamiliar sequences is the measure of whether they are enough.

Folded domains were read end to end after unfolding, which is the harder case and the one that matters for real proteoforms, since a native protein arrives folded and modified. Throughput remains far below what a proteomics experiment needs, and the demonstration is proof of concept at the level of individual molecules and designed strands. Full-length reading also removes the assembly step that turns short reads into a protein, which is where proteomic inference usually goes wrong.

The direction is familiar from DNA. A slow, low-throughput readout that resolves everything becomes useful once the chemistry and the base-calling improve, and the decade between the first nanopore read and a sequencer on a benchtop is the precedent. Protein sequencing has a harder chemistry problem on the same trajectory. A commercial pore array is the detail that makes the result practical, since a method that needs a bespoke instrument stays in the laboratory that built it.
