---
slug: "a-glasses-free-3d-screen-holds-its-view-over-a-hundred-degrees"
title: "A glasses-free 3D screen holds its view over a hundred degrees"
date: "2025-11-26T16:30:00+08:00"
categories: [science]
description: "A light-field display called EyeReal keeps full parallax beyond a hundred degrees of viewing angle at high-definition resolution and over fifty hertz, work that sidesteps the space-bandwidth trade-off with deep learning."
---

Three-dimensional displays without glasses have been promised for a decade and delivered in shop windows, where the viewing angle is narrow and the resolution is low. The limit is the space-bandwidth product, which forces a choice between a large screen and a wide angle. Head tracking is the enabling technology, since a display that knows the eye positions can allocate resolution where it is needed. A hundred degrees is the angle at which two seated viewers can share a panel, and the specification is chosen for that use. The study is reported in *Nature* on 26 November.

Holographic displays spend their budget on the wavefront and end up small, and automultiscopic displays spend theirs on many views and end up narrow. Both remain inside the product, and the paper argues that the product can be spent more efficiently rather than enlarged. A panel with a hundred and twenty hertz refresh allows the view to be updated quickly enough for a moving observer. Deep learning enters as a solver rather than as a prior, and the network is trained on the physical model of the panel.

EyeReal models the binocular view explicitly and optimises the light field for each eye in real time with a deep-learning solver. A display that knows where the eyes are does not have to emit every view, and the saving is what pays for the angle. Crosstalk between views is the artefact that breaks a light-field display, and the paper reports it at the edge of the angle. A prototype at full parallax needs a panel with more pixels than a consumer display has, and the cost of that panel is the remaining barrier.

The specification is a seamless view beyond a hundred degrees, full parallax, 1,920 by 1,080 pixels and more than fifty frames per second, on a light-field delivery setup the authors describe as low cost. A seamless transition matters because a visible seam breaks the illusion more than a reduced angle does. A wide angle with a small sweet spot is the failure mode of earlier automultiscopic screens, and EyeReal is designed against it.

The trade-off is not eliminated, and the paper does not claim that it is. A wide angle with a fixed panel means fewer views per degree, and the optimisation fills the gaps in a way that a viewer accepts rather than a way that is physically exact. A display that is comfortable for several viewers at once changes the economics of a museum or a classroom installation.

Applications named are education, design and virtual reality, and the education case is the one where a shared screen at a distance is useful. A classroom of thirty people looking at one panel needs the wide angle more than it needs a headset.

What the work demonstrates is that a perceptual model can substitute for optical capability, which is a general strategy. The same argument is being made in microscopy and in radar, where the physics sets a bound and the reconstruction recovers part of it.
