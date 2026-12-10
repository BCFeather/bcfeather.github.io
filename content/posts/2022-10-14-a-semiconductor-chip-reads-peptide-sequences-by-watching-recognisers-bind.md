---
slug: "a-semiconductor-chip-reads-peptide-sequences-by-watching-recognisers-bind"
title: "A semiconductor chip reads peptide sequences by watching recognizers bind"
date: "2022-10-14T18:03:00+08:00"
categories: [technology]
description: "Dye-labelled recognizers and aminopeptidases expose one residue at a time on a chip, and the kinetics distinguish substitutions and modifications."
---

DNA sequencing became cheap when a chemistry was found that reports one base at a time in a form a camera can read. Protein sequencing has lacked the equivalent, since twenty residues share no comparable chemistry and no amplification step exists. A proteome has no PCR, so a method that reads one molecule at a time must be fast enough to count, and counting is where the cost lives. A camera imaging a field in parallel is the architecture DNA sequencers settled on.

A reported method walks a peptide from its N-terminus. Aminopeptidases remove one residue at a time, while a mixture of dye-labelled recognizers binds the exposed end and reports which amino acid it is. A recognizer that binds briefly and leaves gives a kinetic signature, and a signature is more informative than a single bright spot. An aminopeptidase that stalls gives a long dwell at one residue, and a long dwell is a signature a mixture can distinguish.

Identity comes from kinetics as much as from colour. Fluorescence intensity, lifetime and the rate at which a recognizer binds and leaves together separate residues that share a label, and the combination resolves single substitutions. A substitution changing one residue changes the lifetime of the bound complex by an amount the camera resolves, and that resolution is the assay's sensitivity.

An integrated semiconductor device carries the measurement, the part that makes the approach scalable. A chip imaging many molecules at once turns a demonstration into a platform with a cost curve like the one DNA sequencing followed. A chip also brings optics and electronics together, which removes the alignment a microscope-based version would need per field.

Post-translational modifications are read as a change in the kinetic signature, so a phosphorylated residue is distinguished from the unmodified one without a separate assay. That capability is what proteomics has wanted and what mass spectrometry delivers at the cost of a digest. A modification that adds charge changes the binding rate, and one that adds bulk changes the lifetime, so the two read out differently. A modification that changes the charge also changes how the peptide threads through the pore, and threading is a step the device must tolerate.

Reading a peptide is not reading a proteome. A native protein must be denatured and threaded through the device, and the errors a single pass makes have to be corrected by covering the same molecule twice. A denatured chain is a chain without its fold, so the method reads sequence and loses the conformation a folded protein would report. A native proteome also carries a density a chip must handle, since a lysate holds thousands of species at once.

Principles rather than a product are what the paper demonstrates. Kinetic discrimination, a consumable chemistry and a semiconductor readout are the three pieces a sequencer needs, and the authors show each of them working. A chemistry consuming one recognizer per residue is a chemistry with a consumable cost, and that cost is what a sequencing market would price.
