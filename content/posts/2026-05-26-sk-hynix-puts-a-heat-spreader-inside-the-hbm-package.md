---
slug: "sk-hynix-puts-a-heat-spreader-inside-the-hbm-package"
title: "SK hynix puts a heat spreader inside the HBM package"
date: "2026-05-26T15:10:00+08:00"
categories: [technology]
description: "The memory maker has placed silicon cooling elements next to the die-to-die interface in its HBM packages, cutting thermal resistance by 30 per cent ahead of HBM5."
---

SK hynix has moved the cooling problem inside the package. The company's iHBM design embeds elements of an electrically insulating, thermally conductive silicon material in the strip where a high-bandwidth memory stack meets the processor, and reports that the arrangement cuts thermal resistance by 30 per cent. The announcement on 26 May named HBM5 as the first product family to use it.

The interface in question is the die-to-die physical layer, the row of connections that carries data between the memory's base die and the accelerator beside it. That strip generates more heat per square millimetre than the memory array itself, because it runs at the highest data rate in the package and sits beneath the stack, away from the lid. Conventional HBM takes heat out through the core die, an indirect route from a hot spot that is not on the way.

The new part provides a second path. A block of silicon is bonded into the interface area, conducting heat upwards to the lid without carrying current, so the memory keeps its electrical isolation while gaining a thermal shortcut. The company says the effect is a 30 per cent reduction in thermal resistance, and that the parts keep their operating margins at high temperature and high load.

Manufacturing is where the claim will be tested. The design uses the company's mass reflow moulded underfill process and wafer-level packaging, the same tools that build current stacks, and SK hynix says the parts fit existing system-in-package layouts with minimal redesign. If that holds, customers can adopt the thermal fix without re-spinning the board around the accelerator, which is the expensive part of any packaging change.

Demand gives the work its urgency. Each generation of HBM adds layers and speed, and both raise power density at the same interface. Memory makers have spent two years selling capacity that was committed before it was built, and the next contest is over which supplier can stack more layers without the stack cooking itself or the accelerator throttling beside it. Hybrid bonding is the other route under development, and the two approaches are not exclusive.

What the announcement does not contain is a date. There is no shipment schedule, no named customer, no yield figure and no price, and the 30 per cent figure is the company's own measurement on its own test vehicles. A thermal improvement that cannot be manufactured at volume is a slide, and the packaging record of the last three years suggests the gap between a demonstrated part and a shipped part is where most of these designs are lost.

For buyers of accelerators, the practical question is what the package does to sustained performance rather than to peak numbers. A memory stack that holds its bandwidth for longer under load changes the economics of an inference rack, and that is the figure to watch when HBM5 samples reach customers.
