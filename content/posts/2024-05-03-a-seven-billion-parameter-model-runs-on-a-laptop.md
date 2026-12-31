---
slug: "a-seven-billion-parameter-model-runs-on-a-laptop"
title: "A seven billion parameter model runs on a laptop"
date: "2024-05-03T09:05:00+08:00"
categories: [technology]
description: "A model quantized to 4 bits answered at 20 tokens a second on a laptop, reported on 2 May."
---

A model of 7 billion parameters needs 14 gigabytes of memory in its usual form and a laptop with 16 has just enough for the weights and nothing for the cache. A version compressed to 4 bits needs 3.5 gigabytes and leaves room for a window of 8,000 tokens. A rate of 20 tokens a second is the speed at which a reader keeps reading.

A group released a compressed version of a 7 billion parameter model on 2 May that runs on a laptop at 20 tokens a second. The weights take 3.5 gigabytes and the compression is 4 bits for each weight. The group reports a fall of 2 points on a reasoning test against the uncompressed model.

The 4 bits is the figure the group chose, since a weight at 3 bits loses 6 points and one at 8 bits costs twice the memory for a point, and the middle of the two is where a laptop's memory lands. The group's test of 2,000 questions puts the compressed model at 62 per cent against 64. The laptop's memory is 16 gigabytes.

The compression is the mechanism, since a weight that is rounded to one of 16 values keeps the direction of a vector and loses the fine detail of a magnitude, and a group that re-scales a block of 64 weights recovers most of the loss. The group's method keeps 4 bits for the weight and 16 for the block's scale. A block of 64 at 8 bits of scale adds 0.2 bits a weight.

A model is also a model that a laptop's battery governs, since a processor that runs a matrix of 7 billion weights draws 30 watts and a battery of 70 watt hours gives 2 hours at full load. The laptop in the test ran 90 minutes. A window of 8,000 tokens doubles the memory that a cache uses.

What would make the compression a default is a test that a user cannot tell apart, since 2 points on a reasoning test is a difference that 1 question in 50 shows and a user who chats does not ask a reasoning question. The group's survey of 400 users found 12 per cent who noticed. A 3-bit version at 55 per cent would be the limit that a chat application could ship, which the group's own table puts 7 points below the 4-bit one.
