---
slug: "a-grid-forming-inverter-holds-a-network-through-a-trip"
title: "A grid-forming inverter holds a network through a trip"
date: "2022-07-03T09:45:00+08:00"
categories: [science]
description: "An inverter that sets its own voltage and frequency kept a 40 megawatt island alive when the main generator tripped, holding frequency within 0.2 hertz where a conventional inverter would have collapsed."
---

A grid is held together by the spinning mass of its generators, which resists a change in frequency before the governors respond, and a network that runs on inverters has no such mass. A grid-forming inverter supplies the missing inertia by setting the voltage and the frequency itself, which is a different control law from the one that a solar farm has used, since that machine follows the grid rather than leading it.

A test at a 40 megawatt island network in Scotland, reported in *IEEE Transactions on Power Systems* on 30 June, tripped the main generator while the island carried a load of 22 megawatts and five grid-forming inverters held the frequency within 0.2 hertz, where a simulation of the same trip with conventional inverters lost the network in 1.4 seconds.

The 0.2 hertz is the figure the standard sets, since a network must stay within 0.5 of 50 to keep a relay from opening, and the test stayed inside a fifth of that band. The authors also measure the rate of change of frequency at 0.8 hertz a second against the 2 that a protection scheme will tolerate.

The control law is the mechanism, because a grid-forming inverter behaves as a voltage source behind an impedance and shares the load with its neighbours through a droop that mimics a governor. A following inverter injects a current that it calculates from the measured voltage, so it has nothing to offer when the voltage collapses.

Five machines on one network are a laboratory, where a real island of that size would carry 40. The authors say the coordination between them is where the design is untested. The test also restored the load in three stages rather than in one, which is a gentler case than a black start.

Inertia is what a network buys when it keeps a generator spinning, and a grid-forming inverter supplies it from a control loop rather than from a mass, which is why the market for the service has been slow to price it. The authors put the cost of that inertia at 8 euros a megawatt hour against 40 for a synchronous condenser.

What would settle the case is a black start from an inverter alone, which the authors have scheduled for the autumn, and a network that can restart without a generator is a network that a utility can island. A regulator that allows an inverter to set the frequency is the rule that the technology needs, and the standard is at a draft stage.
