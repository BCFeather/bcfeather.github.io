---
slug: "a-differentiable-general-circulation-model-holds-weather-and-climate-skill-for-decades"
title: "A differentiable general circulation model holds weather and climate skill for decades"
date: "2024-07-22T09:03:00+08:00"
categories: [science]
description: "Coupling a differentiable solver for atmospheric dynamics to learned physics gives forecasts as good as the best models at a fraction of the computing cost."
---

Weather forecasts and climate projections come from the same kind of machine. A general circulation model solves the equations of motion on a grid and represents clouds, radiation and turbulence with approximations tuned by hand. The approximations are where most of the uncertainty lives, and they are expensive to improve. Cloud formation happens at the scale of kilometres and a grid cell is a hundred kilometres wide, so the model has to guess.

Kochkov and colleagues replaced the tuning with learning while keeping the physics. Their model, described in *Nature* on 22 July, couples a differentiable solver for large-scale dynamics to neural networks that handle the small-scale processes. Gradients flow through the whole system, so the learned parts are trained against the forecast rather than against a proxy. The learned component is trained inside the solver, so its errors are corrected by the dynamics it is coupled to.

The results cover three tasks that are usually treated separately. Deterministic weather forecasts match the best machine-learning models and the best physics-based ones. Ensemble forecasts, which need a spread of plausible outcomes, improve on earlier learned models. Climate simulations run for decades without drifting into an unphysical state. Ensembles are what a forecast centre sells, because a single deterministic run cannot express the chance of rain.

Stability over decades is the part that matters for climate. A pure machine-learning model trained on reanalysis data reproduces the years it saw and loses coherence when pushed beyond them. The solver supplies the conservation laws that keep a long run on the rails, and the network only has to correct what the grid cannot resolve. The test is whether a run of a thousand days stays inside the range the training data covered, which most learned models fail.

At 140 kilometre resolution the model produces tropical cyclones with realistic frequency and tracks. That is a phenomenon nobody programmed in. It emerges from the combination of resolved dynamics and learned sub-grid behaviour, which is the kind of evidence that a learned component is doing physics rather than curve fitting. A tropical cyclone is a test of whether the model can keep a small intense structure coherent for days.

Computational saving is described as orders of magnitude against conventional models at comparable skill. That claim is what makes the approach interesting to forecasting centres, where a run that takes hours sets the schedule for everything else. A cheaper model can be run more often, at higher resolution or in larger ensembles. A run that takes an hour instead of a day allows an ensemble of fifty members where ten were feasible.

The authors are explicit about the boundary. The model does not extrapolate to a substantially different climate, so it cannot project a world with twice the carbon dioxide it was trained on. Within the range it knows, it is a general circulation model with a learned atmosphere. The boundary is a limitation of the training data rather than of the architecture, and the authors say so.
