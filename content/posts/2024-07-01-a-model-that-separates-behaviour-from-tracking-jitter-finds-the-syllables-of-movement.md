---
slug: "a-model-that-separates-behaviour-from-tracking-jitter-finds-the-syllables-of-movement"
title: "A model that separates behaviour from tracking jitter finds the syllables of movement"
date: "2024-07-01T09:00:00+08:00"
categories: [technology]
description: "Keypoint-MoSeq treats jitter as noise and pose dynamics as signal, recovering behavioural modules without human labels in mice and fruit flies."
---

Pose estimation turned animal behaviour into a stream of coordinates. A camera records a mouse, a network finds its joints, and the output is a table of positions at 30 frames a second. The next step, deciding what the animal is doing, has remained manual and slow. A laboratory that records a thousand hours of video a week produces more coordinates than any person can watch.

Clustering the coordinates is the obvious approach and it fails in a specific way. Keypoint estimates jitter at high frequency, and a clustering algorithm reads the jitter as transitions between behaviours. The result is a segmentation with hundreds of states, most of them noise. The jitter comes from the estimator and not from the animal, and it grows when the camera is far away or the fur is dark.

Weinreb and colleagues built a generative model that separates the two. Keypoint-MoSeq assumes that an animal occupies a discrete behavioural state for a stretch of time and that the observed coordinates are that state plus noise. Fitting the model yields states, called syllables, with boundaries at the sub-second discontinuities in pose dynamics. The number of states is not fixed in advance, which is the property that makes the method portable. A state that lasts a tenth of a second and a state that lasts ten seconds are both allowed, which is what the fixed-window methods cannot do.

The method needs no human labels. It is trained on the keypoint data alone, which means it can be applied to a new species or a new arena without an annotator. The authors test it on mice in an open field, on mice interacting socially and on fruit flies. The training set is a few hours of video, and the model runs on a graphics card in a day.

On all three it outperforms the clustering methods that are currently used. It identifies transitions better, it captures the correlation between neural activity and behaviour better, and its classification of solitary and social behaviour agrees with human annotation more closely than the alternatives. Agreement with human annotation is the only ground truth available, and it is a weak one because annotators disagree with each other.

The model generalises beyond the syllable timescale. It finds fast sniff-aligned movements in mice and a spectrum of oscillatory behaviours in flies, structures that a fixed timescale would blur. The same framework recovers them because the state duration is learned rather than set by the analyst. Sniffing is fast and small, and a method that averages over a second cannot see it.

What the field gets is a standard preprocessing step. Behaviour becomes a sequence of discrete symbols that can be aligned to neural recordings, compared across animals and averaged across laboratories. The biology that follows depends on the syllables being real, and the paper's argument is that they are the ones an expert would mark. A shared vocabulary of syllables is what lets two laboratories compare a knockout with a wild type.
