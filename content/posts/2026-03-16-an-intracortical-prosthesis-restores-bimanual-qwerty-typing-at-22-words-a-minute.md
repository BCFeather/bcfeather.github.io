---
slug: "an-intracortical-prosthesis-restores-bimanual-qwerty-typing-at-22-words-a-minute"
title: "An intracortical prosthesis restores bimanual QWERTY typing at 22 words a minute"
date: "2026-03-16T14:50:00+08:00"
categories: [science]
description: "An intracortical brain-computer interface decodes attempted finger movements into bimanual QWERTY typing, reaching 110 characters a minute, or 22 words a minute, in two participants with tetraplegia after calibration on as few as 30 sentences, *Nature Neuroscience* reports."
---

Communication is the function most patients rank highest after paralysis, and typing is the interface most people already know. Decoding keystrokes from cortex has been demonstrated, and the rates have stayed below what a familiar keyboard allows. Bimanual typing adds a second hand and a second stream of intended movements. Ranking communication first is what patients report, and it is why typing has been the target for decades. Cursor-based spellers are slow and tiring, and a keyboard is faster because the plan is already learned.

The authors built an intracortical brain-computer interface that provides bimanual QWERTY keyboard function using only attempted finger movements. Decoding was calibrated on as few as 30 sentences, and a 5-gram language model improved sentence decoding. Two participants in a clinical trial used the system, one with amyotrophic lateral sclerosis and one with spinal cord injury. The paper appeared in *Nature Neuroscience* on 16 March. A keyboard is a skill the user already has, which lowers the training burden compared with a novel interface. Thirty calibration sentences is short enough to fit into a clinical visit.

Typing speed is user-regulated and reaches 110 characters a minute, which corresponds to 22 words a minute. The rate is achieved with attempted movements rather than with a cursor and a dwell time. Two participants cover two different causes of paralysis, which is a start and not a generalization.

Attempted movement carries the intended keystroke, and the decoder maps cortical activity to a finger and a key. A language model then resolves ambiguity at the sentence level, which is the same principle a phone keyboard uses. Calibrating on 30 sentences is what makes the system usable without a long training session. User-regulated speed means the rate is chosen rather than forced, which matters for fatigue. A 5-gram model is a small language model, and it resolves ambiguity without a large compute budget.

Two participants is a demonstration and not a cohort, and both had residual movement or a stable cortical signal. The decoder is trained per person, and a model that must be recalibrated every session would limit daily use. The language model contributes to the measured rate, so raw decoding accuracy is lower than the words suggest. Sentence-level decoding is what turns individual keystrokes into text a reader can follow. Per-person training is the current practice, and session-to-session recalibration is the burden it creates. A rate that depends on the language model is a system number, and the decoder alone is the neuroscience result. Two participants also cannot separate an effect of the cause of paralysis from an effect of the implant.

A familiar keyboard matters because the skill transfers, and a patient who typed before paralysis keeps the motor plan. The next comparison is against a switching interface with the same language model. Long-term stability of the implanted array is the engineering question that decides whether the rate holds over years. The measured rate includes the language model, so the electrode array alone does less.
