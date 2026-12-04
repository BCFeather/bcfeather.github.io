---
slug: "randomness-certified-by-a-quantum-processor"
title: "A quantum processor produces bits that a Bell test certifies as random"
date: "2025-04-10T09:35:00+08:00"
categories: [science]
description: "A computation run on a quantum device produces bits that a classical test can certify as unpredictable, a demonstration reported in *Nature* argues."
---

Random numbers are an input to cryptography and to simulation, and most of them come from an algorithm that is deterministic and seeded once. A seed that is known makes the stream reproducible, which is fine for a simulation and fatal for a key. What a user needs is not a stream that looks irregular but a guarantee about how it was made. A generator that cannot prove its output is unpredictable therefore leaves a gap that no amount of statistical testing can close.

A physical source is better in principle and harder in practice, because a source can drift, fail silently, or be compromised. What a user wants is not a source that looks random but a proof that the output cannot be predicted, and that is the claim the group makes in *Nature*, 10 April 2025.

The protocol rests on a Bell test. Two entangled systems are measured in settings chosen after the pair has been separated, and a correlation that exceeds what any local classical model allows certifies that the outcomes were not pre-determined. The bits extracted from those outcomes inherit the certificate, so the guarantee is a statement about physics and not about the honesty of a vendor.

An experiment of this kind also has to rule out the possibility that the device is simply obeying a hidden plan. If the measurement settings were fixed in advance, or if the two halves of the pair could have communicated, a classical machine could reproduce the correlations, and the protocol would certify nothing. The authors' timing and their random setting choice are therefore part of the result.

Running the test on a quantum processor rather than on tabletop optics is what makes the result a statement about hardware. A processor's qubits are noisy and its gates are imperfect, and a violation that survives those imperfections is a violation measured on a device that could be manufactured. That is a different claim from a violation measured on an optical bench with a handful of photons.

What separates a demonstration from a service is the rate. A certified bit costs many measurements, and a cryptographic key needs thousands of them per second. The paper reports a rate that is a laboratory rate, and the engineering that would raise it is the next decade's work. A manufacturer who wanted to cheat would have to break quantum mechanics to do it, which is a different assurance from a warranty.

The trust model also deserves stating plainly. The certificate assumes that the devices obey quantum mechanics and that the settings are chosen freely, and a user who doubts either assumption gets nothing. That is a stronger assumption than a classical generator requires, and it is the price of a proof. One built on this protocol would also have to run continuously, and a device that drifts out of its certified regime is a device whose certificate lapses.
