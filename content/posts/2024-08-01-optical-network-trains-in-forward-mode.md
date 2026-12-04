---
slug: "optical-network-trains-in-forward-mode"
title: "Optical network trains in forward mode without backpropagation"
date: "2024-08-01T09:20:00+08:00"
categories: [science]
description: "An optical neural network trains in forward-only mode, removing the need for a digital replica of the hardware, as reported in *Nature*."
---

Training a neural network has meant backpropagation, and backpropagation needs a model of the forward pass that is accurate in reverse. For an optical processor the requirement is heavier, because the model must reproduce diffraction, aberrations and detector response, and it drifts from the device as soon as the device exists. Training that depends on such a model is training that inherits its errors. A model that has to be rebuilt after every fabrication run is a model that no manufacturer will maintain.

Work reported in *Nature* on 1 August 2024 removes the reverse pass altogether. The authors train a diffractive optical network with a forward-only rule, in which a layer adjusts itself from the signals arriving at its own output rather than from a gradient handed down by the layer above. Two forward passes, one on data and one on a target-carrying signal, are enough to set each layer's phase mask. Each mask is set from the intensity reaching its own plane, so the rule is local in the sense that matters for optics.

Both properties that suit light follow from that structure. A forward-only rule stores no activations, so the network's memory is the device's own optical state, and it needs no differentiable propagation model, so a fabrication error is absorbed by the layer that suffers it instead of being mis-attributed to a layer three stages upstream. Error that a simulation would have blamed on an earlier layer is therefore absorbed where it actually occurs.

The demonstration is a set of image classification tasks run on a fabricated stack. Set against a network trained in simulation and then transferred to hardware, the on-device version recovered much of the accuracy that the transfer had lost, and the authors present that gap as the problem their method is built to close rather than as a new record. The comparison is against the transfer baseline, and not against an electronic network of the same depth.

Speed is the second claim, and it rests on the same economy. An iteration costs one pass through the optics, so the training loop's clock is the device's own latency rather than the simulation's, and the authors' comparison with model-based training puts the saving in the loop's structure rather than in any faster component. Latency per iteration is the device's propagation time plus the detector's readout, and nothing else.

What the paper does not show is scale. Its tasks are small images with a handful of classes, and convergence on a deep, wide network with millions of parameters remains untested; the authors also concede that their rule is not a drop-in replacement for every architecture, since some depend on the reverse pass for fine adjustment. Whether a forward-only network can be retrained in the field, after a lens shifts or a detector ages, is the test that would decide the approach's value. A network whose weights are physical phase masks cannot be copied onto a second device without retraining it.
