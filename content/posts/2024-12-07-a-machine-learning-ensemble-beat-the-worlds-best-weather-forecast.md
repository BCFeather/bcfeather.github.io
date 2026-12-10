---
slug: "a-machine-learning-ensemble-beat-the-worlds-best-weather-forecast"
title: "A machine learning ensemble beat the world's best weather forecast"
date: "2024-12-07T10:30:00+08:00"
categories: [technology]
description: "GenCast produced 15-day global ensembles in eight minutes and outperformed the European centre's operational ensemble on 97.2 per cent of 1,320 targets."
---

A weather forecast is useful only if it comes with a range. Aviation, agriculture and grid operators act on probabilities, so the operational product is an ensemble: dozens of simulations from slightly different initial states, each a plausible future, and the spread between them is the uncertainty. Deterministic models optimize a mean, and a mean of possible futures is a forecast nobody would act on, since it describes weather that will not happen.

Numerical weather prediction produces those ensembles by running a physics model many times, which costs a supercomputer and hours. Machine learning models have beaten single deterministic simulations for a few years, and they have not produced a competitive ensemble, because a deterministic model trained to minimize error converges on the average of the futures it should be sampling. Diffusion training is what makes the samples diverse, because the model learns the distribution of outcomes rather than a single best guess.

GenCast, reported in *Nature* on 4 December, is a diffusion model trained on decades of reanalysis data that generates an ensemble of 15-day global forecasts at 12-hour steps and a quarter-degree grid, for more than 80 surface and atmospheric variables, in eight minutes. The output is a set of samples rather than a single field. The comparison used the same initial conditions for both systems, which is the only fair way to compare a model against a physics ensemble.

Against ENS, the European Centre for Medium-Range Weather Forecasts ensemble, it had greater skill on 97.2 per cent of 1,320 evaluated targets. It also did better on extreme weather, on tropical cyclone tracks and on wind power production, which are the three applications where a probabilistic forecast earns its keep. Tropical cyclone tracks are where a spread of plausible paths is worth more than a precise single track, since evacuation decisions depend on the range.

Speed is the second result. A forecast that takes eight minutes instead of hours can be run many times a day, and an ensemble that can be regenerated on demand changes how a warning is issued: the question becomes which forecast to use rather than whether one is available. Wind power forecasting is a commercial application, and an eight-minute ensemble can be nested inside a trading window that a physics ensemble misses. The energy cost of a trained model at inference is a fraction of a supercomputer run, which is the argument that meteorological services find most persuasive.

The dependency is the risk. A model trained on reanalysis inherits the biases of the reanalysis and of the physics model that produced it, and it has no way to represent a process that the training period never contained, such as a climate outside the historical range. Hybrid systems, in which a physics model supplies the boundary conditions, are the direction the field is taking. Calibration can be checked by asking how often the observed value falls inside the predicted interval, and that test is now standard for ensemble systems.

Operational adoption also needs calibration, and a model that is sharp and overconfident is worse than one that is blunt. The verification in the paper covers that, and the meteorological services will want their own before switching a public warning system to a neural network.
