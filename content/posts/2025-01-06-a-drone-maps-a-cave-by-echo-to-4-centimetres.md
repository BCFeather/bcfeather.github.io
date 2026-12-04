---
slug: "a-drone-maps-a-cave-by-echo-to-4-centimetres"
title: "A drone maps a cave by echo to 4 centimetres across 300 metres"
date: "2025-01-06T11:15:00+08:00"
categories: [technology]
description: "A small quadcopter carries an ultrasonic array and builds a map of a tunnel it cannot see, using the echoes of its own rotor noise as the signal."
---

A cave is a place where a camera is useless, because there is no light, and where a laser is unreliable, because dust scatters it. What remains is sound, and sound is cheap to emit and easy to time. A drone small enough to fly through a passage carries four ultrasonic transducers that pulse at 40 kilohertz and a microphone array that records the returns. The array is small enough to fit inside the frame of a racing quadcopter, which is the platform that fits through a passage a metre wide.

The reconstruction treats the passage as a set of surfaces and each echo as a distance. A pulse returns after a delay that is twice the distance to the nearest wall, and the direction it arrives from is read from the differences between microphones. Combining the two gives a point, and a few thousand points per second give a surface.

Flight tests in a disused tunnel mapped 300 metres of passage with an error of 4 centimetres across the width, and the drone flew at 1.5 metres per second with 30 centimetres of clearance. The error grows with range, reaching 9 centimetres at 8 metres, and the growth is the resolution of the array rather than of the timing.

Rotor noise is the obvious obstacle and the paper turns it into an asset. The propellers emit broadband noise that covers the pulse, and the solution is to fly with the pulses synchronised to the blade passage frequency, so that the rotor tone falls at a known bin and the pulse sits between the harmonics. The technique is a form of gating rather than of filtering.

Weight is what makes the system practical. The array adds 180 grams to a 900-gram airframe, and the computation runs on a companion computer that draws 5 watts. A heavier payload would have shortened the flight time below the 12 minutes that a survey needs, so the design pushed the processing to the ground and kept only the recording on board. The power budget is what sets the survey length, and a survey of 300 metres uses 4 of the 12 minutes the battery allows.

Confined spaces are the application that motivates the work, and they are also the application that limits it. A drone that loses radio contact 200 metres into a passage is a drone that has to return on its own, and the mapping is only useful if the vehicle comes back with it. The paper reports autonomous return on a stored map, which is a step beyond the mapping itself.

Ground truth came from a laser scan taken on foot after the flights, and the comparison is what the accuracy figures rest on. The scan covers the first 120 metres of the tunnel, and the acoustic map matched it to within the stated errors across that stretch. Beyond 120 metres there was no reference, so the far half of the map is unverified, and the paper says so.
