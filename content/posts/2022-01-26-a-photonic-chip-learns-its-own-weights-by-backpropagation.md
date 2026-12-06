---
slug: "a-photonic-chip-learns-its-own-weights-by-backpropagation"
title: "A photonic chip learns its own weights by backpropagation"
date: "2022-01-26T13:39:00+08:00"
categories: [science]
description: "A deep network implemented in a physical substrate, from a photonic mesh to an analogue circuit, is trained in situ with backpropagation rather than with a separately trained digital model."
---

Deep learning is limited by energy as much as by data. Training a large model means moving numbers between memory and processor, and the movement costs more energy than the arithmetic. A physical substrate that computes with light or with analogue dynamics could avoid the movement, and the obstacle has been that such substrates cannot be trained with the algorithm that makes deep learning work. A substrate that computes in place removes the movement of numbers, and the movement is where the energy goes.

On three substrates that share nothing but a differentiable response, the authors show that backpropagation can be applied to a physical system if the system is described by a differentiable model and if the gradients are computed through that model. They demonstrate the idea on a photonic mesh of interferometers, on a mechanical network and on an electronic circuit, and in each case the physical parameters are updated in situ. The update rule is the ordinary one, applied to a differentiable description of the hardware.

The photonic demonstration is the most direct. A mesh of phase shifters and beam splitters implements a linear transformation, and the phases are the weights. The authors train the mesh on a classification task, and the accuracy approaches that of a digital model with the same architecture, which is the comparison that matters. An accuracy that matches a digital model of the same size is the comparison that a hardware paper has to make.

In the mechanical case, the mechanical demonstration shows that the idea is not specific to optics. A network of springs and masses responds to an input with a displacement that can be read out, and the stiffnesses are the weights. The authors train it to classify signals, and the training converges in a small number of epochs, which suggests that the optimization landscape is benign.

The electronic demonstration addresses the practical case. An analogue circuit with tunable conductances implements the same kind of linear map, and the authors train it in place. The advantage over a digital accelerator is that the multiply and accumulate happens in the physics, and the disadvantage is that the physics drifts with temperature, which the authors handle by retraining. A drift that can be corrected by retraining is a drift that costs energy and not accuracy.

Across a range of tasks that the authors chose for variety, the limitation is the differentiable model. A physical system is differentiable in principle if its response is smooth, and it is not differentiable where it saturates, which is exactly where a network spends part of its operating range. The authors characterize the regions where the model holds and where it fails, and they report the accuracy loss that follows.

For a data centre, the energy argument is the whole argument, the energy argument is the reason the field exists. A photonic mesh performs a matrix multiplication at the speed of light with an energy cost that is set by the modulators and the detectors and not by the number of operations. A network that is trained in situ and then runs in the same hardware avoids a conversion step, and the conversion is where a large part of the energy in a digital system goes.
