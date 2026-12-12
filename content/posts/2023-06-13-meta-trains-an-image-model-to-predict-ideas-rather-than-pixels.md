---
slug: "meta-trains-an-image-model-to-predict-ideas-rather-than-pixels"
title: "Meta trains an image model to predict ideas rather than pixels"
date: "2023-06-13T18:30:00+08:00"
categories: [technology]
description: "The model forecasts abstract representations of the parts of a picture it cannot see, and Meta put the code and the weights out under a non-commercial licence."
---

Meta's research group released an image model on 13 June that is trained to predict what a hidden part of a picture means rather than what colour its pixels are, an approach its authors argue is cheaper and closer to how a system might learn about the world. Code and weights went out with the paper, under a licence that forbids commercial use.

The architecture, called I-JEPA, takes one large block of an image as context and predicts the representations that a separate encoder would produce for other blocks that it never sees. Because the target is a set of features rather than a patch of pixels, the model is not asked to spend capacity on texture, grain or the exact edge of a leaf, which is where a masked autoencoder spends most of its loss.

Training ran on a large collection of public images with a ViT-H/14 backbone, and the resulting encoder was tested by freezing it and training a small classifier on top. On ImageNet with only a fraction of the labels the model beat methods that reconstruct pixels, and it reached those numbers in a fraction of the training time, which the authors attribute to the fact that a feature target is easier to hit than a pixel target.

The work belongs to a line of argument that Yann LeCun has been making for several years, that a model which predicts in representation space can ignore detail that does not matter for a task and can therefore learn from less. Joint embedding architectures of this shape are the base on which his proposed world models are meant to sit, and I-JEPA is the first of them to be trained at a size where the claim can be checked.

Sceptics have two objections that the release does not settle. The first is that the evaluation is still a linear probe on a benchmark that rewards classification, so a model can look sample-efficient without being useful for anything else. The second is that predicting features produced by another network inherits whatever that network considers important, which moves the question of what matters one level back rather than answering it.

What the release does settle is access. Meta published the training code, the model weights and the evaluation scripts together, so the low-shot results can be reproduced without a cluster, and the non-commercial clause makes the boundary of that permission explicit rather than leaving it to a research licence to imply.