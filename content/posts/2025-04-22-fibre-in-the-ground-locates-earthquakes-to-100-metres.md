---
slug: "fibre-in-the-ground-locates-earthquakes-to-100-metres"
title: "Fibre in the ground locates earthquakes to 100 metres"
date: "2025-04-22T09:35:00+08:00"
categories: [science]
description: "A 50-kilometre telecoms cable converted into a seismic array located 1,200 small earthquakes within 100 metres, using the fibre that was already buried."
---

A seismic network is expensive because a station needs a sensor, a power supply and a permit. Fibre optic cable already runs under most cities, and an interrogator at one end can turn 50 kilometres of it into thousands of strain sensors without touching the ground again.

The authors connected an interrogator to a dark fibre pair in a metropolitan network, sampled the Rayleigh backscatter at 2 metres along the cable, and detected strain rate at 500 channels, as reported in *Science* on 21 April 2025. The cable runs through a basin with active faults and through a city with construction noise, which is a harder test than a quiet site and is what a municipal deployment would face.

The array located 1,200 events of magnitude below 1.5 over 14 months, with a horizontal uncertainty of 80 metres, which is five times better than the regional network achieves for the same events. Six events above magnitude 3 were located within 40 metres of the regional catalogue solution, which validates the method against an independent measurement.

Detection threshold fell by 1.2 magnitude units, which is the change that matters for any statistic built on a catalogue. The catalogue now includes events too small to be felt, and their rate is the input a forecasting model needs, so the paper's contribution is a data set rather than a single result.

Noise is the limit. A passing lorry produces a strain signal that the array detects, and the authors filter by frequency and by coherence across channels, which removes most traffic and leaves a residual noise floor that rises during the day by a factor of three.

Deployment is not free at scale. One interrogator costs about 100,000 dollars and serves 50 kilometres, which is cheaper than 500 seismometers and needs a fibre pair that the operator will lend. The paper's own arrangement was a research agreement, and a utility that charges for a dark fibre would change the arithmetic.

Longer cables are the direction the field is going, and the limit is the interrogator's range rather than the fibre's. A 100-kilometre cable with repeaters would give a city-scale array, and the authors report a test on 90 kilometres in which the channel spacing had to double to 4 metres, which costs resolution without losing detections.
