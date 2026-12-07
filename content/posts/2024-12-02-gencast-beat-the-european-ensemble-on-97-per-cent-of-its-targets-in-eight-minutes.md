---
slug: "gencast-beat-the-european-ensemble-on-97-per-cent-of-its-targets-in-eight-minutes"
title: "GenCast beat the European ensemble on 97 per cent of its targets in eight minutes"
date: "2024-12-02T09:00:00+08:00"
categories: [technology]
description: "A diffusion model trained on reanalysis data produces 15-day global ensembles at 0.25 degrees in eight minutes and outperforms the ECMWF ensemble on 97.2 per cent of 1,320 targets."
---

A forecast is a distribution and a deterministic prediction is one draw from it. Numerical ensembles sample that distribution by running a physics model many times from slightly different initial states, which is accurate, and which costs a supercomputer and hours of wall clock for every cycle. A deterministic model answers a question about the most likely state and leaves the probability of a storm unanswered.

GenCast took the other route, with results published in *Nature* on 4 December. It is a diffusion model trained on decades of reanalysis data, and it generates a stochastic ensemble of 15-day global forecasts at 12-hour steps and 0.25 degree latitude and longitude resolution, covering more than 80 surface and atmospheric variables, in eight minutes. Diffusion is what makes an ensemble: each member starts from different noise, so the spread reflects what the training data contained.

Skill was measured against the operational ensemble of the European Centre for Medium-Range Weather Forecasts, which is the best medium-range ensemble in the world. GenCast was better on 97.2 per cent of 1,320 verification targets, which is a margin that covers almost every variable, lead time and region the authors tested. A margin of 97 per cent across 1,320 targets is not a headline selected from a table, it is a near sweep of the verification set.

The cases that matter for decisions were better too. Extreme weather, tropical cyclone tracks and wind power production were predicted more accurately than by the physics ensemble, and those three are where a probabilistic forecast is used rather than admired. Tropical cyclone tracks are the hardest case for a global model, because a storm is small, fast and steered by features the model must resolve. Wind power forecasting is where an ensemble is worth money, because the operator needs the distribution of wind at a site rather than its mean.

Diffusion is the mechanism that makes an ensemble rather than an average. The model learns to reverse a noising process, and each sample starts from different noise, so the spread of the ensemble reflects the uncertainty the training data contained rather than an arbitrary perturbation. A physics ensemble perturbs its initial conditions and its model physics, and a learned ensemble learns both sources of spread from the data.

Cost changes what can be done with a forecast. Eight minutes on one accelerator allows a large ensemble to be regenerated whenever new observations arrive, and it allows a hundred members where an operational centre can afford fifty. Eight minutes on one accelerator also means a forecast can be rerun when a satellite delivers a new pass, which a supercomputer schedule rarely allows. The operational question is whether a weather service can trust a model it cannot interrogate physically, and that is a governance question as much as a scientific one.

The limitation is inherited from the training data and from the framing. Reanalysis is a physics model's reconstruction of the past, so a model trained on it learns that model's biases, and the evaluation is against an ensemble that shares the same observational base. Reanalysis is a physics model's reconstruction, so a learned model inherits the biases of the system that produced its training data. The evaluation is against the ensemble that shares those observations, which makes the comparison fair and narrows the claim.
