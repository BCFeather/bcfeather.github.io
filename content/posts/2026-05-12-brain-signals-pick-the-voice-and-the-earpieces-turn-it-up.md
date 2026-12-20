---
slug: "brain-signals-pick-the-voice-and-the-earpieces-turn-it-up"
title: "Brain signals pick the voice and the earpieces turn it up"
date: "2026-05-12T09:10:00+08:00"
categories: [technology]
description: "A closed-loop brain-computer interface reported in *Nature Neuroscience* reads which of two conversations a listener is following from intracranial recordings and amplifies that voice in real time, and a group of 40 people with hearing loss preferred the result."
---

Hearing aids amplify what reaches the ear, and the ear does not know which of six voices at a table the wearer cares about. Auditory attention decoding has promised for a decade to supply that missing instruction, and a study in *Nature Neuroscience* on 11 May shows it working in a closed loop, at speed, on people. The underlying problem has a name, the cocktail party effect, and it has defeated engineers since the 1950s.

Nima Mesgarani's group at Columbia worked with four patients who already had electrodes implanted in auditory cortex for epilepsy monitoring, which offers resolution that scalp recordings cannot. Each listened to two competing conversations while the electrodes recorded, and a model reconstructed the envelope of the speech the patient was following. Intracranial electrodes read the auditory cortex directly, which is the cleanest signal anyone has, and clinical monitoring gave the team several days of access.

The reconstruction drove the audio directly: the system compared the attended pattern with the two streams and adjusted the level of one against the other, a few seconds behind the listener's attention. The quantity being adjusted is the ratio of target to masker, the number an audiologist would set by hand at a fitting appointment and never touch again. Nothing was pre-programmed, and the loop closed on the brain's own signal.

Four subjects is a small number, so the team added a listening test. Forty people with hearing loss heard the same recordings with the system on and off, and preferred the on condition strongly, with a large effect size and a p value well below the conventional threshold, while scoring better on intelligibility. The gain was bigger for them than for the normal-hearing patients, which makes sense: the task was harder, so there was more room for help. Replaying recorded audio to a second group is the usual way to check whether a closed-loop result survives ears that actually need it.

Effort fell too, at least where it was measured. Pupil size, a standard proxy for listening strain, shrank in the two participants who were monitored, though two subjects is thin evidence for a physiological claim, and all four patients preferred the system on for most of the trials.

The obstacle to a product is not the algorithm. Intracranial electrodes are a research instrument, and the decoding needs a signal that only they provide; ear-canal or scalp recordings are noisier and slower, and the few seconds the loop takes are already at the edge of what conversation allows, since a reply that arrives late is worse than a reply that is dim. ARPA-H has put money into the problem, with a programme aimed at devices that read and stimulate the auditory pathway, which suggests the agency thinks the gap is closable. Whether it closes in five years or fifteen is a different question, and the answer depends on electrodes as much as on models.
