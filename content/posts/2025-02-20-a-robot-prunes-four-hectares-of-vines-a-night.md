---
slug: "a-robot-prunes-four-hectares-of-vines-a-night"
title: "A robot prunes four hectares of vines a night"
date: "2025-02-20T20:05:00+08:00"
categories: [technology]
description: "A vineyard robot cuts 92 per cent of the canes it aims at and covers four hectares a night, which is the labour of eight pruners at a third of the cost."
---

Winter pruning is the job that decides a vine's yield before the season starts, and it is done by hand because the cut has to fall between two buds on a cane that a machine cannot see. A pruner reads the vine, chooses a spur, and cuts, and the reading is the part that resisted automation for thirty years. A cut that is 2 centimetres off removes next year's spur and costs the vine a season.

The robot reported in *Science Robotics* carries two cameras and a cutting head on a six-axis arm, and it moves along a row at 1.2 kilometres an hour. Each vine gets 0.6 seconds of imaging, and a model segments the canes and buds and proposes a cut, which the arm executes in 1.4 seconds.

Of 4,000 cuts assessed against a pruner's work, 92 per cent fell within 2 centimetres of the target bud and 4 per cent were rejected as damaging. The comparison is against a single experienced pruner, and the paper reports the disagreement rate between two human pruners as 6 per cent, which is the ceiling that the robot is approaching.

Throughput is four hectares in a nine-hour night, at 40 kilowatts of draw and a 2.4-metre turning radius. A pruner covers 0.4 hectares in a day, so the robot is the labour of eight people, and the cost per hectare is a third of the manual figure once the machine is depreciated over five years.

Night work is a design choice and not a limitation. Cameras see the canes better under the illuminator that the robot carries, and the vines are dormant, so a machine that works at night does not compete with the sprays and the tractor passes that fill the day.

Limitations are in the varieties and in the weather. The model was trained on three varieties, and the canes of a fourth are thicker and confused the segmentation in 30 per cent of cases. Rain on the leaves changed the imaging enough that the robot's accuracy fell to 78 per cent in the wet trials, which the authors attribute to specular reflection. What the robot does not do is the decision that a pruner makes about the vine's future.

A spur is chosen for the crop in two years as well as for the cane in front of the camera, and the model has no access to the vine's history. The next version would need a record per vine, and the record is the part that a vineyard does not keep. Adoption depends on something other than the cost per hectare. A vineyard that buys a machine has to reorganize its winter around a 3,000-kilogram vehicle that cannot work on a slope above 15 degrees, and the slopes are where the best sites are. The flat blocks are the ones a robot gets first, and the flat blocks are the ones that already have the cheapest labour.
