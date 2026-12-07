---
slug: "capability-per-parameter-doubles-every-three-and-a-half-months"
title: "Capability per parameter doubles every three and a half months"
date: "2025-11-06T09:00:00+08:00"
categories: [technology]
description: "Measuring capability per unit of model size rather than capability alone, an analysis of open models finds the maximum capability density doubling roughly every 3.5 months."
---

Scaling laws describe how capability rises with parameters, and they say nothing about how many parameters a given capability ought to need. That second question is the one an engineer asks, because a model that is twice as good and four times as large is a worse product than the one it replaces. A parameter count is a cost and a benchmark score is a benefit, and the ratio is the only number that describes a product.

A paper in *Nature Machine Intelligence* on 6 November names the missing quantity capability density, the capability contained in each unit of model parameters, and measures how it moves over time. Across open-source models evaluated on widely used benchmarks, the maximum capability density doubled roughly every 3.5 months. Three and a half months is faster than Moore's law and slower than the release cadence of the largest laboratories.

Construction is simple enough to be adopted quickly. Take a benchmark score, divide by the parameter count in a way that reflects the cost of inference, and plot the frontier over release dates. What emerges is an exponential, and an exponential with a three-and-a-half-month doubling time is faster than the hardware curve that the field usually quotes. An exponential in time is a statement about a frontier, and a frontier is a maximum rather than an average.

For deployment the implication is direct. A capability that needed a hundred billion parameters in 2023 needs far fewer now, and the fall in inference cost is a fall in the price of every product built on the model. Most of the recent drop in the cost of a token comes from this effect rather than from cheaper silicon. Cheaper inference changes which applications exist, since a product that needs a large model per user was never viable.

For research the implication is a caution. A result that shows a larger model doing something a smaller one cannot is a statement about the frontier at one moment, and the frontier moves. Papers that compare a new architecture with a baseline of the same vintage will age better than papers that compare with whatever was largest. Comparing against a baseline of the same vintage is the discipline the trend demands of a paper.

Measurement inherits the weaknesses of its construction. Open-source releases are a biased sample of the field, benchmark scores saturate, and the parameter count is a rough proxy for the cost of serving a model. Each of those choices shifts the constant in the exponential, and none of them obviously removes it. Every choice shifts the constant and none of them removes the trend, which is the robust part of the finding.

What the paper adds is a vocabulary for a trend that practitioners already felt. Efficiency work has been treated as an engineering chore behind the science of scale, and a metric that prices capability per parameter makes it a first-class result. A field that measures the thing it wants will get more of the thing it measures. Measuring efficiency is how a field stops treating it as an afterthought, and the metric is likely to be adopted.
