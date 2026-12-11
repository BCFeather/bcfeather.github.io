---
slug: "a-60-gigahertz-radar-finds-a-heartbeat-behind-a-plasterboard-wall"
title: "A 60-gigahertz radar finds a heartbeat behind a plasterboard wall"
date: "2026-03-18T10:20:00+08:00"
categories: [science]
description: "Phase tracking on a millimetre-wave radar recovers the chest movement of a person in the next room to within a tenth of a millimetre, which is enough to separate a heartbeat from breathing at three metres."
---

A radar module built into a laptop-sized board has recovered the heartbeat of a person standing behind a plasterboard wall at three metres, by tracking the phase of the reflection from a chest that moves about two-tenths of a millimetre with each beat. The measurement needs no contact, no camera and no cooperation beyond standing still.

The sensor sweeps 57 to 64 gigahertz and measures the round-trip delay to whatever reflects the signal, which at these wavelengths changes measurably when a surface shifts by a fraction of a millimetre. Phase, rather than amplitude, carries the displacement, and the group unwraps it over a window of ten seconds before filtering the breathing band away from the cardiac one.

Separating the two rhythms is the hard part, because a chest moves four millimetres with a breath and a fifth of a millimetre with a beat, and the breath is not periodic. The filter used is a second-order bandpass between 0.8 and 2 hertz, which covers a resting heart rate and rejects most of the respiratory excursion, but the accuracy falls when a subject breathes deeply.

Across twelve volunteers the mean absolute error against an electrocardiogram was 3.1 beats per minute, rising to 7 beats when the subject was walking on the spot. Walls of brick or concrete stop the signal entirely, so the technique applies to the partitions of an office or a temporary ward rather than to a load-bearing wall.

Privacy is the reason the authors spend a paragraph on limits. A device that reads a heartbeat through a partition can do so without consent, and the paper proposes a ranging gate that only accepts returns from beyond one metre, which at least excludes the room the sensor sits in.

Triage after an earthquake is the application they have in mind, where a handheld unit could find someone breathing under a collapsed partition before a dog team arrives. Whether it survives dust and a battery budget of eight hours is a question the laboratory has not answered.