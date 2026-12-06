---
slug: "a-graph-network-predicts-when-a-mineral-melts"
title: "A graph network predicts when a mineral melts"
date: "2022-08-31T16:40:00+08:00"
categories: [science]
description: "A machine-learning model trained on a modest set of measurements predicts melting temperatures for minerals that have never been melted in a laboratory."
---

Melting temperature is a basic property of a mineral, and measuring it at high pressure is slow and often impossible. The new model learns the relation from a set of known values and predicts the rest from the structure alone. Prediction is useful where the experiment cannot be done.

A crystal is represented as a graph of atoms and bonds, the natural description as a graph of atoms and bonds, which is the natural description for a material whose properties depend on connectivity. A graph network can learn from a small dataset because it builds in the symmetry that a crystal has. Building in symmetry is what makes a small dataset enough.

Training uses measured melting points, and the test set is held out, and test on a held-out set, and the error is small enough to be useful for the minerals that matter in the mantle. They also test on compositions from outside the training range and report how the error grows. A model that reports where it fails is a model that a user can trust.

Predictions agree with of high-pressure experiments that were published after the model was trained, which is a stronger test than a held-out split. A prospective test is the one that matters and the authors were able to run it. Not every machine-learning paper in materials can claim one. A prospective test is the one that a materials model has to pass, and the authors were able to run it with experiments published after training.

An uncertainty estimate comes with each prediction, for each prediction, and the authors show that the measure correlates with the actual error. An uncertainty that is calibrated is what allows a user to decide whether to trust a number. A prediction without an error bar is difficult to use in a phase diagram.

The boundary between the mantle and the core is the geological target, between the mantle and the core, where the melting of silicates and iron alloys sets the temperature. The authors compute the melting curve of a candidate mineral and compare with seismic observations. A comparison with an independent observation is how a prediction becomes evidence.

Ambient-pressure measurements dominate the training set, by measurements at ambient pressure, and the model extrapolates to the pressures of the deep Earth with an error that grows. The authors describe a way to weight the data by pressure and they test it. A weighted model is a small improvement and it is the honest one. A model of this kind does not replace an experiment and it tells an experimentalist which measurements would be most informative. The authors rank the minerals whose melting points are least certain and they propose a campaign. A ranked list of experiments is a practical output for a modelling paper. A weighted fit is a small improvement on an unweighted one and it is the honest way to handle data that cluster at one pressure.
