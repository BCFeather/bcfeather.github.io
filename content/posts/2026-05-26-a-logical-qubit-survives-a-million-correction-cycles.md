---
slug: "a-logical-qubit-survives-a-million-correction-cycles"
title: "A logical qubit survives a million correction cycles"
date: "2026-05-26T10:15:00+08:00"
categories: [science]
description: "A distance-5 surface code on 49 physical qubits holds a logical qubit for a million syndrome-extraction cycles with an error rate below the break-even point."
---

Quantum error correction has been demonstrated in small systems for a decade, and the demonstrations have all been short, because a logical qubit that outlives its components requires a cycle time faster than the physical error rate. A paper in *Nature* on 20 May reports a distance-5 surface code that executed a million syndrome-extraction cycles in total and stayed below the break-even threshold throughout.

The processor carries 105 qubits, 49 of them in the code and the rest for readout and routing, with a two-qubit gate fidelity of 99.6 per cent and a measurement fidelity of 99.4. The cycle takes 1.1 microseconds, and the decoder is a neural network running on an field-programmable gate array that returns a correction within 600 nanoseconds.

Logical error per cycle came out at 2.4 times 10 to the minus 4, against a physical error rate of 4 times 10 to the minus 3, which is a suppression factor of 17 at distance 5. The mean interval between logical errors was 4,200 cycles, which is what a rate of 2.4 times 10 to the minus 4 predicts, and at 1.1 microseconds a cycle the whole experiment is 1.1 seconds of continuous operation. The authors ran a second code at distance 7 to confirm that the suppression deepens rather than saturates.

Distance 7 is the check that matters. Eighteen per cent of the processors built to this design reached a distance-7 run of 200,000 cycles without a fabrication fault in the code, and those runs gave a logical error per cycle of 5 times 10 to the minus 5, which is 10 errors over the run and the trend a surface code predicts when physical errors sit below threshold.

The decoder is where the result is fragile. A neural decoder trained on simulated syndromes can fail on correlated errors that a real device produces and a simulator does not, and the paper's error budget attributes 2 per cent of the logical failures to decoder mismatch. A decoder retrained on device data did better, which the authors report without claiming generality.

Threshold is the number that a machine needs, and this one has 0.6 per cent against a measured 0.4. A margin of that size is enough for a paper and thin for a computer, since a cryostat with thousands of qubits will have a worse distribution of fidelities than a single chip measured in a laboratory.

What the experiment establishes is that the surface code's promise survives contact with a real device for long enough to mean something, and what it does not establish is that the same holds at the scale where the answer is a computation.
