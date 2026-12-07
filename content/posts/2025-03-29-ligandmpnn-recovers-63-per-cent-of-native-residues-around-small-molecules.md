---
slug: "ligandmpnn-recovers-63-per-cent-of-native-residues-around-small-molecules"
title: "LigandMPNN recovers 63 per cent of native residues around small molecules"
date: "2025-03-29T11:25:00+08:00"
categories: [science]
description: "A sequence design network that models non-protein atoms raises native residue recovery to 63.3 per cent around small molecules, 77.5 per cent around metals and 50.5 per cent around nucleotides, well above Rosetta and ProteinMPNN."
---

Designing a protein that binds a small molecule requires deciding what the side chains near that molecule should be, and the answer depends on the shape and chemistry of an object that is not made of amino acids. Sequence design networks learned from protein structures alone, so they had no representation for the ligand at the centre of the problem. The omission is not cosmetic: a binding pocket is defined by the chemistry of the thing being bound, and a network that sees only the backbone has to guess at the reason for its own geometry.

LigandMPNN, reported in *Nature Methods* on 28 March, adds that representation. The network takes a backbone and the non-protein components of the system, including small molecules, nucleotides and metals, and predicts a sequence together with side-chain conformations, which allows the binding interactions to be inspected rather than assumed. Predicting the side chain as well as the sequence means a design can be rejected before it is synthesised, on the grounds that a hydrogen bond it needs does not form.

Recovery of native residues is the benchmark. For residues that contact small molecules the model reaches 63.3 per cent, against 50.4 for Rosetta and 50.5 for ProteinMPNN. For nucleotides it reaches 50.5 against 35.2 and 34.0, and for metals 77.5 against 36.0 and 40.6. Recovery is scored only on residues that contact the non-protein component, so the comparisons isolate the part of the problem that the older methods could not represent.

The metal result is the largest gap and the easiest to explain. A metal ion is a point charge with a preferred coordination geometry, and a model that cannot see it has no reason to place a histidine or a cysteine where the geometry demands one. Once the ion is an input, the chemistry becomes learnable. The same logic applies to nucleotides, where the phosphate backbone and the base edges present a pattern that a protein-only model has no incentive to reproduce.

Experimental validation goes beyond recovery. More than a hundred designed small-molecule and DNA-binding proteins were tested, four crystal structures confirmed the predicted folds, and redesign of existing Rosetta designs raised binding affinity by as much as a hundredfold. The redesign result is the more persuasive of the two, because it starts from a protein that already binds and improves it, which is the operation a protein engineer performs most often.

The caveats concern what recovery measures. Matching a native sequence is a proxy for fitness, and a protein that binds its ligand differently can score poorly while working well. The validated designs also concentrate on binders rather than on enzymes, where catalysis depends on the precise positioning of residues across a reaction coordinate. Extending the method from binding to catalysis would require the ligand to be modelled in several states along the path, and that is a harder conditioning problem than a single bound pose.

For practical design the tool closes a gap that had been filled by hand. A chemist with a lead compound can now ask for a protein that holds it, and the answer comes with side chains placed, which is the starting point for a sensor, a separation reagent or an enzyme that acts on that molecule. The designs also give experimentalists a way to test a binding hypothesis quickly, since a synthesised protein that binds is evidence about the pose that a structure would take months to provide.
