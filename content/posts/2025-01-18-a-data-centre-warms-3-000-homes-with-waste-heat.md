---
slug: "a-data-centre-warms-3-000-homes-with-waste-heat"
title: "A data centre warms 3,000 homes with its waste heat"
date: "2025-01-18T10:10:00+08:00"
categories: [technology]
description: "A rack of accelerators operates at 45 degrees Celsius and sends its waste heat into a district network, which changes the economics of both the chip and the boiler."
---

A server room is cooled because the chips fail when they run hot, and the cooling is a cost that a data centre pays twice: once for the power to move the heat and once for the power lost to the lower efficiency of a chip at a higher temperature. A facility that runs its hardware warmer and sells the heat has to weigh the two against each other, and the arithmetic is more favourable than the industry's default suggests.

Liquid cooling at 45 degrees Celsius has been demonstrated at rack densities of 120 kilowawatts, which is where air cooling stops. The coolant is a dielectric fluid circulated through cold plates on each accelerator, and the return temperature of 55 degrees is high enough to feed a district heating network without a heat pump.

Ten megawatts of electricity delivered to the racks becomes about nine megawatts of heat in the fluid, and a district network that takes 70 degrees Celsius supply can absorb most of it. A facility of that size supplies the annual heat of roughly 4,000 households, and the revenue from that heat offsets about 8 per cent of the electricity bill at central European heat prices.

Temperature changes the silicon. Leakage current rises exponentially with temperature, so a chip at 45 degrees dissipates about 15 per cent more than the same chip at 25 while doing the same work, and the extra power is heat that the network gets back. A facility that sells heat therefore has an incentive to run warmer, and the incentive stops where the leakage cost exceeds the heat revenue.

Reliability is the constraint that limits the temperature. Accelerator lifetimes are specified at a junction temperature near 90 degrees, and a coolant at 45 leaves a margin. The components that worry operators are the optical transceivers and the memory, which have narrower ratings, and a rack design has to keep them below the specified limits while the accelerators run warm.

The obstacle is siting rather than engineering. A district network has to be next to the facility, and most districts built their pipes decades ago for a housing stock that has since changed. A facility built outside a network has no buyer for its heat, and a network built without a facility has no seller, which is why the number of installations remains small compared with the number of announcements.

What would make the model general is a heat network that can take a variable supply. A facility's output is steady when the workload is steady and spiky when a training run saturates the racks, and a district that has signed for a fixed capacity will not accept a spiky source without a thermal store. A store of 500 cubic metres of water buffers two hours of peak output, and the cost of that store is the cost of the first megawatt of heat that the facility cannot sell.
