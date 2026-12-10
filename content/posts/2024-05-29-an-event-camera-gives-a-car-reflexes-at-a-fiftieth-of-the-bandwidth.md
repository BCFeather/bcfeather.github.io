---
slug: "an-event-camera-gives-a-car-reflexes-at-a-fiftieth-of-the-bandwidth"
title: "An event camera gives a car reflexes at a fiftieth of the bandwidth"
date: "2024-05-29T09:03:00+08:00"
categories: [technology]
description: "Pairing a 20-frame-per-second camera with an event sensor achieved the latency of a 5,000-frame-per-second camera at the bandwidth of a 45-frame-per-second one, without losing detection accuracy."
---

A car that brakes for a child needs to see the child in the time it takes to travel a metre, and a camera that delivers thirty frames a second is blind for the other thirty-three milliseconds. Raising the frame rate solves the latency and floods the vehicle with data that no link can carry. A camera that delivers thirty frames a second is blind for the other thirty-three milliseconds, and at motorway speed that is a metre of blindness.

Event cameras take the other route. Each pixel reports a change in brightness when it happens, asynchronously, so a static scene produces almost no output and a moving edge produces a stream whose timing carries the motion. The sensor is fast and sparse, and the algorithms that read it have been less accurate than frame-based detectors. Each pixel reports a change in brightness when it happens, so a static scene is silent and a moving edge is a stream of timestamps.

A paper in *Nature* on 29 May combines the two. The authors build a hybrid detector that uses the events for timing and the frames for recognition, so that the expensive spatial reasoning runs at a low rate and the cheap temporal reasoning runs continuously. Events carry timing and frames carry texture, so a detector that uses each for what it is good at pays neither penalty.

Reported trade is a 20 frames per second RGB camera plus an event camera matching the latency of a 5,000 frames per second camera at the bandwidth of a 45 frames per second one. Both numbers matter, since latency is what a braking system needs and bandwidth is what a vehicle's wiring can supply. Latency is what a braking system needs and bandwidth is what a vehicle's wiring can supply, and the hybrid satisfies both.

Design keeps the sparsity that makes events efficient. A dense representation of an event stream throws away the advantage, and a detector that processes events as a list of coordinates preserves it, which is why the compute cost stays low. A dense representation of an event stream throws away the advantage, so the detector keeps events as a list of coordinates.

Edge cases are the argument for the sensor. A pedestrian stepping out of shadow, a cyclist at dusk, a truck braking in a tunnel, all produce abrupt intensity changes that events register immediately and that a frame-based detector may miss between exposures. A pedestrian stepping out of shadow or a cyclist at dusk produces an abrupt change that events register at once.

Production is the remaining obstacle. Event sensors are made in small volumes for research and industrial cameras, and automotive qualification requires a supply chain, a temperature range and a failure rate that the current market does not support. The algorithm is ready before the part is. Automotive qualification requires a supply chain, a temperature range and a failure rate that the current market does not support.
