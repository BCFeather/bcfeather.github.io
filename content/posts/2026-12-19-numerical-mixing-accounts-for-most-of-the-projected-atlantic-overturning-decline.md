---
slug: "numerical-mixing-accounts-for-most-of-the-projected-atlantic-overturning-decline"
title: "Numerical mixing accounts for most of the projected Atlantic overturning decline"
date: "2026-12-19T11:20:00+08:00"
categories: [science]
description: "Between 60 and 80 per cent of the Atlantic overturning decline that two ocean models project for this century comes from their own numerical mixing, a study in Nature finds."
---

Models of the Atlantic overturning agree on the direction of change and disagree on its size, with the spread across projections wide enough to matter for fisheries and for coastal planning. Warming surface water, added freshwater and shifting winds are the physical mechanisms behind a slowdown, and each is represented in the models. A study in *Nature* on 16 December locates part of the disagreement in the numerical methods that turn those mechanisms into a simulation.

Dmitry Sidorenko and colleagues at the Alfred Wegener Institute, working with groups in Bremen and at the European Centre for Medium-Range Weather Forecasts, ran two ocean models built on different grids and different advection schemes out to 2100, one on an unstructured triangular mesh and one on a latitude-longitude grid. Their diagnostic is a budget of density. Whatever change in density the explicitly represented physics cannot account for is attributed to numerical mixing, the diffusion of heat and salt that discretized advection introduces across density surfaces.

Between 60 and 80 per cent of the projected weakening in those runs came from a reduction in that term, while the physical contribution stayed roughly level across the experiments. In some configurations almost the whole decline could be assigned to it. Refining the horizontal grid from 1° to 0.09°, changing the vertical grid, adjusting eddy diffusivity and raising the order of the advection scheme each reduced the share without removing it.

The term shrinks because numerical mixing stands in for turbulence that the grid cannot resolve. Warming and freshening strengthen stratification, and a scheme that diffuses across density surfaces then finds less to diffuse, so the overturning that the diffusion had been sustaining weakens along with it. A model records that decline as a response to climate, since none of its physics was changed to produce it.

Reproducing the present-day strength of the circulation therefore says less about a model than it appears to say. Hybrid vertical coordinates, the design used in MOM6, are built to suppress this kind of mixing, and the authors suggest that such models may carry a smaller numerical share. That comparison has not been run.

Two z-coordinate models carry the result, both eddy-permitting and neither eddy-resolving, and the density budget needs tendencies that many modelling centres do not archive. The physical weakening survives the decomposition, which the paper reports as stable across its experiments. What the budget can do next is measure how much of the spread between the models in the current intercomparison comes from the same term, and that is the step the authors propose.
