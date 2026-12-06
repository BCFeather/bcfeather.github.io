---
slug: "a-quantum-key-crosses-the-city-without-trusting-the-boxes"
title: "A quantum key crosses the city without trusting the boxes"
date: "2022-07-27T11:15:00+08:00"
categories: [science]
description: "A key distribution system that certifies its own devices through entanglement delivers secret bits between distant users without assuming that the hardware behaves."
---

Quantum key distribution promises secrecy that rests on physics, and most implementations rest on assumptions about the detectors that an attacker could violate. A device-independent protocol removes those assumptions by testing a Bell inequality, which certifies that the devices are quantum and that no third party knows the outcome. The new experiment runs such a protocol between distant users.

A source produces pairs of entangled photons and sends one to each user, and each user measures with a setting chosen at random after the photons have left the source. Closeness in time is what forbids the source from learning the settings, and the authors build the timing to achieve it. The timing is the engineering that makes the protocol meaningful.

A Bell test on its own does not produce a key, because the settings used for the test have to be revealed and the outcomes are public. The protocol therefore alternates between rounds that test and rounds that generate, and the security argument combines the two. The fraction of test rounds is a parameter that trades security against rate. A test round that is chosen after the photons leave is a round that the source cannot anticipate.

Between two locations the authors report a positive secret key rate between two locations in a city, with the loss and the noise of a deployed fibre link. The rate is low by the standards of a conventional system, and the point is that it comes with fewer assumptions. A slow key with a strong argument is worth more than a fast key with a weak one, at least for the demonstration.

A Bell test has to close several loopholes, and they include the detection loophole, which requires that enough photons be detected for the sample to be fair. The authors report their efficiency and show that it clears the threshold, and they discuss the locality loophole and how the timing closes it. Each loophole is addressed explicitly rather than waved away.

Scaling to a network is the hard part, because loss grows with distance and a Bell test needs both photons to arrive. The authors discuss quantum repeaters as the route and note that the memory requirements are demanding. Their experiment is a node in a future network and not the network itself, and they frame it that way. A network of links is the target, and each link has to clear the same thresholds that this one cleared.

Practical value today is limited and the conceptual value is large, since the experiment shows that a cryptographic guarantee can be delivered by hardware that nobody has to trust. That property matters for settings where the equipment is supplied by a competitor or sits in an unguarded room. The authors end with the applications they consider realistic within a decade, and they are modest ones that a hospital or a bank could plausibly buy.

