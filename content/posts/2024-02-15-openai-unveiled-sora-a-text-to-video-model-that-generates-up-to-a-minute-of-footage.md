---
slug: "openai-unveiled-sora-a-text-to-video-model-that-generates-up-to-a-minute-of-footage"
title: "OpenAI unveiled Sora, a text-to-video model that generates up to a minute of footage"
date: "2024-02-15T22:00:00+08:00"
categories: [technology]
description: "OpenAI introduced Sora on 15 February 2024 as a research preview of a diffusion transformer that turns text prompts into video clips of up to a minute."
---

OpenAI unveiled Sora on 15 February 2024, a text-to-video model that generates clips of up to one minute from a written prompt. The release was framed as a research preview rather than a general product launch, and the company published sample videos generated directly by the model without modification. The announcement placed Sora among a wave of text-to-video systems, but its stated length and its use of a transformer architecture set it apart from earlier diffusion models that produced shorter clips.

Sora is a diffusion model that begins with a frame of static noise and removes noise over many steps to form a coherent video. It also uses a transformer architecture, similar to the models behind ChatGPT, and represents video and images as collections of smaller data units called patches, analogous to tokens in a language model. The system can generate an entire video at once or extend an existing clip, and it can animate a still image or fill missing frames in a supplied video.

The model builds on the recaptioning technique used for DALL-E 3, in which highly descriptive captions are generated for training images so that the model follows text instructions more faithfully. OpenAI said Sora could maintain a subject's identity when it temporarily leaves the frame and could render camera movement and three-dimensional consistency as the viewpoint changes. The company presented the system as a step toward models that understand and simulate the physical world in motion.

The technical design treats video as a sequence of spacetime patches rather than independent frames, which lets the transformer model relationships across time and resolution. By predicting many frames at once, the model can preserve consistency over longer clips than frame-by-frame generation would allow. The same representation also supports different durations, aspect ratios and resolutions, because the patch representation is not tied to a single output size.

OpenAI was explicit about the model's limits. Sora could make physical errors, confuse cause and effect, and generate objects that change inconsistently across frames. The company said it would run red-teaming and safety testing before wider access. The preview was opened to a limited group of creators and researchers, and no general release date or pricing was given. The samples therefore demonstrated capability rather than a finished service.

Generative video's competitive focus shifted toward length, coherence and physical consistency, and other laboratories responded with comparable systems. The open question was whether the research preview could be made reliable enough for production use, since long clips still contained artifacts and the safety evaluation remained incomplete.
