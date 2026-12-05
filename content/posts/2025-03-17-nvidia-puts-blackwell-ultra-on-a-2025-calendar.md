---
slug: "nvidia-puts-blackwell-ultra-on-a-2025-calendar"
title: "NVIDIA puts Blackwell Ultra on a 2025 calendar and Rubin on 2026"
date: "2025-03-17T20:49:00+08:00"
categories: [technology]
description: "At its March developer conference the company named three successive accelerators and raised the power a rack is expected to draw."
---

The keynote at GTC in March named the accelerators that will follow Blackwell, and the schedule is the message. Blackwell Ultra ships in the second half of 2025, Rubin in 2026, and Rubin Ultra a year after that, which is a cadence the company has not attempted before.

Blackwell Ultra raises the memory in each package and shifts the balance of the chip towards inference. Training a model rewards a large cache and a fast interconnect; serving one rewards bandwidth per unit of power, and the two designs are not the same. A rack of the new parts draws more than a kilowatt per accelerator, and the rack itself is becoming the unit that a customer buys. A package that holds more memory holds more of a model's weights, and a model that fits in one package avoids a network hop. A rack that draws a megawatt needs a coolant loop, and a coolant loop needs a building designed for one.

Rubin changes the memory technology rather than the arithmetic. The next generation pairs its compute with high-bandwidth memory from a different vendor and a new interconnect, and the company says the result doubles the tokens per second per megawatt on a large language model. A memory stack bonded to a compute die is the arrangement every vendor is now trying to copy. A new interconnect is a specification that software has to be written against, and the writing takes a year.

The power number is the constraint that a buyer cannot ignore. A data centre built for air cooling cannot host a rack that needs liquid, and the chillers and the piping are a construction project rather than a purchase order. Utilities are being asked for interconnection dates before the chips are ordered. A liquid-cooled rack is a product that a data centre operator buys as a system and not as a component. Utilities now ask for a load profile before they ask for a location, and the profile is the schedule.

Software is the other half of the announcement. A library that keeps a model's weights in a lower precision and a compiler that schedules communication between chips are the parts that turn a specification into a benchmark, and the company spends more on them than on the masks. A compiler that overlaps communication with arithmetic is the difference between a peak number and a delivered one. A kernel that keeps a matrix in a narrower format loses accuracy that has to be recovered somewhere.

Competition has moved to the same problem from a different direction. Custom accelerators built by the hyperscalers trade generality for efficiency on one workload, and an inference market that rewards a narrow design is one where the merchant chip has to justify its flexibility. A custom part that does one workload well is a part that a buyer can only use for that workload. A merchant part that does many workloads is a part that a buyer can resell, and the resale value is part of the price.

A roadmap is a promise about a factory. Whether the parts arrive on the named dates depends on packaging capacity that is booked years ahead, and every customer in the room knew it.
