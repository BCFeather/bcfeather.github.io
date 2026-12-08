---
slug: "twin-field-quantum-keys-cross-1000-kilometres-of-fibre"
title: "Twin-field quantum key distribution reaches 1002 kilometres of fibre"
date: "2023-05-01T09:12:00+08:00"
categories: [science]
description: "Quantum key distribution has always been limited by fibre loss, and a Chinese experiment now runs twin-field interference between two detectors-free stations over a thousand kilometres of standard cable."
---

Quantum key distribution promises keys whose secrecy rests on the laws of physics, and for two decades its reach has been set by the fibre between the two parties. Loss grows exponentially with distance, a quantum signal cannot be amplified, and every extra kilometre therefore costs key material. Twin-field quantum key distribution was invented to escape that arithmetic, and a group at the University of Science and Technology of China has now run it over 1002 kilometres of commercial fibre.

The scheme turns the link into a single interferometer. Alice and Bob each prepare weak coherent pulses and send them to a middle station, Charlie, who performs a Bell-state measurement and announces the outcome. Interference happens between photons that have each travelled half the distance, so the key rate falls with the square root of the channel transmittance instead of with the transmittance itself. The Chinese experiment uses the three-intensity sending-or-not-sending protocol with actively odd-parity pairing, a combination chosen to keep the phase-error rate low enough for a positive key.

Hardware carried the result as much as theory did. A dual-band phase estimation scheme tracked the slow drift of two long fibre spans, and ultra-low-noise superconducting nanowire single-photon detectors brought the total system noise to about 0.02 hertz. Charlie sits in the middle and can be untrusted in the sense that matters for security, since the protocol tolerates a measurement device that leaks everything it knows.

The numbers are modest in absolute terms and large for the field. The asymptotic secure key rate at 1002 kilometres is 9.53 bits per trillion pulses, and with finite-size effects included at 952 kilometres it is 8.75 bits per trillion. At a gigahertz source rate that is a few tens of bits an hour, enough for a one-time pad of a short message per day and far short of anything a data centre would want.

Distance records of this kind matter because they change what a network can look like. Previous twin-field demonstrations reached several hundred kilometres, and trusted-node chains, which need a secure device at every hop, remain the practical alternative for long links. A thousand kilometres of ordinary fibre with no repeater and no trusted intermediate node is the geometry of a national backbone.

Three caveats belong with the result. The headline rate is quoted in the asymptotic regime, so the finite-key proof is only demonstrated at the shorter distance. The detector noise figure is impressive but the experiment ran on dark fibre in a laboratory setting, and field fibre brings temperature swings, vibrations and stray light. Key generation also assumes that Alice and Bob can authenticate their classical channel.

None of that diminishes the step. Twin-field key distribution is now a metropolitan and intercity technology rather than a tabletop curiosity, and the remaining engineering problems are the ordinary ones of packaging, calibration and cost. The physics has stopped being the limiting term.
