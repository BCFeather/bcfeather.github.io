---
slug: "a-crispr-guided-pore-shuts-down-metabolism-to-stop-phage-infection"
title: "A CRISPR guided pore shuts down metabolism to stop phage infection"
date: "2023-04-27T11:40:00+08:00"
categories: [science]
description: "Csx28, a small membrane protein of the type VI-B2 CRISPR system, assembles into an octameric pore that opens only after Cas13b cuts viral RNA, and the resulting depolarisation slows metabolism enough to block phage replication."
---

Bacteria defend themselves with CRISPR systems, and most of those systems cut DNA or RNA directly. A paper in *Science* describes a defence that cuts RNA only to license a pore, and the pore then shuts the cell down. The arrangement couples sequence recognition to a metabolic arrest. Type VI systems are compact, and their small size makes them easy to move between species. A pore that stays open would kill the cell even without a phage, so gating has to be tight.

Csx28 is a small membrane protein encoded next to Cas13b in type VI-B2 loci. When purified, it assembled into an octamer with a central channel, and an octamer is the geometry that many pore forming toxins adopt. The channel is wide enough to pass ions, which is the property that matters for a membrane potential. Cas13b binds its target with high specificity, so a single mismatch weakens the cut.

The pore alone is not enough, since Cas13b has to cut viral RNA first. Cutting is the specificity check, and the check ensures that the pore opens only when the virus is genuinely present. A pore that opened without the check would damage an uninfected cell. Ion flux through the pore is fast, and speed is what lets the response beat phage replication. ATP levels fall once the membrane potential collapses, and falling ATP stops translation.

Opening the pore depolarised the membrane, and a depolarised membrane cannot run transport or synthesis at full rate. Metabolism slowed, and a slowed cell gives a phage far less material to replicate with. The phage is excluded without being killed directly. Phage replication depends on host ribosomes, and a slowed host supplies fewer of them. Phage DNA still enters the cell, so exclusion happens after entry rather than before it.

Abortive infection of this kind protects the population at the cost of the individual cell. That trade is common among bacterial defences, and it explains why the mechanism can be lethal to the host and still be selected. Neighbouring cells survive because the phage cannot complete its cycle. The pore is small compared with classical toxins, and small pores are harder to resolve structurally. Several phages were tested, and the defence worked against each of them.

Cryo electron microscopy resolved the oligomeric state, and the reconstruction shows a pore lined by residues that mutations implicate in ion flow. Genetic tests matched the structural prediction, and agreement between the two methods is what turns a shape into a mechanism. Other defence islands encode membrane effectors next to nucleases, which suggests the design is widespread.

The result extends the known repertoire of CRISPR associated proteins beyond nucleases. A nuclease that recruits a pore behaves like a sensor with an effector attached, and sensors of that design appear in other defence islands. Engineering such a sensor would give a way to convert a RNA sequence into a fast ionic output.
