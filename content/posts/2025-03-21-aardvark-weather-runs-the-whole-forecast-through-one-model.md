---
slug: "aardvark-weather-runs-the-whole-forecast-through-one-model"
title: "Aardvark Weather runs the whole forecast pipeline through one model"
date: "2025-03-21T10:50:00+08:00"
categories: [science]
description: "By ingesting observations directly and emitting both global grids and station forecasts, a single model removes the numerical system that earlier machine-learning forecasts still depended on."
---

Machine learning entered weather forecasting by replacing the solver inside an existing pipeline. A neural network learned to advance the atmosphere from one state to the next, and it did so faster than the numerical model, but it still needed that model to produce the initial state and to turn a grid into a local forecast. Those two dependencies set a floor on cost and, more importantly, on the speed at which a new model could be built, since any replacement still had to be plugged into a numerical system that took decades to develop.

Aardvark Weather, described in *Nature* on 20 March, removes both dependencies. The system ingests observations, produces global gridded forecasts and emits local station forecasts, all from one model trained end to end rather than assembled from a numerical core and a statistical post-processor. The distinction is architectural: a pipeline optimises each component against its own objective, while an end-to-end model optimises the forecast a user receives.

The global forecasts outperform an operational numerical baseline for several variables and lead times, which is the comparison that matters because the baseline is a working system rather than a research configuration. The station forecasts remain skilful to ten days, competing with a post-processed global baseline and with an end-to-end system that takes input from human forecasters. Competing with a system that includes human input is a strong result for a model that has never seen a meteorologist, and it suggests that much of what forecasters add is information the model could learn.

End-to-end tuning improves local accuracy, and the mechanism is worth noting. When the same model that assimilates observations also produces the station forecast, the loss can be defined on the quantity a user cares about, so the assimilation learns to preserve the information that the local forecast needs. A numerical system cannot do that, because its analysis step is tuned to produce a physically consistent state rather than a state that is useful for a particular station.

Cost is the other claim. Replacing a numerical pipeline with inference reduces computation by orders of magnitude, which would allow a national meteorological service to run an ensemble at a fraction of the current budget, or to build a model customised to a region without building a supercomputer. That is the claim with commercial consequence, since weather services in smaller countries have the observations and lack the computing, and a model that runs on a modest cluster changes who can issue a forecast.

The caveats concern extremes and evaluation. Neural models trained on a reanalysis inherit its biases, tend to smooth the tail of the distribution, and are difficult to evaluate for events that occur a few times per decade. The paper reports averages over variables and lead times, and an average can improve while a forecast of a hurricane degrades. Smoothing is a known property of models trained with a mean-squared loss, and the field has not settled on an evaluation that rewards sharpness without rewarding overconfidence.

Operational adoption would need more than skill scores. A forecast that cannot be interrogated, whose failure modes are unknown to the meteorologist on shift, is hard to issue. The path runs through hybrid systems in which the model provides the first guess and the human and the physical model check it, and Aardvark is a step along that path rather than its end. The intermediate version, in which a data-driven model proposes and a physical model checks, is the one that meteorological agencies are likely to operate first.
