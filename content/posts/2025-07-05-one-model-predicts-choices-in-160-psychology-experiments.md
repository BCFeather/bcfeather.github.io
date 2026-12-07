---
slug: "one-model-predicts-choices-in-160-psychology-experiments"
title: "One model predicts choices in 160 psychology experiments"
date: "2025-07-05T14:40:00+08:00"
categories: [society]
description: "Fine-tuned on trial-by-trial data from more than 60,000 participants making over ten million choices, Centaur predicts held-out behaviour better than existing cognitive models and generalizes to new tasks and cover stories."
---

Cognitive psychology has produced hundreds of small theories, each fitted to the experiments of one laboratory. A theory that predicts behaviour in a new experiment is rare, and a single model that predicts across many experiments has been the field's ambition for decades. The alternative has been one model per paradigm, compared on a task they were all designed for, which is a comparison of fits rather than of theories.

Centaur, reported in *Nature* on 2 July, is a language model fine-tuned on Psych-101, a dataset of trial-by-trial records from more than 60,000 participants making over ten million choices in 160 experiments. Each experiment is expressed in natural language, so the model reads a description of the task and a history of choices and predicts the next one. Expressing an experiment as text is what lets one network read a stroop task and a bandit task with the same weights.

Prediction of held-out participants is better than that of existing cognitive models, which are fitted per experiment and encode a specific mechanism. That comparison is the fair one, because a per-experiment model has the advantage of a tailored structure. Outperforming a fitted model on its own experiment is the harder test, because the fitted model has the correct functional form built in.

Generalization is the stronger claim. The model transfers to cover stories it has not seen, to structural modifications of familiar tasks, and to entirely new domains, which suggests it learned something about how people respond to incentives rather than the surface form of 160 questionnaires. A cover story is the narrative wrapper around a payoff matrix, and a model that transfers across cover stories has separated the structure from the words.

Internal representations move towards human neural activity after fine-tuning, which is a check that the model is not merely matching input-output statistics. Alignment with brain data is a weak test on its own, and it is a meaningful one when it appears without being trained for. Fine-tuning moves the representations without any objective that mentions the brain, which makes the alignment a prediction rather than a fitted result.

Their case study uses the model to generate and test a hypothesis, which is the use that would justify calling it a theory rather than a predictor. A model that predicts and cannot explain is a benchmark. A model that generates a hypothesis and then predicts the outcome is doing what a theory does, and the case study is the attempt to show it can.

The obvious objection is that the model may have memorized the literature. Psych-101 is drawn from published experiments, and a language model has read the papers, so held-out participants from a known experiment are not held-out experiments. The authors address it with new experiments and with modifications, and the defence is only as strong as those tests. A cognitive science that uses such models will need a norm for what counts as an unseen task, and the paper is an argument that the norm is worth building. Psych-101 is drawn from published experiments and a language model has read the papers, so the contamination risk is structural and not incidental.
