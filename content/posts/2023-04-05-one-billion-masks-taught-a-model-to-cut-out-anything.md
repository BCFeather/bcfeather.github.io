---
slug: "one-billion-masks-taught-a-model-to-cut-out-anything"
title: "One billion masks taught a model to cut out anything"
date: "2023-04-05T23:30:00+08:00"
categories: [technology]
description: "Meta released a segmentation model on 5 April trained on 1.1 billion masks over 11 million images, built so that a click or a box is enough to isolate an object it has never seen."
---

Meta's research group released a segmentation model on 5 April, together with a dataset of 1.1 billion masks spread over 11 million images, and published both under a permissive licence. The model takes a point, a box or a rough mask as a prompt and returns the outline of the object under it. A browser demo and a set of calls for a notebook shipped with it, which is the distribution pattern research groups had begun to use to get a model used before it is reviewed.

Scale of annotation is the engineering problem here, because a segmentation label is expensive when a person traces the boundary, and the team built a loop in which a model proposed masks, annotators corrected them and the corrected set trained a better proposer. Human effort went into verification rather than drawing, which is how the count reached a billion.

Generality is the claim that separates it from the segmentation networks of the previous decade, since a network trained on a fixed list of categories can only cut out what the list contains.

Nothing in the release attaches a category to a mask, since there is no semantic head and no attempt to say what a region contains, which means the system will segment a region that a person would call part of something else. The user's click decides the answer as much as the image does.

Licensing is where the release departs from the pattern of that year, since the weights and the code were published for commercial use in contrast to the research-only terms attached to several language models in the same months. That choice signals a tool built as infrastructure for other products rather than as a demonstration.

What the dataset does not carry is a check on quality at the tail. A billion masks generated through a machine loop inherit that loop's mistakes, and the paper reports the rate at which annotators accepted proposals rather than the rate at which the accepted masks are correct, which is the number a group building a medical or industrial pipeline would need. The paper also reports failures on fine structures such as hair and on objects that occupy a few pixels, which is the range a laboratory working on histology would notice first.
