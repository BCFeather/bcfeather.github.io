---
slug: "an-ai-weather-model-holds-day-ten-better-than-the-operational-forecast"
title: "An AI weather model holds day ten better than the operational forecast"
date: "2025-09-09T11:05:00+08:00"
categories: [science]
description: "A machine-learning model beat the European centre at ten days on 68 per cent of forecasts, and did it in 40 seconds on one accelerator instead of an hour on a supercomputer."
---

Numerical weather prediction solves the equations of the atmosphere on a grid, and a ten-day forecast costs an hour of a supercomputer's time. A model trained on forty years of reanalysis can learn the same mapping from one state to the next without solving anything, which changes the economics of a forecast rather than its physics.

The authors trained a transformer on 43 years of the European centre's reanalysis at 0.25-degree resolution and compared it with the operational forecast over 2024, as reported in *Nature* on 8 September 2025. The evaluation covered 1,000 initial conditions drawn every 36 hours.

Ten-day anomaly correlation for 500-hectopascal height came out at 0.62 against 0.58 for the operational system, and the model won on 68 per cent of individual forecasts. A forecast takes 40 seconds on one accelerator against about an hour on the centre's machine, so the same hardware can produce 90 ensemble members in the time a single deterministic run used to take.

Skill comes mainly from the medium range, where errors grow exponentially in a physical model and where a learned step function grows them more slowly. The learned model smooths small-scale features rather than amplifying them, so its error growth is slower for the first week, and the authors show that this smoothing costs it the sharpness of a front at day three.

Tropical cyclones are the case where the smoothing does real damage, since intensity depends on processes the grid cannot resolve. The model reproduces a storm's track to within 120 kilometres at five days, and it underestimates peak intensity by 15 knots, which is the error that matters for a landfall warning and the reason the operational centre keeps its physical model for that product.

Extremes open the second gap between a skilful average and a usable warning. A model trained on averages regresses toward the mean, and the paper's rainfall distribution is too narrow at the 99th percentile. A hydrological service would notice that long before a meteorologist did, because a reservoir operator needs the tail rather than the middle.

The practical arrangement is a blend rather than a replacement, since the authors propose running the learned model as an ensemble member and reserving the physical model for the cases where they disagree. A forecast centre that adopted it would cut its compute bill and keep its accountability.
