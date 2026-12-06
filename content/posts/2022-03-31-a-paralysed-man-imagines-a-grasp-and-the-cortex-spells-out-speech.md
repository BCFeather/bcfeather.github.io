---
slug: "a-paralysed-man-imagines-a-grasp-and-the-cortex-spells-out-speech"
title: "A paralysed man imagines a grasp and the cortex spells out speech"
date: "2022-03-31T18:35:00+08:00"
categories: [science]
description: "Electrodes over the grasp network of a tetraplegic patient decode both imagined hand movements and attempted speech, which suggests that one implant site can serve two brain-machine interface functions."
---

Brain-machine interfaces for paralysis have concentrated on the motor cortex, where the signals that drive a limb are strongest. Speech interfaces have concentrated on the ventral sensorimotor cortex, where articulation is represented. A patient who needs both would need two implants, and the surgery and the risk multiply. A site that carries both kinds of information would change the design. A patient who cannot move or speak needs one device that does both, and a second implant doubles the surgical risk and the hardware to be maintained.

Over several months of sessions with a chronic array, the authors recorded from the supramarginal gyrus, the ventral premotor cortex and the somatosensory cortex of a tetraplegic participant while he imagined grasping and while he attempted to speak. The grasp network is active during both, because the language system recruits it for the semantic and motor aspects of words. The recordings therefore contained information about both behaviours.

Decoding worked for both. A classifier trained on the grasp trials predicted the intended grasp type, and a decoder trained on the speech trials predicted words from the attempted vocalisation. The accuracy was lower than the best dedicated interfaces, and it was high enough to control a cursor and to produce a small vocabulary, which is the range that a communication device needs.

When the two decoders were compared channel by channel, the information is separable. The two decoders used overlapping but distinct sets of channels, and a combined decoder performed better than either alone. That means the same implant can serve both functions without one interfering with the other, which is the practical claim that the paper makes.

Given where the supramarginal gyrus sits between the somatosensory and language networks, the anatomy explains the overlap. The supramarginal gyrus sits at the junction of the somatosensory and language networks, and its activity reflects both the planning of a hand movement and the phonological content of a word. The authors show that the grasp-related and speech-related signals have different temporal profiles, which is how the decoders separate them.

Because a single participant cannot separate the implant from the rehabilitation that followed it, the limitations are those of a single participant with a chronic implant. The electrode array samples a small volume, the decoding is offline in part, and the participant's injury and rehabilitation history are unique. A second participant would test whether the site is generally useful, and the group is recruiting. An array that lasts for years and a decoder that adapts as the signal drifts are the two engineering problems that decide whether the approach reaches a clinic.

For the design of a clinical implant that has to justify a craniotomy, the result matters for the design of clinical interfaces. A single implant that restores communication and assistive hand function would be more acceptable than two, and the grasp network is accessible from a craniotomy that is already performed for other indications. The engineering that follows is about electrode longevity and about decoders that adapt as the signal changes.
