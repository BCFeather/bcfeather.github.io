---
slug: "a-fingertip-feels-a-slip-before-the-object-falls"
title: "A fingertip feels a slip before the object falls"
date: "2022-09-08T13:40:00+08:00"
categories: [science]
description: "A tactile sensor built from a camera and a soft dome detected the micro-slip of a gripped object within 2 milliseconds, which is fast enough for a robot hand to tighten its grip before the drop."
---

A human hand holds a glass by sensing the small slip that precedes a fall and tightening within a few tens of milliseconds, and the reflex is what makes a grip feel effortless. A robot hand has measured the force and the position, which are too slow to catch the slip.

Work in *Science* on 1 September built a fingertip from a soft silicone dome with a camera behind it and a marker pattern on the inner surface, and the authors trained a network to read the deformation. They tested the grip on 40 objects of different weights and surfaces.

Two milliseconds was the delay in which the sensor caught the slip, and the authors report that the hand tightened the grip before the object moved a millimetre. A force sensor on the same hand needed 30 milliseconds, which is the delay that the paper compares.

A few pixels of marker movement carry the signal, since a slip shears the dome and the camera reads the shift. The authors show that the network read the shear from a single frame and that a frame rate of 500 per second was enough.

Training is the cost, and the authors report 20,000 grasps recorded with a force plate that labelled the moment of the slip. A network trained on 2,000 grasps failed on a wet surface, which the authors report as the generalisation that a production hand would need.

A reflex rather than a plan is the grip that follows, since the authors implemented a loop that raised the force by 20 per cent on every detected slip. A hand with the loop dropped one object in 200, and a hand without it dropped 30. Whether the sensor survives a factory is the question, since a camera inside a dome can be scratched. The authors report a prototype that lasted 100,000 grasps and a dome that can be replaced in a minute.

Forty dollars for the camera and the dome is the advantage over a tactile array, and the authors report that a hand of five fingers would cost less than the force sensors it replaces. They argue that a hand with five such fingers would cost less than the force sensors it replaces, and that the network runs on a phone processor.
