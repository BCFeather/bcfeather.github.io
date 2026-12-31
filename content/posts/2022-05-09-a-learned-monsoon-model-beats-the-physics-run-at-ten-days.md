---
slug: "a-learned-monsoon-model-beats-the-physics-run-at-ten-days"
title: "A learned monsoon model beats the physics run at ten days"
date: "2022-05-09T11:40:00+08:00"
categories: [science]
description: "A network trained on 40 years of reanalysis predicts June to September rainfall over central India at a correlation of 0.72 at ten days, where the operational physics model reaches 0.58."
---

A monsoon forecast is a physics problem with its boundary at the ocean, and the models that run it resolve convection at 9 kilometres, which is coarse against the cloud that carries the rain. The statistical corrections that lift the skill have been fitted to the past, and the past is what the climate is leaving behind.

A network trained on 40 years of reanalysis and verified on the 2021 and 2022 seasons, reported in *Nature Communications* on 6 May, predicts the June to September rainfall over central India at a correlation of 0.72 at ten days, where the operational physics model reaches 0.58 over the same days. The verification used the gridded rainfall analysis of the India Meteorological Department at a quarter of a degree.

The onset date is the number a farmer uses, and the network placed it within 3 days in 2021 and within 5 in 2022, against 9 and 11 for the physics run. Skill also decays more slowly, since the correlation stayed at 0.5 at twenty days where the physics model had fallen to 0.3.

The Indian Ocean dipole is the signal the network leans on, and the attention weights that the authors print show the model reading the sea surface temperature in the western Indian Ocean six weeks before the rain arrives over central India. That is a known teleconnection, which is why the authors present the weights as evidence that the network learned a mechanism rather than a season. The dipole has stood in statistical forecasts for two decades, and the network recovers it from the field rather than from a hand-built index.

Training on reanalysis is the limit that matters, because the network inherits the biases of the reanalysis, and a reanalysis is a model output rather than an observation of rain. The verification also covers two seasons in one region, which is a short test for a forecast that a farmer would stake a crop on.

What would settle the claim is a real-time trial across five seasons inside an operational centre, where the forecast is issued before the rain and scored after it. The authors have an agreement with one centre for the 2023 season, and the score that matters there is the one issued at 9 a.m. rather than the one computed afterwards.
