---
slug: "a-vector-field-model-predicts-where-a-cell-will-go-next"
title: "A vector field model predicts where a cell will go next"
date: "2022-02-27T19:05:00+08:00"
categories: [science]
description: "An analytical framework turns single-cell RNA velocity into a continuous vector field that predicts cell fate, extracts the regulatory logic behind it and identifies the perturbations that would reprogram a cell."
---

Single-cell sequencing measures the state of each cell, and a cluster of cells is a snapshot of a population rather than a trajectory. RNA velocity adds a time derivative by comparing spliced and unspliced transcripts, which tells whether a gene is being turned on or off at the moment of capture. Turning velocities into a prediction of where a cell will be in a day requires a model, and the models that existed were local. A derivative needs a scale, and the scale is what the labelling experiment supplies.

A framework called dynamo infers absolute velocities by combining metabolic labelling with the splicing kinetics, which fixes a scale that velocity alone leaves free. The velocities are then assembled into a continuous vector field over the transcriptional state space, and the field can be integrated to follow a cell forward or backward in time. A trajectory becomes a curve in that field and not a line drawn between clusters. A field that can be integrated gives an arrival time as well as a direction, and the arrival time is what an experiment can check.

Regulation follows from the field. Differential geometry applied to the field identifies the genes whose expression changes most steeply in the direction of motion, and those genes are the ones that a regulator would target. The output is a ranked list per transition, which is a testable hypothesis, and the authors validate several entries against perturbation data from the same system. A gene that rises steeply along the direction of motion is a driver by definition, and a gene that rises against it is a marker of a state that is being left.

Reprogramming paths are the most distinctive output. Given a starting state and a target, the model computes the sequence of gene expression changes that would carry a cell from one to the other with the least deviation from the observed dynamics. That is a route to a protocol, and the authors test one in a differentiation system where the outcome can be scored. A path that never leaves the region of state space that the data cover is a path that a cell can plausibly follow.

Its assumptions set the limits. The method assumes that the field is smooth and that the population samples the states along the path, and a rare intermediate state that was never captured cannot be predicted. The labelling step adds cost and complexity, and the kinetics of splicing differ between genes, so the absolute velocities carry systematic error.

The software is released as an open package with tutorials, which is how a method becomes a field standard. The value of a framework like this is cumulative: each dataset analysed with it adds to a common representation, and the representation is what makes results comparable across laboratories. Comparability is the practical gain, because two laboratories that use the same field can compare trajectories that were measured years apart.

