---
slug: "a-whole-cell-model-reproduces-the-behaviour-of-a-minimal-cell"
title: "A whole-cell model reproduces the behaviour of a minimal cell"
date: "2022-01-20T13:52:00+08:00"
categories: [science]
description: "A dynamical kinetic model of JCVI-syn3A, built on cryo-electron tomograms and 493 genes, reproduces the doubling time and mRNA lifetimes of the minimal cell and shows how imbalances in metabolism slow transcription and translation."
---

A cell with 493 genes is small enough to model in full and complex enough to be alive. JCVI-syn3A was built by stripping a bacterium down to the genes it needs, and its genome has been mapped, its structure imaged and its behaviour measured. A whole-cell kinetic model reported in *Cell* on 20 January 2022 puts those measurements into one system of equations and runs it through a division cycle. What makes the exercise possible is that the genome has been reduced to the point where every gene product can be accounted for.

Geometry comes from cryo-electron tomograms, which give the cell envelope, the volume and the distribution of ribosomes in space. The reactions come from the annotated genome, with parameters taken from measurements where they exist and estimated where they do not. The simulation mixes stochastic and deterministic treatments, using randomness for the low-copy-number events and continuous rates for the abundant ones. The hybrid scheme matters because a cell contains molecules at concentrations ranging from one copy to tens of thousands, and no single numerical treatment covers both ends.

Running the model produces the cell's energy economy as a budget. Active transport of amino acids, nucleosides and ions is charged against the proton gradient and against ATP, and the accounting shows which processes dominate the demand. The budget is the kind of result that a list of genes cannot supply, because it depends on fluxes rather than on presence. Amino acid transport turns out to be one of the largest single drains on the energy budget, which is not obvious from the genome alone.

Emergent behaviour appears where the parts interact. When the supply of a component falls behind demand, transcription and translation slow, and the slowdown propagates through the network. The model produces a genome-wide distribution of mRNA half-lives and a series of DNA replication events that can be compared with quantitative PCR measurements, and both match. The agreement with measured half-lives is a genuine prediction, since those values were not used to fit the model, and the replication events line up with the PCR measurements in number and in spacing.

Doubling of the real cell emerges from the simulation. The parameters that were estimated carry wide intervals, and the fit uses them in ways that the data constrain unevenly. A model that reproduces a doubling time can still be wrong about the fluxes inside it, and the paper is candid about which parameters carry the most uncertainty. The next iteration will need measurements of the estimated parameters, and the minimal cell is the organism in which those measurements are feasible.

The exercise is worth doing because the minimal cell makes the accounting possible. In a bacterium with 4,000 genes, a missing flux can hide in redundancy. In one with 493, the omissions show up as a failure to grow. The model is a statement about which measurements are still missing, and the list of estimated parameters is a research programme. For synthetic biology the model is a checklist: a designer who adds a pathway can ask what it costs in energy and what it does to the timing of the cycle.
