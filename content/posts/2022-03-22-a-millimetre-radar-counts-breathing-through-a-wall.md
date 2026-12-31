---
slug: "a-millimetre-radar-counts-breathing-through-a-wall"
title: "A millimetre radar counts breathing through a wall"
date: "2022-03-22T17:40:00+08:00"
categories: [technology]
description: "A radar at 60 gigahertz tracks the chest of a person in the next room to 0.2 millimetres and reads the breathing rate within one breath a minute, which is enough to screen a care home at night."
---

A radar at 60 gigahertz sees through a plasterboard wall and reflects from whatever carries water on the other side, and a chest that moves two centimetres with every breath returns a signal whose phase shifts by a measurable amount. The technique has been demonstrated on a bench since 2015, and the step that a care home needs is a device that works through a wall in a room with a television on.

A unit reported in *IEEE Sensors Journal* on 18 March tracks the chest of a seated person through a 12 centimetre wall at a range of 3 metres, with a displacement resolution of 0.2 millimetres, and it reports the breathing rate within one breath a minute of the belt that the subject wore. The carrier is 60 gigahertz and the antenna a patch array of 4 by 4 elements.

Separation is where the design differs from a bench demonstration. A television, a fan and a second person each return a signal, and the authors separate them by the range bin and by the periodicity of the phase, since a breath is a slow oscillation that a fan does not produce. The processing runs on a microcontroller and the result is a rate rather than a waveform.

The technique reads a rate and not a volume, which is the limit that a clinician would name first. A breath that is shallow and fast returns a different waveform from a deep and slow one, and the authors report the rate and the regularity rather than the tidal volume. An apnoea that lasts 20 seconds is visible as a flat phase, which is the event that a screening device is meant to catch.

False positives are the cost of a wall. The unit reports a movement when a person turns in bed, and the authors' filter discards the event only if it lasts under 4 seconds, so a restless sleeper produces several flags a night. The trial of 22 residents over 30 nights found 6 false alarms a night against 11 true apnoeas, which is a ratio that a nurse would find tiring.

What a care home would need is a device that reports a trend rather than an alarm, and the authors say the next version logs the rate and lets the staff read it in the morning. The alternative is a mattress sensor, which costs less and needs the resident to stay in bed, and the radar's advantage is that it works across the room.
