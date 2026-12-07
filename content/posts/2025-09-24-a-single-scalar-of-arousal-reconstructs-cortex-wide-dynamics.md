---
slug: "a-single-scalar-of-arousal-reconstructs-cortex-wide-dynamics"
title: "Pupil diameter alone reconstructs cortex-wide dynamics on a seconds timescale"
date: "2025-09-24T09:00:00+08:00"
categories: [science]
description: "Recordings from awake mice show that a low-dimensional manifold built from pupil diameter predicts the spatiotemporal pattern of neuronal calcium, metabolism and blood oxygen across the cortex."
---

Cortical activity fluctuates whether or not an animal is doing anything. The fluctuations are correlated across regions, they have a characteristic timescale of seconds, and the correlations are usually interpreted as communication between areas. A paper in *Nature* on 24 September offers a different reading, in which much of the pattern comes from one slow variable. A slow variable that organises the cortex would simplify a great deal of analysis and explain a great deal of correlation.

Arousal is the variable. Pupil diameter is a proxy for it, and the authors build a time-delay embedding from a pupil trace to reconstruct a low-dimensional nonlinear manifold. On that manifold they model the seconds-scale evolution of cortex-wide calcium imaging, metabolic imaging and blood oxygen, all recorded simultaneously in awake mice. A time-delay embedding reconstructs a dynamical system from one observed coordinate, which is what a pupil trace provides.

Reconstruction works, which is the surprising part. A single scalar and its history predict the spatiotemporal pattern of three different physiological signals across the dorsal cortex. If the pattern were the product of region-to-region signalling, a one-dimensional variable would not carry enough information to reproduce it. Three modalities responding to one scalar is the kind of redundancy that reflects either a real constraint or a shared artefact.

The framework then extends to public data. Behavioural and electrophysiological measurements from the Allen Brain Observatory map onto the same arousal manifold, which lets otherwise separate experiments be integrated into one generative model. Reuse of an existing dataset is not a new result, and it is a strong test of whether a manifold is real. Reuse of public data is a test a private dataset cannot provide, since the manifold has to survive a change of laboratory.

Reinterpretation is the claim that will be argued about. Spontaneous fluctuations have been read as evidence of regional communication, and this paper reads them as expressions of an organism-wide dynamical system on a timescale of seconds. Both readings can be true at once, and the paper's evidence is that the low-dimensional account is parsimonious. Parsimony is a virtue in a model and a weak argument in a dispute about mechanism.

Arousal is doing a lot of work in that sentence. The construct bundles wakefulness, attention, stress and locomotion, and a pupil trace is a proxy for the bundle rather than for any component. Whether the manifold tracks arousal itself or a correlate that happens to move with it is a question the design cannot settle. Pupil diameter also responds to light, to effort and to drugs, and each of those is a confound for the construct.

Practically, the implication is for anyone analysing cortical imaging. A regression that does not include arousal as a covariate will attribute its slow fluctuations to whatever else was measured. That is a common error and an easy one to make, since the pupil is cheap to record and rarely recorded. A cheap covariate that is rarely recorded is the kind of fix that spreads through a field once someone shows it matters.
