---
slug: "an-on-chip-photonic-network-classifies-letters-in-under-a-nanosecond"
title: "An integrated photonic network adds its layers in light and classifies a handwritten letter in 570 picoseconds"
date: "2022-06-04T10:03:00+08:00"
categories: [technology]
description: "Light passing through successive neuron layers performs the linear step optically and a photoelectric stage supplies the activation, giving image classification in under 570 picoseconds without an analogue-to-digital converter."
---

Digital accelerators spend most of their energy moving numbers between memory and arithmetic units, and the clock sets the pace of both. Optics offers a way around the movement, since light passes through a lens or a waveguide array and is summed in flight. The missing pieces have been an on-chip nonlinearity and a fabrication process that keeps loss low enough to cascade layers. A network that never converts light to electrons keeps arithmetic in the same medium as the data, which is the point of the exercise.

The chip takes an image on a pixel array and lets the light propagate through successive neuron layers. Each layer performs its linear step optically, with weights written into the phase and amplitude of the wavefront. Activation happens optoelectronically at the end of each layer, where a photodetector drives a modulator that shapes the next wavefront.

Classification of a handwritten letter completes in under 570 picoseconds, which is about one clock cycle of a fast digital processor. The figure covers the optical path and excludes the loading of weights, since the weights are fixed for the task. A uniformly distributed supply beam equalizes the output range across neurons, which is the trick that allows many layers to be stacked.

Two-class and four-class tasks reached accuracies above 93.8 per cent and 89.8 per cent. The letters come from a standard set, and the comparison is against software networks of similar depth. Accuracy at this level is not a record for image classification, and the interest lies in the latency and the absence of analogue-to-digital conversion. A four-class problem is harder than a two-class one, and the drop from 93.8 to 89.8 per cent is the cost of the extra distinction.

Removing the converter also removes the memory module that digital inference needs for weights, since the weights sit in the optical elements. That saves energy per inference and removes a bottleneck, and it also fixes the network at fabrication time. A chip that cannot be retrained has a narrower market than one that can.

Coherent light accumulates phase error as it travels, and every layer adds loss that must be made good by gain. The demonstrated depth is small, and scaling to a network with dozens of layers needs amplifiers that add no noise or asymmetry. Training such a chip in place is a separate problem, since the weights are physical structures.

The application that fits is inference at the edge, where a fixed task, low latency and a tight power budget meet. Cameras, medical patches and automotive sensors all want classification without a digital pipeline behind it. A chip of this kind would be designed for one task and shipped in volume, which is the economics of an application-specific part. A fixed optical network also has no cache to miss, so latency is set by the speed of light through the chip and nothing else.
