---
slug: "cuttlefish-search-a-high-dimensional-skin-space-to-match-a-background"
title: "Cuttlefish search a high-dimensional skin space to match a background"
date: "2023-06-28T10:50:00+08:00"
categories: [science]
description: "Hundreds of thousands of images of camouflaging Sepia officinalis show that pattern matching is a meandering search through a high-dimensional skin-pattern space, and not a stereotyped switch between three fixed patterns."
---

A cuttlefish changes colour by expanding pigment sacs in its skin, and it does so within a second of seeing a new background. Millions of chromatophores are controlled by motor neurons in the brain, and the animal has no visual feedback from its own skin. A system with that architecture was assumed to run a fixed program. The neurons that drive the skin sit in the brain, and the brain receives no report from the skin that it drives.

That assumption had support. Images of camouflaged animals clustered into a few pattern classes, and the classes could be built from a small set of components. An animal that cannot see its own skin was thought to select a class and execute it, which would make the behaviour a reflex and not a computation.

Work published in *Nature* on 28 June treated camouflage as motion. Hundreds of thousands of images were captured while an animal moved from one background to another, and each image was placed in a space whose axes describe the pattern on the skin. A trajectory through that space is the behaviour, and its shape can be measured. A background is presented for a fixed interval, and the trajectory is sampled fast enough to resolve the accelerations within it.

That space turned out to be high-dimensional. Pattern matching is not a jump between classes, and it is a search that accelerates and decelerates repeatedly before it settles. An animal that overshoots and corrects is an animal that is steering without seeing where it is going, which means the steering signal comes from the background and not from the skin.

The components are flexible. Chromatophores covary in groups during a transition, and each group can be read as a pattern element with a size and a shape. The same element appears in different guises on different transitions between the same pair of backgrounds, so the implementation varies while the endpoint does not. A system that reaches one pattern through different combinations of elements carries redundancy, and redundancy is what a search can exploit.

Blanching provides the contrast. A startling stimulus lightens the skin directly and quickly, and the trajectory of that response is short and straight. Camouflage meanders and blanching does not, which suggests that one behaviour runs open-loop in a low-dimensional space and the other runs a search. Blanching answers a shadow, and a shadow requires an answer within a fraction of a second, which a search cannot supply.

The finding changes what a camouflage pattern is. A pattern is a point that an animal reaches by a path, and the path is part of the mechanism. For a field that has classified skins into categories, a behaviour that cannot be reduced to a category is a reminder that the classification was a description of endpoints. An animal that searches is an animal that computes, and that computation is a target for a model of the optic lobe.
