---
slug: "a-robot-hand-feels-a-slip-in-12-milliseconds"
title: "A robot hand feels a slip in 12 milliseconds"
date: "2025-01-23T11:20:00+08:00"
categories: [technology]
description: "A gripper that reads the vibration of its own fingertips adjusts its force within 20 milliseconds, which is fast enough to catch an object that starts to slide."
---

Gripping an object means deciding how hard to hold it, and the decision is made difficult by the object: a cup that is empty needs a fraction of the force that the same cup needs when it is full, and a wrong estimate either crushes the cup or drops it. Human fingers solve the problem by sensing the microslip that precedes a slide, and the sensing sits in the skin and not in the joint. Building that into a robot has taken a sensor that responds to vibration rather than to pressure.

Sensors in the reported hand are piezoelectric films 50 micrometres thick, one on each of four fingertips, with a bandwidth that extends to 2 kilohertz. A slip produces a burst of vibration in the 200 to 800 hertz band, and the burst is detectable within a few milliseconds of its onset. The controller that reads the signal raises the grip force by a step and then holds it, which is a simple rule that a microcontroller can run. Each sensor weighs 0.2 grams, so four of them add less to the finger than the fingertip pad they sit under.

Slip was detected 12 milliseconds after it began, and the grip force was corrected 8 milliseconds later, so an object that started to slide was stopped within 20 milliseconds. The hand caught a metal cylinder that was loaded with an additional 300 grams without dropping it, and the force it applied settled 40 per cent above the minimum needed to hold the load.

The speed follows from reading vibration and not pressure. A pressure sensor has to wait for the contact area to change, and the area changes over tens of milliseconds. A vibration sensor responds to the acoustic event that the first micrometre of slip produces, and the event is over before the area has changed. What the sensor cannot report is the force being applied, so the hand keeps a second sensor for the static load.

Grasp stability is not the same as grasp quality. A hand that reacts to slip holds the object, and it holds it with more force than the object needs, which matters for an object that can be crushed. The paper reports a version that estimates the friction coefficient from the ratio of the two signals and reduces the force accordingly, with a force 20 per cent above the minimum and not 40. Reacting late is what a hand does when it is built from position control, and a hand that senses contact is a hand that has to be rebuilt around the sensor.

What the work does not cover is the object that slips slowly without vibrating, such as a smooth sphere in a soft grip. No acoustic event accompanies that motion, and the hand would drop the sphere. A sensor that integrates the two signals over a longer window would catch the slow case at the cost of the speed that makes the fast case work.
