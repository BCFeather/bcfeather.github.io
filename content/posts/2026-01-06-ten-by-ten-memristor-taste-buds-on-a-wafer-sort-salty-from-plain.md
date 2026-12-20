---
slug: "ten-by-ten-memristor-taste-buds-on-a-wafer-sort-salty-from-plain"
title: "Ten-by-ten memristor taste buds on a wafer sort salty from plain"
date: "2026-01-06T11:20:00+08:00"
categories: [science]
description: "A monolithic cell-on-memristor array of ten by ten oscillatory chemoreceptors, fabricated with CMOS-compatible processes at 51 pixels per inch, classifies salty taste, *Nature Materials* reports."
---

Electronic tongues have existed for years, and most of them work by measuring impedance across an electrode array. The measurement is accurate and the fabrication is not scalable, because each sensor needs its own conditioning and its own wiring. Biological taste solves the problem differently, by encoding concentration as spikes and sending those spikes down a small number of nerves. A scalable sensor array is the missing piece in most electronic tongues, and the missing piece is usually the wiring rather than the chemistry.

The authors built a cell-on-memristor architecture in which an ion-modulated oscillator sits directly on a memristive device. Materials were chosen so that the stack could be deposited with complementary metal-oxide-semiconductor processes, and the array was fabricated as a monolithic wafer. A \(10 \times 10\) array was demonstrated and used as a gustatory chip. The paper appeared in *Nature Materials* on 6 January. A monolithic stack avoids pick-and-place assembly, which is where yield goes to die at wafer scale.

The array has a spatial resolution of 51 pixels per inch and a pixel size of 150 micrometres, with room to shrink further. Each pixel oscillates under ion modulation and encodes its state as probabilistic spikes in space and time. The chip classifies salty taste with good accuracy, which is the functional demonstration. Accuracy on one taste is a modest benchmark, and a chip that separates salt from water has not shown much.

Oscillation is the key, because a relaxation oscillator converts a continuous ion concentration into a frequency without an analogue-to-digital converter. The memristor supplies the nonlinearity and the memory, and the cell supplies the ion sensitivity, so each pixel is a complete sensor and encoder. Spatiotemporal spiking then carries the information in a form that a spiking neural network can read directly. The oscillation frequency is set by the ion concentration and by the memristor's state, so the same pixel can be tuned by its history.

Only salty taste is demonstrated, and the four other basic tastes have different chemistries and different receptors. A \(10 \times 10\) array in a laboratory is a prototype, and drift over hours or days is not reported. Food is a messy sample, with fats, proteins and temperature changes that a clean salt solution does not contain. Humidity breaks most solid-state liquid and gas sensors, and a taste chip will meet it in every kitchen.

Multi-taste pixels would need different sensing materials in the same array, which is a materials problem before it is a circuit problem. Integration with a spiking classifier on the same chip is the natural next step, since the encoder already speaks that language. If drift can be managed, the architecture is a candidate for portable food and water testing. A taste chip is not a substitute for a tongue, and the useful applications are industrial, where a machine can be calibrated and a person cannot taste a batch.
