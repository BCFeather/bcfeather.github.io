---
slug: "a-learned-weather-model-beats-a-physics-model-at-ten-days"
title: "A learned weather model beats a physics model at ten days"
date: "2023-11-10T11:50:00+08:00"
categories: [science]
description: "A model trained on 40 years of analysis matched a physics forecast at 3 days and beat it at 10, published on 8 November."
---

A weather forecast solves the equations of a fluid on a grid of 10 kilometres and a run of 10 days takes 2 hours on 10,000 processors. A learned model reads 40 years of analysis and produces a forecast in a minute. A model that beats the physics at 10 days is the result that a meteorological service has to weigh.

A model trained on 40 years of analysis matched a physics forecast at 3 days and beat it at 10, published in *Nature* on 8 November. The comparison covered 3,000 forecasts of 4 variables and the model's error at 10 days was 15 per cent lower. The model runs in 90 seconds on 1 processor.

The 15 per cent is the figure a service reads, since an error that falls by 15 per cent at 10 days is a forecast that a farmer can use for a harvest and a service that runs 50 models a day. The model's error at 3 days was equal to the physics and at 7 days was 8 per cent lower. The authors report a worse performance on a tropical cyclone, which the model smooths.

The training is the mechanism, since a model that has seen 40 years of analysis learns the patterns that the equations produce and a pattern that the analysis has not seen is outside the model. A cyclone's eye is 20 kilometres across and the model's grid is 25. A model at 5 kilometres needs 4 times the data and 10 times the compute.

A model is also a forecast that a service has to trust, since a model that fails on a cyclone is a model that a warning system cannot rely on alone. The service that ran the comparison has kept its physics model as the primary and runs the learned one as an ensemble member. A blend of the two was better than either at 7 days.

What would make the model operational is a grid of 5 kilometres, since a cyclone needs that resolution and the analysis that the model learns from is at 9. The authors have a version at 5 kilometres in training and a compute budget of 100 million dollars. A service that runs a learned model in an ensemble would save 40 per cent of its compute, which 3 services have reported.
