---
slug: "a-neural-network-designs-protein-sequences-that-fold-into-a-given-backbone"
title: "A neural network designs protein sequences that fold into a given backbone"
date: "2022-10-07T12:00:00+08:00"
categories: [science]
description: "ProteinMPNN recovers native sequences at 52 per cent, more than Rosetta manages, and rescues designs that earlier methods had failed."
---

Structure prediction has become a solved problem in the sense that a sequence now yields a backbone. The inverse problem, taking a backbone and producing a sequence that folds into it, has stayed with physics-based scoring functions that search a discrete space slowly. A scoring function evaluated thousands of times per design is a bottleneck that no amount of parallel hardware removes, because the cost sits inside the loop.

ProteinMPNN is a message-passing network that reads backbone geometry and writes a sequence position by position with the rest of the chain in view. On native backbones it recovers 52.4 per cent of the wild-type residues, against 32.9 per cent for Rosetta. A network that reads the whole chain at once can condition a residue on a partner chain, which a position-by-position model cannot do. Position coupling also lets a network design an interface between two different chains, which is what a binder requires.

The gain comes from coupling. Positions are chosen jointly across chains, so a monomer, a cyclic oligomer and a tetrahedral particle can each be designed with the symmetry the assembly requires rather than one chain at a time. Symmetry is the case where coupling pays most, since an oligomer's interface constrains every subunit rather than one of them.

Experimental checks are what separate a scoring function from a design method. The authors solved structures by X-ray crystallography and by cryo-electron microscopy for designs made this way, and the models matched at the resolution those methods provide. A design that fails in a crystal failed on a property the scoring function did not model, and each rescue names one such property. A crystal that diffracts to 2 angstroms is a crystal with a well-ordered core, and a well-ordered core is the part a design controls.

Designs that had failed under Rosetta or under AlphaFold were rescued, the test that matters for a field with a backlog of near misses. Rescue is evidence that the network encodes constraints earlier scoring missed. Rosetta searches a space of rotamers with a physics energy, and a learned model replaces both the search and the energy with a distribution over residues.

Speed changes the practice. A method that proposes many sequences per backbone turns design into a search over candidates a laboratory can screen, and screening capacity becomes the limiting resource. A laboratory that orders a hundred sequences and tests twenty of them needs designs likely to fold, and likelihood is what the network estimates. A design method that reports its own confidence is one a laboratory can triage before synthesis, and synthesis is the expensive step.

One network covering monomers, oligomers, nanoparticles and binders is a general tool, and the code was released with the paper. Generality of that kind is what makes a methods paper change a field's habits. The code runs on a single GPU, which puts design within reach of a group without a cluster, and that is how a method becomes a habit.
