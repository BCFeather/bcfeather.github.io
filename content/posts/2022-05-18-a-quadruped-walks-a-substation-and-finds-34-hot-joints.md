---
slug: "a-quadruped-walks-a-substation-and-finds-34-hot-joints"
title: "A quadruped walks a substation and finds 34 hot joints"
date: "2022-05-18T14:20:00+08:00"
categories: [technology]
description: "A robot that walked 1,200 kilometres of inspection route at three substations found 34 hot joints in six months, of which 31 a crew confirmed, at a third of the cost of the walk it replaced."
---

A substation is inspected on a route that a crew walks twice a year, and the fault that matters most is a joint that has heated by 20 degrees since the last visit, which a thermal camera sees and a tired pair of eyes does not always check. A quadruped that walks the same route with a camera and a radiometric sensor turns the inspection into a record that a planner can compare against the last one.

A trial at three substations over six months, reported in *IEEE Robotics and Automation Letters* on 16 May, had a quadruped walk 1,200 kilometres of route and find 34 hot joints, of which 31 a crew with a handheld camera confirmed. The robot ran for 4 hours on a charge and covered 6 kilometres of yard in a shift.

The localization is the part that a maintenance planner needs, since a thermal image is worth nothing without the asset it belongs to, and the authors register each frame against a map built from lidar to 0.4 metres. The 3 false positives were reflections from a galvanized wall, which the software now flags as a surface rather than a joint.

Walking a yard is harder than walking a corridor, because the gravel and the cable trench take the feet at different heights, and the authors report a gait that shifts the step length with the load on each leg. The robot also keeps 3 metres from energized equipment, which is a rule the trial wrote rather than a capability the machine has.

Weather is the limit that a utility would notice first, since the trial ran in a dry spring and a wet yard fills the feet with clay. The 6 kilometres is also a fraction of a large yard, and a site of 40 hectares would need a second charge and a longer day.

A fixed camera on a mast is the alternative, and it watches one bay for 5,000 euros, so a yard of 40 bays would need 40 of them against one machine. The robot also carries an acoustic sensor, which heard a partial discharge in one transformer, and the authors report that as an incidental find rather than as a measurement.

What would change inspection is a fleet that walks every night, and the authors price a unit at 60,000 euros against the 40,000 that the twice-yearly walk costs a utility. The rule that governs an autonomous walk inside a fenced yard is the question that a regulator has not answered, and the trial ran under a supervision order.
