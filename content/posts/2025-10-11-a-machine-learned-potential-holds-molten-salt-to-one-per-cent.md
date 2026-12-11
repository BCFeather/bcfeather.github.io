---
slug: "a-machine-learned-potential-holds-molten-salt-to-one-per-cent"
title: "A machine-learned potential holds molten salt within one per cent"
date: "2025-10-11T10:20:00+08:00"
categories: [science]
description: "A neural potential trained on 60,000 configurations reproduces the density and heat capacity of molten sodium chloride across 400 kelvin of supercooling."
---

Molten salts are the working fluid of every plan for storing heat at grid scale, and their properties are measured badly because the stuff dissolves its container. Simulation should fill the gap, yet the interatomic forces are neither short-ranged enough for a classical potential nor cheap enough for first principles across a nanosecond. Machine-learned potentials sit between the two, and the question is whether they hold accuracy away from the temperatures they were trained on.

The authors trained a neural network potential on 60,000 configurations drawn from density functional theory runs of sodium chloride between 1,100 and 1,600 kelvin, then tested it on a range that included the supercooled liquid, the report appearing in *Physical Review Letters* on 10 October 2025. Each configuration carries forces on every atom, which is the term that constrains the fit, and the training set was selected by an active-learning loop rather than by uniform sampling.

Density comes out within 0.8 per cent of the measured value across the whole range. The heat capacity lands within 3 per cent, which is the accuracy that the experimental literature itself carries. The potential also reproduces the structure factor measured by neutron diffraction at two temperatures, which is a stricter test than a thermodynamic average because it constrains the arrangement rather than one number.

Supercooling is where the model earns its keep. Below the freezing point the simulation stays liquid for the length of the run instead of crystallising, which is what the experiments show for small droplets, and the viscosity rises along the curve that the measurements follow. Classical potentials tend to freeze too early in that regime, and the paper uses the comparison to argue that the many-body term is doing real work rather than fitting noise.

Extrapolation is where a potential of this kind would fail the user who wanted it. The training set spans one composition, and a potential that has never seen a second cation has no basis for predicting a mixture. The authors say as much in a paragraph that is unusually direct, and they note that the uncertainty on a force prediction doubles outside the training window, a quantity they extract from an ensemble of networks rather than from the fit.

The next step they propose is a mixture, which needs training data across a composition grid and a selection strategy that does not assume the mixture behaves like either end member. A potential for the sodium-potassium nitrate eutectic is the target, since that is the salt that plants actually circulate. Cost is no longer the barrier for a single composition, and it becomes the barrier again at a grid.
