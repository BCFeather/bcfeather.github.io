---
slug: "two-hours-of-human-corrections-teach-a-robot-to-assemble"
title: "Two hours of human corrections teach a robot to assemble"
date: "2025-08-21T09:25:00+08:00"
categories: [technology]
description: "A human-in-the-loop reinforcement learning system learned precise assembly, dynamic manipulation and two-arm coordination in one to two and a half hours of real training, doubling task success and running 1.8 times faster."
---

Industrial robots are precise because their world is arranged for them. A part arrives in a fixture at a known pose, and the program repeats a motion that a human designed. A robot that repeats a motion is automation, and a robot that corrects a motion is another category. The remaining manual work needs the second. The gap between the two is where most factory labour still sits.

The tasks that remain manual are the ones with variation. A cable that lands slightly rotated, a peg that needs a wiggle, two arms that must hand an object over without dropping it. Imitation learning addresses variation and needs demonstrations. Reinforcement learning can discover the correction and needs millions of attempts, which a real robot cannot afford. Variation is why the tasks are still manual. A fixture removes variation and costs money for every part.

A system reported in *Science Robotics* on 20 August puts a human in the loop. Demonstrations initialize the policy, a person corrects it during training, and a sample-efficient algorithm turns the corrections into updates on the real robot. Demonstrations give a starting policy and reinforcement learning improves it. The combination is what makes real-world training affordable.

Training took one to two and a half hours per task. That is the number that matters commercially, because a cell that is offline for a day is a cell that is not paying for itself. A human correcting the policy is a supervisor rather than a teleoperator. The person intervenes when the robot is wrong and otherwise watches. A correction is a scalar judgement that the policy was wrong, and learning from it needs no reward model.

Results are a doubling of task success against the baselines, near-perfect success on several tasks, and execution 1.8 times faster. Speed comes from a policy that reacts rather than from a program that waits. Two hours is short enough to retrain a cell between product runs. That is the economic argument, and it is stronger than the success rate.

Tasks were chosen to reflect industrial tolerance, with small but critical variation in initial placement. That is a harder test than a benchmark with randomized object poses and a more honest one. The speed gain comes from reacting to the object rather than from following a trajectory. Reaction is what a feedback policy buys.

Safety during learning is the unaddressed problem. A human standing beside a moving arm is a human in the workspace, and the paper's contribution depends on a setup in which corrections are safe to give. Industrial tolerance is measured in tenths of a millimetre. A benchmark that tolerates a centimetre is not testing assembly. Assembly, dynamic manipulation and two-arm coordination were all learned with the same recipe. A person inside the workspace changes the safety case. Collaborative robots are force-limited, and a fast arm is not. The paper reports no injury and no near miss, which is not the same as reporting that none occurred.
