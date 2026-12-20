---
slug: "an-exoskeleton-tuned-by-its-wearer-beats-one-tuned-by-a-model"
title: "An exoskeleton tuned by its wearer beats one tuned by a model"
date: "2024-09-25T17:20:00+08:00"
categories: [science]
description: "A Perspective in *Nature* argues that human-in-the-loop optimization, which measures the wearer's own performance while device parameters change, is the practical route to robotic devices that fit a person rather than an average."
---

A person on an exoskeleton changes how they walk, and the change is not captured by a model of the limb. A Perspective in *Nature* sets out a method for designing around that gap. A model of a leg is a model of an average leg, and a device built from it is tuned for someone who is not there. Clinical translation needs a procedure that a therapist can run, and a procedure of an hour is realistic. A device that a person tunes in a clinic is a device that arrives fitted, and fitting is half of the benefit.

Human-in-the-loop optimization treats the wearer as part of the objective, and parameters are varied while a physiological signal is measured. A measured objective replaces an assumed one. Metabolic cost can be measured with a mask and a gas analyser, and the measurement takes minutes per condition. Implantable devices face the same problem in a harsher environment, since tissue responds to stimulation over months.

The signal can be metabolic cost, muscle activity or a tracking error, and the choice of signal is the first design decision. A cheap signal allows more iterations. Muscle activity from surface electrodes is cheaper and faster, and a cheap signal permits a larger search. Prosthetic limbs are a third case, and a hand that a user tunes is a hand that fits that user.

An average wearer does not exist, so a device tuned on a cohort is a compromise for every individual in it. Personal tuning converts a population average into a personal optimum. An optimizer has to explore a space of torque profiles and timings, and a space of that size needs a strategy. The Perspective is a call for a shared protocol, and a shared protocol is what turns a trick into a method.

Research devices have gained substantial improvements in walking economy from this approach. A gain of that size from parameter tuning alone is the argument for the method. Bayesian optimization is the usual choice, and a Gaussian process surrogate is what makes a few dozen conditions informative. Optimization cannot fix a mechanism that is wrong, and the authors are careful to say so.

Optimization in a loop is expensive in time and in tolerance, and the Perspective treats the cost as part of the design. A method that ignores its own cost is not deployable. A person adapts within a session, so the objective is non-stationary, and a non-stationary objective is the open problem.

The approach also applies to implantable devices, where the interaction is with tissue rather than with a limb. A general framing is what makes a method travel between fields. The authors list open questions, including how the landscape of the objective behaves and whether it drifts as a person adapts. Adaptation is the hardest part of the problem. An exoskeleton that helps at one speed can hinder at another, and a multi-condition objective is harder to search.
