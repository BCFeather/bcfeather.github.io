---
slug: "a-hyperspectral-camera-does-its-own-reconstruction-on-chip"
title: "A hyperspectral camera does its own reconstruction on chip"
date: "2026-08-23T10:15:00+08:00"
categories: [technology]
description: "An on-chip neural processor with 9.3 trillion 16-bit operations per second reconstructs hyperspectral video inside a 950-gram camera, reaching 32.9 frames per second at 61 bands and running on 25.3 watts."
---

A hyperspectral camera records a spectrum at every pixel, and the resulting data cube is large enough that reconstruction has usually happened somewhere else. The sensor captures a coded measurement; a computer solves an inverse problem to recover the cube. That division of labour keeps the instrument off a moving platform, because the computer is the heaviest part of the system. The alternative is to compress the measurement optically, so that the sensor records fewer numbers and the algorithm supplies the rest.

Hypervision moves the reconstruction onto the camera. A neural processing unit built for the inverse problem performs 9.3 trillion 16-bit integer operations per second, and the reconstruction network was pruned with a topology-aware strategy that removes filters whole instead of thinning them, which keeps the arithmetic regular enough for the accelerator to use. Integer arithmetic at that rate is available in mobile accelerators, which is why the design is plausible as a product and not only as a demonstration.

The sensor is a custom design paired with that processor. Together they form a visible-to-near-infrared microsystem of about 950 grams that needs no external power supply and no external computing, so the camera can be mounted where a cable would not reach and where a laptop could not sit. Standalone operation matters on drones and vehicles, where the compute budget is fixed by battery capacity and heat.

Throughput is the number that makes it a video instrument. At 512 by 512 pixels and 61 spectral channels the system runs at 32.9 frames per second; at 1024 by 1024 pixels and 16 channels it runs at 24.6. Power draw is about 25.3 watts, which corresponds to 367 giga-operations per second per watt, a figure that decides whether the camera can run from a battery. Frame rates were measured end to end including reconstruction, which is the number a user actually experiences.

Two demonstrations show where such a device is useful. In driving scenarios the spectral dimension separates materials that look alike in colour, and in ground-to-air monitoring it distinguishes objects against clutter. Both are applications where the decision has to be made on the vehicle, because downlinking a data cube to a ground station costs more time than the task allows. In both, the spectral channels let a classifier separate materials that share a colour, and the decision ran on the camera.

Spectral resolution is the trade the design accepts. Sixty-one channels spread across the visible and near infrared give bands tens of nanometres wide, while laboratory instruments resolve a few nanometres with hundreds of channels. A 16-channel mode is coarser still, so the camera answers questions about material class and not about fine spectral structure. The pruned network also fixes the band count at design time, so a different spectral sampling needs a different model.

The architectural point survives that limitation. Once reconstruction costs a few tens of watts, computational imaging stops being an offline method and becomes a sensor, and the next constraint shifts to the optics and the detector, which is a more tractable place for the bottleneck to sit. Whether the integrated version beats a conventional camera plus a small graphics processor is a question about power and latency, and on both it wins.
