---
slug: "kolmogorov-arnold-networks-recover-the-laws-a-scientist-suspects"
title: "Kolmogorov-Arnold networks recover the laws a scientist suspects"
date: "2025-12-17T09:03:00+08:00"
categories: [science]
description: "A framework built around Kolmogorov-Arnold networks identifies relevant features, exposes modular structure and compiles symbolic formulas, recovering conserved quantities and Lagrangians from data."
---

A neural network that predicts well is a black box, and a scientist needs a formula. The gap between the two has produced a decade of work on interpretable models, most of it aimed at approximating a known equation rather than at finding an unknown one. Kolmogorov-Arnold networks are an attempt to close the gap by construction. An interpretable model is one whose parts a person can name, and a spline is a part with a shape.

A paper in *Physical Review X* on 17 December sets out a framework for using them in discovery. In a KAN the activation functions sit on the edges rather than on the nodes, and each edge learns a one-dimensional spline. A spline is a function a person can read, so a trained network is a collection of curves that can be inspected. Putting the nonlinearity on the edge rather than the node is the choice that makes the network readable.

Three jobs make up the framework. It identifies which features matter, it reveals which parts of the network interact as modules, and it compiles a trained network into a symbolic formula. The authors supply three tools to support the workflow: MultKAN with multiplication nodes, a compiler that turns formulas into networks, and a converter that renders any network as a tree. Compiling a formula into a network is how prior knowledge enters, and compiling back is how a hypothesis leaves.

Demonstrations are the kind of result a physicist would want. The models recovered conserved quantities, Lagrangians, symmetries and constitutive laws from data, which are the objects that make a theory compact. A conserved quantity is a strong test, since a wrong formula will not stay constant along a trajectory. A Lagrangian is a compact object, and recovering one from trajectories is a test a flexible model can fail.

Synergy runs in both directions. Scientific knowledge can be built into a network as structure, and a trained network can hand back a hypothesis that a scientist then tests. A pipeline that only extracts is a machine learning paper, and a pipeline that constrains and extracts is a tool for research. A constraint from physics is a prior, and a prior is what keeps symbolic regression honest.

A formula that fits and means nothing is the risk. Symbolic regression has a long history of producing compact expressions that describe a dataset and fail on the next one, and a spline is flexible enough to accommodate a coincidence. The paper's answer is physical constraint, which is the right answer and not a guarantee. A coincidence that fits four variables will often fail on a fifth, which is the test the examples imply.

Whether the approach scales past the examples is the open question. A law with four variables is a good target for a tree of splines and a law with forty is a different problem. The framework is a serious attempt at the interpretability problem, and the problem is older than the framework. Scaling to many variables is where a tree of splines becomes a forest, and the paper does not claim to have solved it.
