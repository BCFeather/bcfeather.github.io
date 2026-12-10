---
slug: "no-attribution-method-can-be-trusted-to-explain-a-neural-network"
title: "No attribution method can be trusted to explain a neural network"
date: "2024-01-23T09:03:00+08:00"
categories: [technology]
description: "For any attribution method that is complete and linear, including integrated gradients and Shapley values, there are models on which the explanation is no better than random guessing, and repeated model evaluations often do better."
---

Feature attribution is the standard answer to the question of why a model produced an output. A method assigns a score to each input feature, the scores are plotted as a heat map, and the heat map is offered as an explanation. Hospitals, banks and regulators have built review processes around these plots. A heat map persuades because it is detailed, and detail is what a reader mistakes for evidence.

A paper in the *Proceedings of the National Academy of Sciences* on 5 January proves that the plots cannot carry that weight. The authors show that for moderately rich model classes, a class that includes essentially every neural network in use, any attribution method that is complete and linear can fail to beat random guessing at inferring model behaviour. Integrated gradients and Shapley additive explanations are both complete and linear. The proof does not require a badly trained model, and a well-fitted network is covered by the same construction.

Completeness is the axiom that the scores add up to the output, and linearity is the axiom that the method behaves sensibly on combinations of inputs. Both are properties practitioners ask for, and the theorem says that satisfying them guarantees nothing about whether the explanation tracks the model. The axioms were introduced to rule out methods that contradict the model, and the theorem shows that obeying them buys nothing.

The failure is constructive. For any such method the authors build a model and an input where the attribution is arbitrary with respect to the feature that actually drives the prediction, and the construction is not exotic. A spurious correlation learned from a dataset is enough, and spurious correlations are what an explanation is usually called in to find. A spurious feature is usually a shortcut the model found in the training data, such as a hospital tag on an image of a lesion.

Their alternative is unglamorous. Once an end task is defined, such as identifying a spurious feature or supporting a recourse claim, repeated model evaluations answer it more reliably than a single attribution pass. Perturb a feature, watch the output move, and average over many perturbations. The method is slower and it is honest about what it measures.

The framing shift is the paper's contribution. An explanation without a stated end task cannot be evaluated, and a method that cannot be evaluated is a picture rather than a measurement. Regulators who require explanations would do better to require the end task and the test that goes with it. A regulator who writes an explanation requirement into law has written a requirement that cannot be met as stated.

None of this makes attribution useless as a debugging aid. A heat map that looks wrong is a reason to look closer, and a practitioner who treats it as a prompt has lost nothing. The claim is about the inferential step from picture to conclusion, and that step is where the compliance argument lives.
