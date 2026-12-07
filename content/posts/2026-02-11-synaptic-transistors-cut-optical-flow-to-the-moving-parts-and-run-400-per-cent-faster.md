---
slug: "synaptic-transistors-cut-optical-flow-to-the-moving-parts-and-run-400-per-cent-faster"
title: "Synaptic transistors cut optical flow to the moving parts and run 400 per cent faster"
date: "2026-02-11T11:18:00+08:00"
categories: [technology]
description: "Hardware that flags brightening and dimming regions before optical flow is calculated processed scenes about four times faster than existing methods, a paper in *Nature Communications* reports."
---

Optical flow is the standard way a machine reads movement, and it is expensive because it treats every pixel as worth processing. A camera at 60 frames a second produces 60 full fields to analyse, and most of them differ from the last only where something moved. A frame-by-frame analysis of a mostly static scene spends nearly all its compute on nothing.

Shengbo Wang and colleagues built hardware that decides which regions are worth sending to the algorithm, in a paper in *Nature Communications* on 11 February. The front end uses artificial synaptic transistors that register brightness changes, so a static wall produces no signal and a moving hand produces one. Only those regions of interest reach the conventional optical-flow calculation downstream, which is the part that costs power. Motion is detected as a change in brightness at each transistor, and the array reports where those changes cluster.

Across vehicle scenes, unmanned aerial vehicles and robotic arms, the system processed scenes about 400 per cent faster than existing methods while holding or improving accuracy. In most of the test cases the hardware also beat human-level processing speed. Four hundred per cent is a throughput figure, and accuracy held rather than improved in most tests.

Biological eyes do the same thing. Retina and cortex devote resources to what changes and ignore what does not, which is why a person notices a bird at the edge of vision before noticing the fence behind it. The chip copies the strategy, and the analogy stops short of the anatomy. Retinal processing is the biological precedent the authors cite, and it is why the design is called neuromorphic.

The engineering payoff is latency. Collision avoidance and object tracking are bounded by how quickly a system can decide that something is moving towards it, and skipping static regions buys exactly that time: a tenth of a second at 60 kilometres per hour is 1.7 metres of travel. A tracker inherits the same gain, since it spends most of its time on frames where nothing has changed.

What remains untested is the range of environments. A system calibrated on a road in daylight meets rain, low sun and night, and the paper says as much: broader evaluation is the next step, and the published tests are demonstrations. The 400 per cent figure is also relative to the baselines the authors chose, which differ from the optimised implementations a carmaker would run. A demonstration in three settings is a demonstration of principle.

Deployment would need the front end to fail safe, since a transistor array that misses a change is worse than a slow algorithm that sees it. The result is a strong claim about throughput, and the reliability work sits ahead of it. Fail-safe behaviour needs a parallel path, which costs some of the power the design saved, and the measured claim is speed while the unmeasured one is trust.
