---
slug: "brain-predicts-speech-at-several-timescales"
title: "The brain predicts speech at several timescales at once"
date: "2023-03-03T11:15:00+08:00"
categories: [science]
description: "fMRI recordings from 304 people listening to stories show that brain responses map onto language-model predictions spanning multiple timescales, with frontoparietal cortex handling the longer-range forecasts, the authors report in *Nature Human Behaviour*."
---

Large language models generate fluent text by predicting the next word, yet they still miss the contextual and long-range structure that human listeners use. Predictive coding offers a possible explanation: the brain may run a hierarchy of forecasts, from the next phoneme to the gist of a paragraph, rather than a single local prediction. Testing that idea requires a way to compare model predictions with measured brain activity across many timescales, and the study supplies that comparison at scale.

In *Nature Human Behaviour* in March 2023, the authors analysed functional magnetic resonance imaging signals from 304 participants who listened to short stories. They first confirmed that activations from modern language models map linearly onto the brain responses to speech, then tested whether enriching the models with predictions that span multiple timescales improves that mapping, and finally asked where in the cortex the longer-range predictions are represented.

The central result is that multi-timescale predictions explain brain activity better than next-word prediction alone. The improvement is organized spatially: frontoparietal cortices encode higher-level, longer-range and more contextual representations, while temporal cortices carry the shorter-range and more local predictions. The gradient matches the hierarchy predictive coding theory predicts, with the association cortex integrating over longer windows than the sensory regions that first receive the speech signal.

The design makes the comparison credible because the same stories and the same model features are used across participants, and the mapping is evaluated against held-out data rather than fitted to the same observations. The authors separate the contribution of timescale from the mere addition of more model features, so the gain is attributable to the span of the predictions rather than to extra parameters. The cortical gradient is also consistent with prior work on language and context, which gives the result external support even though the experiment is observational.

These data do not prove that the brain literally implements the language model's algorithm, since a linear mapping between model activations and fMRI signals can arise from shared statistical structure without the cortex running the same computation. fMRI has coarse temporal resolution and cannot resolve the fast sequence of predictions within a sentence, and the stories are controlled stimuli rather than natural conversation. The sample is also drawn from listeners in a particular language and cultural setting, so the hierarchy may differ for other languages or for speech produced in noisy environments.

Direct neural recordings with finer temporal resolution, and experiments that perturb specific prediction levels, would settle whether the hierarchy is causal and how the levels interact. For artificial intelligence, the result suggests that models trained on several timescales rather than only the next token may better match human processing, although matching brain signals is not the same as matching language ability. The next step is a model that predicts at multiple scales and is tested on comprehension and generation, not only on its correlation with imaging.
