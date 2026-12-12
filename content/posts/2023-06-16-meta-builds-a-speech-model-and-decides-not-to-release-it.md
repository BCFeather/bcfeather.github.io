---
slug: "meta-builds-a-speech-model-and-decides-not-to-release-it"
title: "Meta builds a speech model and decides not to release it"
date: "2023-06-16T17:45:00+08:00"
categories: [technology]
description: "Voicebox learns from fifty thousand hours of speech and can edit a recording mid-sentence, and Meta published the paper without the weights because it cannot yet keep the model from being misused."
---

Meta announced a speech model on 16 June that can imitate a voice from a few seconds of audio, edit a recording in the middle of a sentence and carry a speaking style from one language to another, and then said it would not release the model or its code. The paper and the audio samples went out instead.

Voicebox was trained on about 50,000 hours of recorded speech, drawn from audiobooks in several languages and from public English recordings, using a task that hides a stretch of audio and asks the model to fill it in. Because the training objective is infilling rather than transcription, the model learns what a voice sounds like in context, and at inference it can be handed a clip and asked to continue, replace or restyle what it hears without being trained on that speaker.

The demonstration that mattered was editing. A recording with a stumble in the middle could have the stumble cut out and the gap filled with speech that matched the surrounding prosody, which is the part of audio production that has always required the original speaker to come back to a studio. The same mechanism handled noise removal and style transfer, and the model handled six languages with a single network rather than one per language.

Meta's decision to withhold it was explained in the same post, and it is the more interesting document. The company said it could not yet build a classifier reliable enough to tell its output from a real recording, and that a voice cloning tool without such a detector would be a gift to anyone running a fraud or a disinformation campaign. It cited the risk of impersonating public figures and of fabricating statements in a voice that relatives would recognise.

That reasoning places the release policy in front of the capability, which is unusual for a research lab under pressure to ship. It also creates a gap that others will fill, since the method is described in enough detail to be rebuilt by a well-funded team, and the safeguards that Meta declined to build are the ones a smaller actor has no incentive to build either.

The near-term consequence is a race between synthesis and detection that the detection side is currently losing, run in an environment where a convincing imitation costs a few seconds of reference audio. Speech is the modality where that asymmetry bites first, because a phone call is still how people verify who they are talking to.