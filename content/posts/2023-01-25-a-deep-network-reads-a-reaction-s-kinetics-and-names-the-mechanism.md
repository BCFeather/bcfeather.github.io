---
slug: "a-deep-network-reads-a-reaction-s-kinetics-and-names-the-mechanism"
title: "A deep network reads a reaction's kinetics and names the mechanism"
date: "2023-01-25T10:40:00+08:00"
categories: [science]
description: "A model trained on ordinary kinetic traces classified reaction mechanisms without further input, sidestepping the approximations that rate law derivations force on chemists."
---

Catalytic reaction mechanisms are usually worked out from kinetics, and kinetics is read through approximations that break on anything more complicated than a few steps. A paper in *Nature* replaces the algebra with a network. Classification is a hypothesis about a mechanism, and a hypothesis is what an experimentalist tests next. A mechanism class is a coarse label, and coarse labels are what a first pass can defend. Real traces carry noise and instrument drift, and robustness to noise is the test that matters. Kinetic analysis has been a specialist skill, and a model that automates it lowers the barrier. Initial rates are the easiest measurement and the least informative, and a model that works on full traces buys information for free.

Ordinary kinetic data were used as input, and ordinary means the traces an experimentalist already collects. Chemists read a trace by its shape, and a network learns shape directly. The model was applied to published data, and retrospective application checks whether the method survives real experiments. Photocatalysis and electrocatalysis add steps that a thermal model may not cover, and scope is part of the honest claim. A rate law derived by hand is a model of a model, and the double abstraction is where errors accumulate.

The model assigned a mechanism class with no additional user input, and a classification is the step before a mechanism is proved. A rate law is a summary of a network, and a summary loses the steps that produced it. Ligand effects change the rate law, and a classifier that handles them has to see them in training. Rate data are often published as tables, and a model that reads tables can harvest the archive. Crossover experiments distinguish pathways, and their kinetic signature is exactly the sort of pattern a network can learn.

Rate law derivation demands a steady state assumption and a set of approximations, and each approximation is a place where a human introduces error. Catalyst design depends on knowing which step limits the rate, and a limiting step is a mechanism detail. Mechanistic proposals in the literature are diverse, and diversity in the training set is what makes the classifier general. Catalyst loading and temperature enter the trace, and a classifier that ignores them is fragile.

Visual kinetic methods made the analysis friendlier, and friendliness is not the same as correctness. Greener processes need less solvent and lower temperature, and both come from understanding the energy profile. A prediction is a starting point for an experiment, and the experiment remains the arbiter. Reporting a mechanism class alongside a trace is a small change to a supplementary table, and small changes travel fast.

A trained model can handle networks with many steps, and scale is exactly what the analytic approach lacks. Training data came from simulated networks with known mechanisms, and simulation is how a supervised label is produced honestly. Statistical confidence on a classification is the piece a reaction optimisation would need, and the paper supplies it. Mechanistic ambiguity slows optimisation, and anything that shortens the argument helps.

Classification is a hypothesis about a mechanism, and a hypothesis is what an experimentalist tests next.
