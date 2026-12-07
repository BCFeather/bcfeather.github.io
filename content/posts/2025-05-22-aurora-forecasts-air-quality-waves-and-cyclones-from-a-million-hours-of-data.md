---
slug: "aurora-forecasts-air-quality-waves-and-cyclones-from-a-million-hours-of-data"
title: "Aurora forecasts air quality, waves and cyclones from a million hours of data"
date: "2025-05-22T16:20:00+08:00"
categories: [technology]
description: "Trained on more than a million hours of geophysical data, Aurora outperforms operational systems for air quality, ocean waves, tropical cyclone tracks and high-resolution weather at a fraction of the cost."
---

Weather and ocean forecasting is one of the largest civilian uses of supercomputing, and the expense is the reason that most countries do not run their own high-resolution model. A model that produces comparable forecasts on a single machine changes who can forecast and how often. A numerical model costs millions of core hours per run, and that cost sets resolution, ensemble size and the number of countries able to afford either.

Aurora, described in *Nature* on 21 May, is a foundation model trained on more than a million hours of diverse geophysical data. The pretraining corpus spans reanalysis, satellite retrievals and simulation output, which is what allows one network to be fine-tuned for atmospheric, oceanic and air-quality tasks. Satellite retrievals add what a reanalysis assimilates, and simulation output adds the physics the observations do not sample.

Fine-tuning is the mechanism of generality. A base model learns the shared structure of geophysical fields, and a small amount of task-specific training adapts it to waves, cyclones or particulate matter, which is cheaper than training a separate model for each. The pretrained weights carry a decade of model development, and the fine-tuning step is what a national service would run on its own data.

Performance is reported against operational systems rather than against other machine-learning models, which is the comparison that matters. Aurora outperforms the operational forecast for air quality, ocean waves, tropical cyclone tracks and high-resolution weather, and does so at orders of magnitude lower computational cost. Beating an operational system is the only comparison that counts, because a model that beats another research model has shown very little.

Cost changes the product. A forecast that costs minutes rather than hours can be run as an ensemble, and an ensemble gives probabilities instead of a single deterministic answer, which is what a decision-maker actually needs when deciding whether to close a port. Ensembles also quantify uncertainty in a way a deterministic forecast cannot, and their cost is what kept them out of routine use. Cost also lets a service rerun a forecast when new observations arrive, a practice numerical models cannot afford.

The caveats are the ones that attach to any learned model of a physical system. Training data define the climatology the model knows, so extrapolation to conditions absent from the record is unreliable, and extreme events are exactly those least represented in a reanalysis. A model trained on forty years of weather has seen few events of the severity a warmer climate will produce, and its errors will be largest there.

Operational adoption will depend on verification in the tails and on the ability to explain a forecast to a meteorologist. A model that is better on average and opaque about a specific storm will be used as a first guess, and the human forecaster remains the one who signs the warning. The division of labour that emerges is likely to be model first and human second, which changes the job more than the science.
