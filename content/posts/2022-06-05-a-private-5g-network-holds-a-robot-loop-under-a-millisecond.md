---
slug: "a-private-5g-network-holds-a-robot-loop-under-a-millisecond"
title: "A private 5G network holds a robot loop under a millisecond"
date: "2022-06-05T14:10:00+08:00"
categories: [technology]
description: "A plant's own 5G core carried a robot's control loop at 0.8 milliseconds in the 99.9th percentile over 30 days, with a jitter of 0.2 and one packet lost in a million."
---

A factory that moves a robot on a wire has a cable lying where a person walks, and a radio link that carries the control loop has to be faster than the loop itself, which is one millisecond for a servo drive. A network built for telephones was never built for that deadline, and the private networks that industry has installed since 2019 are the test of whether it can be met.

A private 5G network at a plant in Germany, reported in *IEEE Transactions on Industrial Informatics* on 2 June, carried a robot's control loop at 0.8 milliseconds in the 99.9th percentile across 30 days of production, with a jitter of 0.2 milliseconds and one packet lost in a million.

The percentile is the figure that matters rather than the mean, since a loop that misses its deadline once in a shift stops a line, and the authors measure the tail across 30 days rather than across an afternoon. The jitter stayed under 0.2 milliseconds, which is what a drive manufacturer asks for before it will sell a machine without a cable.

The mechanism is the reservation, because the network sets aside a slice of each frame for the robot and the telephone traffic cannot enter it, which is the promise a public network does not make. The plant also keeps its own core, so a packet does not travel to an operator's exchange and back before it reaches the drive.

A plant with 12 robots is a demonstration, and a hall of 400 machines would need a second core and a licence that the regulator grants case by case. The authors also note that the loop they measured ran over 10 metres, where a hall of 200 metres would need a relay that adds its own delay. A cell in a hall covers 60 machines before the interference between them costs more than a second radio.

Spectrum is the part a plant cannot buy for itself, since a licence for 100 megahertz in the industrial band goes to an operator or to a firm that proves it holds a site, and the process took 14 months here. The authors put the cost of the licence at 300,000 euros for a decade.

What a manufacturer would need is a guarantee that survives a firmware update, and the standard for a private network is still being written by a committee that meets four times a year. The plant has run for a year, and the network has cost it 40 minutes of downtime.
