---
slug: "sixteen-chiplets-pass-two-terabytes-a-second-between-dies"
title: "Sixteen chiplets pass two terabytes a second between dies"
date: "2022-02-11T16:20:00+08:00"
categories: [technology]
description: "A package that stacks 16 dies on a silicon interposer moves 2.1 terabytes a second between neighbours at 0.31 picojoules a bit, which is a fifth of the energy a copper link needs for the same rate."
---

A chip that outgrows the reticle has been assembled from smaller dies since 2019, and the assembly has been limited by the wires between them, because a copper trace on an organic substrate costs about 1.5 picojoules a bit and delivers a few hundred gigabits a second at the edge of what the signal can survive. An interposer of silicon shortens the path to a few millimetres, and the energy per bit falls with the capacitance of that path.

A package reported at a conference in San Francisco on 9 February carries 16 dies on a 1,200 square millimetre interposer and moves 2.1 terabytes a second between neighbours, at 0.31 picojoules a bit, which is a fifth of the energy that a copper link spends on the same rate. Each die holds 64 transceivers, and the links run at 16 gigabits a second over 3 millimetres of routing.

Energy is the figure that matters for a package, because the power that a link spends comes out of the same budget as the arithmetic. A rack that moved two terabytes a second over copper would spend 30 watts on the links alone, and the same traffic on the interposer costs 6, which is the difference between a card that fits a slot and one that needs a cold plate.

The mechanism is the absence of a package. A die that sits on the interposer is bonded face down on micro-bumps of 40 microns, so the driver sees a load of a tenth of a picofarad rather than the 5 that a trace on a board presents, and the driver can therefore be small and slow. The price is the interposer itself, which is a silicon wafer patterned with five layers of copper and yields like a large die.

Three limits come with the number. The 2.1 terabytes was measured between two neighbours at 25 degrees Celsius, not across the whole package, and the aggregate figure depends on how many pairs are talking at once, which the authors simulate rather than measure. The interposer is 1,200 square millimetres, which is close to the largest that a stepper can expose in one pass.

Warpage is the failure that a package of this size meets in test, because the silicon and the substrate expand at different rates and the bumps at the corner take the strain. The authors report 12 thermal cycles between 25 and 125 degrees with no open link, and they say the corner bumps are the ones to watch. A qualification that runs 1,000 cycles is the test that a customer would ask for.

Whether the package reaches a product turns on the cost of the interposer, which the authors put at about 40 dollars for the plate alone, and on the yield of a die that large. A design that needs 16 dies of full reticle size is a design for a customer with a budget, and the paper is a demonstration that the wiring is no longer the obstacle.
