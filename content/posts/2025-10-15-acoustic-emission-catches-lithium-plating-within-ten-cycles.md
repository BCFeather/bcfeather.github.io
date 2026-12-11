---
slug: "acoustic-emission-catches-lithium-plating-within-ten-cycles"
title: "Acoustic emission catches lithium plating within ten cycles"
date: "2025-10-15T11:50:00+08:00"
categories: [technology]
description: "A piezoelectric sensor bonded to a pouch cell hears the crackle of lithium deposition at 180 kilohertz, ten cycles before the capacity curve shows it."
---

Fast charging is limited by a failure that announces itself only at the end. Lithium that deposits as metal instead of intercalating sits on the anode, reacts with the electrolyte and eventually turns into a dendrite that shorts the cell. The loss is visible in capacity, months after the deposition began, and by then the cell has been running in the regime that caused it.

A piezoelectric disc bonded to the outside of a pouch cell measures the elastic waves that the electrode stack emits, and plating has a signature in that band. The authors record emission between 100 and 400 kilohertz during charging at 3C, in a study reported in *Joule* on 14 October 2025, and they separate plating from the gas evolution and the particle cracking that produce similar bursts at lower frequencies.

Plating emits at 180 kilohertz with a rise time under 5 microseconds. The events begin in the fourth cycle of a 3C protocol and reach a rate of 40 per minute by the tenth, which is where the capacity curve first bends. Cells charged at 1C show no emission in that band across 200 cycles, which is the control that makes the frequency assignment credible.

The sensor is cheap and sits outside the cell, which is the property that makes it deployable. A pack would need one sensor per two or three cells rather than per electrode, and the paper shows that a single sensor detects plating anywhere in a 20-layer stack, since the elastic wave travels through the aluminium laminate. The electronics that record it are the ones already in a battery management system, clocked faster than they currently are.

False positives are the open problem. A cell that is merely aged produces bursts at the same frequency when its anode has lost porosity, and the classifier the authors use separates the two with 88 per cent accuracy on their dataset. A fleet would meet chemistries the classifier has never seen, and the paper's own error analysis shows the accuracy falling to 70 per cent on a silicon-blended anode.

The use the authors argue for is a charging protocol that backs off when the emission rate climbs, which turns the sensor into a control input rather than a diagnostic. That requires a response time of seconds, and the events are short enough that the loop would have to run on the cell's own electronics. A demonstration on a module, rather than on a single cell, is the next step the paper names.
