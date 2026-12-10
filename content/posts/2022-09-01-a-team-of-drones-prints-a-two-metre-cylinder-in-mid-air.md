---
slug: "a-team-of-drones-prints-a-two-metre-cylinder-in-mid-air"
title: "BuilDrones deposit material in flight while ScanDrones measure the print, reaching five millimetre accuracy"
date: "2022-09-01T09:03:00+08:00"
categories: [technology]
description: "A multi-robot aerial printing framework allocates paths and team size to the geometry, and demonstrations include a 2.05 metre cylinder of insulating foam and a structural cement cylinder."
---

Construction is one of the few industries where the machine must travel to the product, and a building site is bounded by cranes and scaffolding. Aerial robots offer a way to build where the ground is not accessible, including at height and over water. Insects build in colonies with no blueprint, and a team of drones can follow the same principle. A drone that carries a nozzle and a battery must trade payload against flight time, and that trade is the design constraint of the whole system.

The framework plans paths for a variable number of robots and adapts team size to the geometry being printed. BuilDrones deposit material in flight and ScanDrones measure what was deposited, and the two roles alternate. A model-predictive controller runs in real time and corrects the trajectory as the structure grows. A path planner that recomputes as the structure grows plans for an uncertain process, since a deposited layer is never exactly the planned one.

A delta manipulator that self-aligns under the drone improved accuracy to five millimetres for trajectories with tight tolerances. Four cementitious and polymeric mixtures were formulated for continuous deposition, since a nozzle in the air cannot pause. Each mixture sets fast enough to hold the next layer and slow enough to flow through the pump. A mixture that flows through a nozzle and then holds its shape is thixotropic, and the formulation is half of the printing problem.

Demonstrations include a cylinder 2.05 metres high with 72 layers of rapid-curing insulation foam, and a 0.18 metre cylinder with 28 layers of structural pseudoplastic cement. A light-trail virtual print traced a dome, and multi-robot simulations extended the plan beyond the physical tests. A two-metre cylinder is a proof of concept and not a house. A two-metre cylinder tests the vertical axis of the process, and the cylinder is the geometry that fails first when layers sag.

Scale is set by the payload, since a drone carrying more material flies less efficiently and needs a larger battery. Wind and rain interrupt a print, and a structure printed over hours has many joints between flights. A process that stops and restarts must produce a seam as strong as the material. A drone that runs out of material mid-layer must be replaced, and a replacement changes the tool path and the calibration.

The application is where scaffolding cannot go, such as a cliff face, a bridge underside or a disaster site. A repair printed in place avoids the cost of bringing a crane and a crew. The economics favour small structures with high access cost, which is the opposite of a mass-market building.

A team of robots that inspects its own work closes a loop a single printer cannot. The inspection drone is what makes autonomy possible, since a print that is not measured cannot be corrected. The paper demonstrates the loop and leaves certification to the industry. A print the drone measures in flight can be corrected before the next layer, and correction is what a closed loop buys.
