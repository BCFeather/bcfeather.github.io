---
slug: "a-fly-neuron-multiplies-two-conductances-to-detect-motion"
title: "A fly neuron multiplies two conductances to detect motion"
date: "2022-02-23T11:38:00+08:00"
categories: [science]
description: "Recordings and conductance-based models of direction-selective T4 cells in the fly visual system show that multiplication arises from a passive, supralinear interaction between excitatory and inhibitory input."
---

Multiplication is the operation that lets a small nervous system compute, because a product of two signals carries information that no sum of them can represent. A neuron that multiplies performs a nonlinear computation before its output reaches the next stage, and the arithmetic has to be implemented in ion channels and cable properties rather than in an algorithm. The direction-selective cells of the fly visual system are the cleanest place to ask how, because the circuit is small, the inputs are identified and the behaviour is measurable.

T4 neurons respond to vertical edges moving horizontally, and each cell is tuned to one direction. Their input comes from columnar elements that carry the luminance signal from neighbouring pixels, and the classical model of fly motion detection multiplies a signal from one location by a delayed signal from another. Whether the multiplication happens in the dendrite of T4 or in the presynaptic elements has been an open question since the circuit was mapped.

Electrophysiology supplied the data. Membrane potentials were recorded from T4 cells and from their columnar inputs in vivo while presenting visual and pharmacological stimuli, and then rebuilt the cells as conductance-based models. The measurements show a passive, supralinear interaction between an excitatory conductance and an inhibitory one, in which the inhibitory conductance shunts the excitatory current in a way that depends on both at once. Shunting is not addition, and the voltage response to the pair is larger than the sum of the responses to each alone.

The arithmetic belongs to the membrane and to the passive properties of the dendrite. A conductance that opens near the resting potential divides the effect of the other input, and the division becomes a multiplication when the two inputs are encoded as conductance and as driving force. The model reproduces the measured responses across contrast and velocity, which is the test that separates a mechanism from a description, and it does so with parameters taken from the recordings instead of fitted freely. A shunting conductance is cheap to build, and the cell already owns the machinery that produces it.

Pharmacology supports the account. Blocking inhibition removes the direction selectivity and leaves the cell responsive to motion in both directions, which is what a multiplicative interaction predicts and what a subtractive one does not. The same manipulation in the model produces the same collapse, and the agreement between the two is the strongest part of the argument.

Beyond the fly, the result matters. Multiplication is used throughout sensory processing, and if a passive membrane can supply it, then a circuit does not need a dedicated multiplier cell. Dendritic geometry and channel kinetics become the computational resource, and the question for other systems becomes which conductances are placed where. For the fly, the answer is that a shunting input at the right electrotonic distance turns a sum into a product, and the cell computes motion at the cost of one synapse.

