---
slug: "an-exceptional-point-sharpens-a-tiny-acceleration"
title: "An exceptional point sharpens a tiny acceleration"
date: "2022-07-27T14:03:00+08:00"
categories: [science]
description: "A sensor that operates where gain and loss balance converts a small acceleration into a large frequency shift without adding noise."
---

A sensor is limited by noise as much as by sensitivity, and a device that amplifies a signal usually amplifies the noise with it. The new accelerometer works at a point where two modes of a resonator merge, and near that point a small perturbation produces a large shift in the output. The trick is to get the shift without paying for it in noise.

Physicists call the point exceptional, and it appears in a system with gain and loss when the two modes become one. Frequency splitting scales with the square root of the perturbation instead of linearly, which is the sensitivity advantage that has been claimed for such devices. The square root also magnifies fluctuations, and that is the objection the paper addresses.

The authors build a pair of coupled resonators with an active element that supplies gain and a lossy element that removes it, and they tune the pair to the exceptional point. Acceleration moves one resonator and detunes the pair, and the output frequency records the motion. The device is small and it is fabricated with standard techniques. A pair of resonators with one amplifier and one absorber is the minimal system that shows the effect, and the authors keep it minimal on purpose.

Measurements of the noise floor show that the advantage survives when the whole system is considered, which is not guaranteed. A device that is more sensitive to a signal is also more sensitive to a fluctuation, and the two effects can cancel. The authors show that they do not cancel here, and they explain why the cancellation is avoidable.

Against a conventional device the improvement of the same size is modest and it is real, and the authors are careful to compare like with like. A fair comparison requires the same mass, the same bandwidth and the same power budget, and the paper reports all three. Comparisons that leave one of them out are the source of inflated claims in this field.

Operation at the exceptional point is fragile, because the point is a single setting and drift moves the device away from it. The authors add a feedback loop that holds the setting and they show that it works over hours. A sensor that needs constant retuning would not leave the laboratory. A feedback loop that holds a fragile setting is what turns a demonstration into an instrument, and the loop is described in enough detail to copy.

The result is a demonstration that a non-Hermitian design can be useful rather than merely interesting, and the authors place it in the line of work that began with theoretical proposals a decade ago. Their closing paragraph lists the applications where a small, sensitive accelerometer matters, from navigation to seismology. Each of them requires a stability that the paper has begun to show, and none of them will be served by a device that works only on a bench.

