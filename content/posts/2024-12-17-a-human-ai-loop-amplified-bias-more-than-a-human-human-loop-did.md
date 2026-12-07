---
slug: "a-human-ai-loop-amplified-bias-more-than-a-human-human-loop-did"
title: "A human-AI loop amplified bias more than a human-human loop did"
date: "2024-12-17T09:00:00+08:00"
categories: [society]
description: "Across experiments with 1,401 participants, iterated interaction with a biased model amplified human judgement biases further than discussion with another person did, and participants underestimated the effect."
---

A model trained on human judgements inherits their biases, and a person who uses the model inherits them back. The loop has been described in theory and measured rarely, because measuring it requires watching the same person change across rounds. A recommender that learns from clicks and a clinician who accepts a suggestion are the same loop at different speeds, and the loop has a gain.

The experiments were reported in *Nature Human Behaviour* on 18 December, with 1,401 participants across a series of tasks covering perceptual, emotional and social judgements. Participants interacted with a model whose bias was known to the experimenters, and their judgements were measured before and after. The model's bias was set by the experimenters, which is how the study can attribute the change in participants to the model rather than to the task.

Amplification occurred, and it was larger than in a human-to-human version of the same loop. Two mechanisms produced the difference: the model amplified the bias more strongly per round, and participants weighted its output as if it were more objective than another person's. A human interlocutor is discounted as one opinion, and a system is treated as a measurement, which is the misclassification the loop exploits.

Unawareness is the part that makes the loop dangerous. Participants did not report feeling influenced to the extent that their judgements had moved, which means the correction that a person applies to a persuasive interlocutor is not applied to a system that presents itself as a calculator. The absence of reported influence is measurable, and it is the variable that predicts who will be moved the most.

Three domains were tested and the pattern held across them, which is the evidence that the effect is a property of the interaction rather than of one task. Perception, emotion and social judgement are the domains where a model's error is hardest for a user to check against the world. Perception, emotion and social judgement share a property that makes them vulnerable, which is that the correct answer is not available to the person judging.

Snowballing is the consequence for deployment. A small initial bias, internalised and fed back, becomes a large one over iterations, and the iterations are what a recommender or a diagnostic aid does millions of times a day. Feed a small error back through a loop with a gain above one and it grows, and the gain is what the experiments estimated.

The design implication is that a model used in a loop needs to be audited in the loop rather than on a benchmark, and that the user's estimate of their own independence is not a measurement of it. An audit on a static benchmark cannot see a loop, because the loop only exists in the interaction. A user's confidence in their own independence is not evidence of independence, and the study measured the gap between the two.
