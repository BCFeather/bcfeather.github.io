---
slug: "wireless-epidural-ecog-separates-imagined-from-executed-movement-into-orthogonal-dimensions"
title: "Wireless epidural ECoG separates imagined from executed movement into orthogonal dimensions"
date: "2026-03-31T10:40:00+08:00"
categories: [science]
description: "Neural signals from a tetraplegic participant with a wireless epidural electrocorticography implant show that executed and imagined movements occupy partially overlapping subspaces, and orthogonal condition-specific dimensions decode both even when they occur together, *Nature Communications* reports."
---

The brain runs several motor programmes at once, and a brain-machine interface must read one without mistaking it for another. Performance degrades when a user performs a concurrent task or keeps moving while issuing a command. Latent representations are the proposed solution, since a decoder can work in a subspace rather than in the raw signal. A decoder that reads raw signal cannot separate two programmes that overlap in the same cells. Epidural placement is less invasive than intracortical arrays, and it trades resolution for safety.

The authors recorded from a tetraplegic individual with partial residual motor function who had a wireless epidural electrocorticography device implanted. They adapted dimensionality reduction to separate the subspaces that executed and imagined movements occupy, and analysed the frequency bands that contribute to each. The paper appeared in *Nature Communications* on 31 March. Frequency bands carry different information, which is why a band-resolved projection is needed. Shared variance is the interference term, and removing it is what orthogonality accomplishes.

Execution and imagery span partially overlapping subspaces in mesoscale neural signals. Identifying orthogonal, condition-specific dimensions enables successful decoding of executed and imagined movements, including when they happen simultaneously. Residual movement is an unusual feature of this participant, and it may help the decoder.

Overlap is the problem a naive decoder faces, since shared variance makes two conditions look alike. Orthogonality is the solution, because a dimension that carries one condition and not the other can be read without interference. The frequency decomposition explains the overlap: different bands contribute differently to the two conditions, so a projection that mixes bands mixes the conditions. Wireless recording matters for a user who wants to move, since a cable confines the session. Two devices at once is the demonstration, and a natural movement alongside a command is the harder case. Projection is the operation, and it is what turns an overlapping signal into two readable channels.

One participant is a demonstration and not a cohort, and this person had residual motor function, which is not the typical tetraplegic case. Epidural recording sits outside the dura and sees a smoothed version of cortical activity. The decoder was trained on this individual, and a model that needs recalibration each session would limit use. Session-to-session stability is what decides whether the calibration is a one-off or a routine. A participant with no residual movement is the control that the study lacks.

Independent control of two devices is the application the result promises, and natural movement alongside a command is the harder version. Whether the orthogonal dimensions persist across days is the engineering question. A participant without residual movement would test whether the residual signal is doing some of the work. Latent subspaces are a modelling choice, and a different reduction could give a different separation. A decoder that needs a calibration session is a different product from one that works out of the box.
