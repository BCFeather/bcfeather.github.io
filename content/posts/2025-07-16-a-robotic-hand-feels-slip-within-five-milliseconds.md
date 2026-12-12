---
slug: "a-robotic-hand-feels-slip-within-five-milliseconds"
title: "A robotic hand feels slip within five milliseconds"
date: "2025-07-16T11:00:00+08:00"
categories: [science]
description: "A fingertip with 40 tactile pixels detects the onset of slip in 5 milliseconds, which is fast enough for a grasp controller to tighten before an object falls."
---

A hand that grips an object must know when the object starts to move, which a vision system sees too late to act on. A human fingertip detects slip through receptors that fire within milliseconds, and a robot needs the same latency in a sensor that fits a finger.

The authors built a fingertip with 40 capacitive tactile pixels on a flexible substrate, a microcontroller that samples the array at 2 kilohertz, and a grasp controller that reacts to a slip signature, as reported in *Science Robotics* on 15 July 2025. The elastomer skin is moulded in one piece, so the array has no external wiring along the finger. The sensor is 20 millimetres across and 3 millimetres thick, which fits a commercial gripper.

The controller detected slip 5 milliseconds after onset and tightened the grip within 12, which is the number that decides whether an object is caught. In a test of 200 grasps with a smooth cylinder, the hand dropped 2 objects against 21 for a controller that used a force threshold alone.

A travelling wave across the pixels is the signature that works, rather than a change in total force. A slipping object moves the contact patch by 0.2 millimetres per millisecond, and the sensor resolves that motion because the pixels are 1 millimetre apart, so the detector looks at neighbour differences rather than at an absolute value.

Robustness is the practical test, and the paper reports 100,000 contact cycles with a 4 per cent drift in the capacitive baseline. A finger that must be replaced every month would be useless in a warehouse, and the authors show a self-calibration routine that runs between grasps.

Generalisation across objects is the thinner part of the result. The demonstration uses cylinders, a plastic bottle and a sponge, while a thin card or a fabric would present a different contact geometry. The authors report 8 objects and describe the controller as tuned per object class, which is a limitation the abstract does not advertise.

Integration is where a product team would decide, since the wiring is the obstacle. The sensor's 2-kilohertz sampling needs a dedicated microcontroller per finger, and a five-fingered hand would need five of them plus a bus, which is a wiring problem in a hand the size of a human's.
