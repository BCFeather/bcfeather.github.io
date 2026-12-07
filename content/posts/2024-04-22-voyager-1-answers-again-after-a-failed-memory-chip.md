---
slug: "voyager-1-answers-again-after-a-failed-memory-chip"
title: "Voyager 1 answers again after a memory chip fails 24 billion kilometres out"
date: "2024-04-22T22:40:00+08:00"
categories: [technology]
description: "Engineers split the flight software of Voyager 1 and stored the pieces in working memory after one chip failed, restoring readable telemetry on 20 April from a spacecraft 24 billion kilometres away."
---

Telemetry from Voyager 1 became unreadable on 14 November 2023. The carrier was still there, the receivers could still lock onto it, and the spacecraft kept accepting commands, but the stream of engineering and science data that came back decoded into nothing at all.

For five months the fault sat somewhere inside the probe. In March 2024 the mission team confirmed the cause: the flight data subsystem, one of three computers on board, was assembling data for transmission and producing a corrupted result. A single chip inside that computer had failed, and with it went 256 words of memory, about 3 per cent of the subsystem's store. The rest of the memory was healthy, and no surviving region was large enough to hold the software the dead chip had carried.

The repair was structural rather than electrical. Engineers split the affected code into fragments, wrote each fragment into a different part of working memory, and then adjusted every instruction that pointed at the old locations so that the pieces would still run as one program. On 18 April they sent the patch. Two days passed before the answer came back, because a radio signal needs more than 22 hours to cross the distance and as long again to return, and usable engineering data arrived on 20 April at 06:41.

Science data took longer. It relied on a separate mode of the same subsystem, and that mode had to be rebuilt the same way before the instruments could be read. Data resumed on 17 May, initially from two of the four instruments still working, the plasma wave subsystem and the magnetometer. The cosmic ray subsystem and the low energy charged particle instrument needed further recalibration, and their measurements will carry less weight until that is done.

What the episode shows is how much of a 46-year-old spacecraft rests on decisions taken when it was built. Voyager 1 has no spare memory, no spare computer and no way to be reached by hand. The fix worked because the software had been written with enough slack to be moved and because the team could still test the new layout against simulations of the subsystem before sending it across the solar system.

Power is the constraint that no patch can lift. The radioisotope generators lose about four watts a year, and the mission has been switching instruments off in a sequence planned decades in advance. A chip that cannot be replaced sits inside a budget that shrinks every year, and every repair is weighed against the months of operation it consumes.

The spacecraft is now 24 billion kilometres from the sun, beyond the heliopause, still returning measurements of plasma density and magnetic field in interstellar space. Whether the other two instruments come back decides how much of that record continues, and the answer will arrive at the speed of light. What the repair leaves behind is a document: a map of where every block of software now lives in the subsystem's memory, and a tested route around a piece of hardware that no longer works. The next failure will be met the same way: move the code, work around the hardware, send the patch, wait two days for the answer.
