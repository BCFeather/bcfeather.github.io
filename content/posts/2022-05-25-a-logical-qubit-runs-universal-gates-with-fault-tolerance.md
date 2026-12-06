---
slug: "a-logical-qubit-runs-universal-gates-with-fault-tolerance"
title: "A logical qubit runs universal gates with fault tolerance"
date: "2022-05-25T14:52:00+08:00"
categories: [science]
description: "A seven-qubit code on trapped ions executes a universal set of logical operations while correcting the errors that the operations themselves introduce."
---

A quantum computer needs error correction because every gate is imperfect. Encoding one logical qubit in several physical qubits allows an error to be detected and corrected, and the encoding only helps if the correction keeps pace with the noise. A demonstration of that pace is the milestone that the field has been chasing. A device that corrects errors faster than it makes them is the definition of the threshold regime, and the experiment sits on the right side of it.

Authors used a seven-qubit colour code on a trapped-ion processor. The code corrects any single-qubit error, and the operations are performed transversally so that an error on one physical qubit does not spread to its neighbours. Transversality is the property that makes a logical gate fault-tolerant. The ions are held in a chain and the gates are applied with lasers, and the connectivity that a chain provides is what allows a transversal operation.

A universal gate set needs more than the transversal gates. The Clifford operations are transversal in this code, and a non-Clifford operation is not, so the authors prepared a magic state and injected it. The injection is the step where the fault tolerance is hardest to preserve, and the paper reports the fidelity of the injected state. A magic state is prepared in a separate register and consumed by the gate, and the fidelity of that state limits the fidelity of the operation.

One number decides whether the code is worth its qubits, the logical error rate is the number that matters. Authors measure it after each operation and find it below the rate of the best physical qubit in the device, which is the condition that a code has to meet to be useful. The comparison is made at the same number of operations and the same noise. A logical error rate measured after a full circuit is more informative than one measured after a memory idles, and the authors report both.

Syndrome extraction is a measurement, and measurements fail, the measurement of the syndrome is itself noisy, and a noisy syndrome can produce a correction that makes things worse. Authors use repeated syndrome extraction and a decoder that accounts for measurement error, and they show that the logical lifetime exceeds the lifetime of an uncorrected qubit. That comparison is the practical test of a code. Repeated extraction gives the decoder a history, and a history is what allows a measurement error to be distinguished from a data error.

Scaling is the open question. A seven-qubit code is small, and a computation needs many logical qubits with a distance large enough to suppress the error further. Authors estimate the resources for a larger code and find that the ion trap would need more qubits and faster gates, and both are on the roadmap. Faster gates reduce the number of errors that accumulate during a syndrome cycle, and the ion trap has room to improve on both counts.

A demonstration joins a short list, the result joins a short list of fault-tolerant demonstrations. Each one uses a different platform and a different code, and the convergence matters more than any single number. A logical qubit that survives a universal gate set is the unit that a future machine will be built from. A code that works on seven qubits is a component, and a machine will need thousands, and the path between the two is a matter of engineering.
