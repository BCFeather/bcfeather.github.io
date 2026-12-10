---
slug: "noise-lets-a-classical-machine-simulate-a-quantum-circuit-in-polynomial-time"
title: "Noise lets a classical machine simulate a quantum circuit in polynomial time"
date: "2025-11-03T09:03:00+08:00"
categories: [science]
description: "A classical algorithm computes expectation values of noisy quantum circuits in polynomial time, which implies a limit on the circuits that error mitigation can rescue."
---

Noise is the enemy of a quantum computer and the friend of anyone trying to predict what one will do. A noiseless circuit generates correlations across all its qubits and those correlations are what a classical simulation cannot track. A noisy circuit loses the long-range part of them, and the loss is exponential in the noise rate. A quantum advantage claim is a claim about a comparison, and the classical side of the comparison keeps improving.

A paper in *Physical Review X* on 3 November turns that observation into an algorithm. For any circuit and any observable, it computes the expectation value in polynomial time with a small average error over input states drawn from a standard ensemble. Sampling from the output distribution is possible in quasipolynomial time whenever the distribution anticoncentrates. The ensemble average matters, since the error bound is over random inputs rather than over every possible input.

A truncation supplies the mechanism. Noise damps nonlocal correlations faster than local ones, so the state stays close to a mixture that is described by local information, and local information can be tracked at a cost that grows polynomially. The classical simulation is not an approximation of the quantum device in the usual sense, since the error is bounded and averaged. Truncation at a finite correlation length is an approximation, and the paper bounds it rather than assuming it away.

Consequences for error mitigation are the part that will be argued about. At a constant noise rate, any circuit for which mitigation succeeds in polynomial time on most inputs can also be simulated classically in polynomial time on most inputs. A demonstration that a mitigated circuit beats a classical method would then be evidence that the mitigation did not succeed. Mitigation and simulation become two names for the same computation whenever the noise rate is fixed.

On present hardware the algorithm is impractical, and that is not a flaw. Its cost grows exponentially in the inverse noise rate, so at the error rates of current devices the polynomial is enormous. The claim is about scaling rather than about a race, and scaling claims are what quantum advantage rests on. Present devices sit where the algorithm is useless, which is why the paper can be true and irrelevant at once.

A reader should notice what is not claimed. Nothing here says a quantum computer cannot be useful, and nothing says error correction is impossible. Error correction reduces the effective noise rate, and the algorithm's cost rises as that rate falls, so the two arguments are consistent with each other. Error correction changes the noise rate rather than the argument, and a cost curve connects the two regimes.

Defining the frontier is the real contribution. A quantum advantage demonstration now has to specify its noise rate and its classical competition, because at some rates the competition wins by theorem. That is a sharper standard than the field has been used to. The standard it sets is procedural, and a field that adopts it will produce fewer claims and better ones.
