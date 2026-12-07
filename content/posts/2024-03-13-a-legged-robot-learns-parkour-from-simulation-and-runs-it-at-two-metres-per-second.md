---
slug: "a-legged-robot-learns-parkour-from-simulation-and-runs-it-at-two-metres-per-second"
title: "A legged robot learns parkour from simulation and runs it at two metres per second"
date: "2024-03-13T20:00:00+08:00"
categories: [technology]
description: "A hierarchical policy that learns separate skills and a high-level selector crossed a consecutive obstacle course on real hardware at up to two metres per second, having been trained entirely in simulation."
---

A quadruped that walks on flat ground is a solved problem and a quadruped that vaults a wall is not. Agile navigation requires the robot to decide which skill a terrain demands, to execute it with a contact the robot cannot see, and to recover when the contact goes wrong. Each of those is hard on its own. The terrain that defeats a walking robot is usually a step or a gap, and both demand a motion the machine cannot abort halfway.

ANYmal parkour, reported in *Science Robotics* on 13 March, splits the problem in two. A set of low-level policies learns walking, jumping, climbing and crouching for particular obstacles, and a high-level policy selects among them and stitches the sequence together across a course. The hierarchy is what lets the navigator know what each skill can do. The low-level policies are trained with reinforcement learning in a simulator, and each one specialises in a family of obstacles.

Perception supplies the terrain estimate. A module was trained to reconstruct obstacle geometry from noisy and heavily occluded depth data, which is the condition a robot experiences when its own body blocks the view of the ground in front of it. Without that reconstruction, a jump is a guess. The reconstruction is trained against ground truth from the simulator, which is supervision a real robot cannot supply.

Everything was trained in simulation, which is the result that matters for cost. A policy that requires a real robot to fall ten thousand times is a policy that takes years and breaks hardware, and a policy trained on synthetic terrain transfers in weeks if the simulation is faithful enough. Transfer works because the simulator randomises friction, mass and sensor noise, so the policy learns to be robust rather than precise.

On hardware the robot crossed consecutive obstacles at speeds up to two metres per second, which is a jog rather than a walk. The sequence matters more than any single obstacle, since a vault that leaves the body in a bad pose for the next wall is a failure even when the vault itself succeeds. The high-level policy does the job a human operator would otherwise do with a joystick, and it runs on the robot at walking pace.

The method has no map and no expert demonstration, and it plans without a priori knowledge of the course. That combination is what separates a learned controller from a scripted routine, and it is the property that would let a robot enter a building it has never seen. A course of boxes is a benchmark rather than a workplace, and a construction site has loose material and edges that give way.

Failure modes remain. A surface that deforms, such as sand or a tarpaulin, is outside the training distribution, and a robot that has learned to trust its contact model will fall. The paper's course is made of rigid boxes, and the real world is not. The commercial case is inspection and rescue, where a robot must reach a place a person cannot and a drone cannot land.
