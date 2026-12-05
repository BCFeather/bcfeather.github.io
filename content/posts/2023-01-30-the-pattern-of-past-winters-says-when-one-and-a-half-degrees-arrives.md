---
slug: "the-pattern-of-past-winters-says-when-one-and-a-half-degrees-arrives"
title: "The pattern of past winters says when one and a half degrees arrives"
date: "2023-01-30T10:40:00+08:00"
categories: [science]
description: "Neural networks trained only on climate model output read the spatial pattern of observed annual temperatures and placed the 1.5 degree threshold in the mid 2030s, with a real chance of passing 2 degrees even in a low forcing scenario."
---

Forecasts of when a warming level arrives usually come from models that simulate the future, and this study asks the past for the date. A paper in *PNAS* trains networks on model output alone. Climate model output is the only place where the pattern to timing relation can be learned at scale, and scale is what a network needs. Thresholds are political artefacts as much as physical ones, and a date is what a negotiation needs. The network cannot explain itself, and attributing the prediction to a mechanism is left to physical reasoning. Overshoot scenarios assume temporary exceedance, and a prediction of passing a level says nothing about return.

Annual temperature maps were the input, and a map carries the spatial fingerprint of forcing that a global average throws away. The spatial pattern is a fingerprint because aerosols and greenhouse gases leave different shapes, and distinguishing shapes is a classification problem. Two degrees was once treated as a guardrail, and a guardrail that is likely to be crossed changes the framing of adaptation. Internal variability could produce a pattern that looks like forced warming, and the training set is the defence against that. Public communication needs a year, and a range with a central value is a responsible form of a year.

No observations entered training, validation or testing, and a model that never saw the data it is judged on avoids the usual circularity of machine learning in climate science. Historical maps contain internal variability, and a network that averages over many members suppresses it. The method is cheap once trained, and a cheap update is useful as observations accumulate. Models share biases, and a network trained on an ensemble inherits the biases that the ensemble agrees on. The approach could be applied to sea level or to precipitation, and each variable has its own fingerprint.

The networks recovered the timing of historical warming from the maps, and recovering a known answer is the test that the representation works. A one sigma range is narrower than the full spread of model projections, and narrowness is not automatically a virtue. Each new year of observations shifts the prediction, and a method that updates annually suits a monitoring role. Warming rates vary by decade, and a rate is what a planning horizon uses. A data driven date is a cross check on physics, and cross checks are how a field earns confidence.

For the 1.5 degree threshold the central estimate fell between 2033 and 2035, with a one sigma range from 2028 to 2039 under intermediate forcing. Forcing scenarios are assumptions about policy, and a statistical method inherits those assumptions through the models it learned from. Pattern based learning is used in other geophysical problems, and the transfer is a sign that the approach is general. Carbon budgets are the policy counterpart of a date, and the two should agree. Machine learning in climate has been oversold in some places, and a narrow, well defined use is the right scale for it.

That estimate agrees with previous assessments, and agreement with an independent method is why the number is credible. Passing 2 degrees in a low scenario would mean the low scenario is optimistic, and that claim is uncomfortable for policy. Regional patterns matter more than the global mean for impacts, and a map based method is closer to regional information. The estimate is consistent with assessments, and consistency across methods is the strongest statement available here.

Under the low forcing scenario the networks still gave a substantial probability of passing 2 degrees, and a higher chance than some assessments had reported is the substantive result.
