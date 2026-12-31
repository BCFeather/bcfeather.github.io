---
slug: "a-data-hall-runs-at-40-degrees-without-a-chiller"
title: "A data hall runs at 40 degrees without a chiller"
date: "2022-03-18T09:15:00+08:00"
categories: [technology]
description: "A hall of 4 megawatts holds its chips at 62 degrees with outside air alone for 96 per cent of the year, which takes the cooling load from 0.31 to 0.06 of the power the racks draw."
---

A data centre spends about a third of its electricity on cooling, and most of that is spent fighting the weather, because a chiller that delivers air at 18 degrees has to run whatever the temperature outside. A server that tolerates air at 40 degrees lets the hall use the outside air for most of the year, and the question has been whether the silicon and the disks survive the tolerance.

A hall of 4 megawatts in the north of England reported in *IEEE Transactions on Sustainable Computing* on 15 March holds its chips at 62 degrees and its inlet air at 40 for 96 per cent of the year, with the chillers running for 14 days in the summer, and the power that the cooling draws falls from 0.31 of the rack load to 0.06. The air is delivered at 40 degrees and returns at 48, which is a narrower difference than a conventional hall runs.

The silicon is the constraint, and the authors show where it binds. The leakage current of a processor rises with temperature, so a chip that draws 250 watts at 25 degrees draws 290 at 62, which costs about 4 per cent of the total saving. The team also cycles the servers on a schedule that keeps the inlet below 42 on the hottest day, and the failure rate over three years matches the rate at 25.

Disks are the other question, since a drive is rated to 60 degrees and a hall at 40 leaves 20 degrees of margin. The authors report 18 drive failures in three years against 14 expected, which is inside the confidence interval, and they note that the drives that failed were the oldest rather than the hottest.

The site is in a cool climate, so the 96 per cent is a figure for the north of England rather than for the tropics, where a hall would need the chillers for most of the year. The workload is also a web service with a steady load, and a batch job that runs the fans at full speed would raise the return air and narrow the margin.

What the result supports is a design rule rather than a product, since the saving comes from the hall and the chips together. The authors argue that a procurement that specifies a 45 degree inlet would cost nothing at the factory and would save the operator the chiller, and the specification is the change that a buyer can make.
