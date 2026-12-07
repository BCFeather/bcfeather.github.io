---
slug: "a-generative-model-samples-protein-shapes-a-thousand-times-faster-than-simulation"
title: "A generative model samples protein shapes a thousand times faster than simulation"
date: "2025-07-11T09:55:00+08:00"
categories: [technology]
description: "Trained on more than 200 milliseconds of molecular dynamics plus static structures and measured stabilities, BioEmu generates thousands of independent protein conformations per hour on one GPU and predicts free energies to about one kilocalorie per mole."
---

Structure prediction solved a problem that turned out to be the easy half. A protein in a cell holds an ensemble of structures, and the function depends on the rare conformations a single predicted model omits. The gap between a predicted structure and a functional ensemble is where drug design, allostery and enzyme mechanism all live.

Molecular dynamics samples that ensemble, and the cost is the reason the field has produced so few millisecond trajectories. A millisecond of simulation for one small protein can consume a month of GPU time, and the interesting transitions often take longer. A state visited once per microsecond needs a millisecond of trajectory to be seen a thousand times, and that count is what a free energy requires.

BioEmu, reported in *Science* on 10 July, learns the ensemble instead of computing it. The model was trained on more than 200 milliseconds of aggregate molecular dynamics, on static structures and on experimentally measured stabilities, and it generates thousands of statistically independent structures per hour on a single GPU. Diffusion over protein backbones generates the structures, and the training objective ties their distribution to the Boltzmann weights the simulations imply.

The motions it captures are the ones that matter for function: cryptic pocket formation, local unfolding and domain rearrangement. Each is a transition that a static structure hides and a short simulation may never visit. A cryptic pocket is a cavity that opens transiently, and a ligand that binds it must be designed against a shape a static structure does not contain. A shape that appears for a thousandth of the time is exactly the target a static screen cannot see.

Thermodynamics comes along with the structures. Relative free energies agree with millisecond-scale simulation and with experimental data to about one kilocalorie per mole, which is the accuracy at which a computational result starts to inform a design decision. One kilocalorie per mole is roughly thermal energy at body temperature, the scale at which a population ratio changes by a factor of five.

Jointly modelling ensembles and stabilities is the technical choice that makes the two outputs consistent. A model trained only on structures can produce plausible shapes with wrong populations, and populations are what a binding calculation needs. A model that fits structures and stabilities separately can satisfy both and stay inconsistent, and the joint objective removes that freedom.

Amortization is the economic argument. The expensive simulation and the experiments are paid for once during training, and every subsequent query is cheap, which is the same trade that made structure prediction a service rather than a research project. The limits are the training distribution. A protein family absent from the simulations will be extrapolated, and the model cannot discover a state that no trajectory ever visited. What it can do is make the states that are known cheap to enumerate. The method is a learned surrogate for simulation, and a surrogate is only as good as the trajectories that trained it.
