---
slug: "learning-with-dendrites-trades-multiplication-for-order"
title: "Learning with dendrites trades multiplication for order"
date: "2022-11-30T14:00:00+08:00"
categories: [science]
description: "A proposal replaces weighted synaptic multiplication with ordered inputs on branching dendrites, arguing that the arrangement avoids the thermal wall that limits three-dimensional stacks of multipliers."
---

A neural network multiplies numbers, and the number of multiplications doubles every two months. The number of multipliers that a chip can hold doubles every two years. The gap is the reason for the interest in new architectures. The author proposes to move the computation from the synapse to the dendrite. A dendrite orders its inputs and it does not weight them precisely. A multiplier that sits idle still leaks current, and the leakage is a floor on the energy per operation. A dendrite that routes a signal has no such floor, since a switch that is off draws almost nothing.

A synapse in the proposal is a switch that routes a signal to a branch. A branch sums the signals that arrive on it. A sum is cheaper than a multiplication. The author argues that a tree of branches can compute a function. The precision comes from the order and not from the weight. A branch that sums eight inputs can represent a pattern of eight bits, and the pattern is the key. A tree of three levels can address a thousand patterns, and the author computes the capacity.

A dendritic tree can implement a lookup, since the pattern of inputs selects a branch. A selected branch fires and the others do not. The computation is a comparison rather than a product. A comparison costs less energy. The author estimates the saving. A lookup that returns a stored value is a memory and not a computation, and the author argues that learning can be cast as a lookup.

A thermal argument is the motivation, since a three-dimensional stack of multipliers cannot shed its heat. A dendrite that switches costs little and it generates little heat. The author computes the energy per operation. A number that is orders of magnitude lower is the claim. A stack of twenty layers would dissipate more heat than a package can move, and the author gives the number. A liquid cooling loop would remove the heat and it would add a pump and a radiator to the system.

Learning is the second part, and a network of this kind would be trained by choosing which branches exist. A branch that is added changes the function. The author describes a training rule. The rule is not yet demonstrated at scale. A rule that adds a branch when an error occurs is a growth rule, and the author sketches the analysis.

A perspective is what the proposal is and not an experiment, and the author is explicit. A biological dendrite is the inspiration and it is not a blueprint. A silicon implementation would need a device that switches and holds. The author names the candidates. A device that holds a state without power is the memristor, and its endurance is the open issue.

Trajectory of the industry is what the argument concerns, and a change of primitive is a large bet. A community that builds on the multiplication would have to change. The author makes the case for the change.

