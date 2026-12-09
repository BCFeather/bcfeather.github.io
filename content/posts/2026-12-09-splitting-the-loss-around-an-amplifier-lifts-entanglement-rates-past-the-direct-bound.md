---
slug: "splitting-the-loss-around-an-amplifier-lifts-entanglement-rates-past-the-direct-bound"
title: "Splitting the loss around an amplifier lifts entanglement rates past the direct bound"
date: "2026-12-09T11:20:00+08:00"
categories: [science]
description: "Noiseless linear amplification is probabilistic, so its success rate sets the cost of entanglement distillation; distributing loss symmetrically before and after the amplifier improves the scaling enough to beat the repeaterless transmission bound."
---

Quantum repeaters are supposed to extend entanglement beyond the distance a direct link can reach, and their practical cost is set by the success probability of each probabilistic element. Noiseless linear amplification is one such element: it sharpens a noisy entangled state without violating the no-cloning theorem, at the price of sometimes failing. A team at Griffith University and the University of Queensland has now shown that placing loss symmetrically around the amplifier changes how the success rate scales with distance, and the improvement is enough to exceed the bound for schemes without repeaters.

The experiment works with continuous-variable entanglement. A squeezed source produces pairs of modes whose quadratures are correlated, the modes are sent through lossy channels, and the amplifier is applied to one or both arms before detection. Noiseless linear amplification in this setting is implemented by a nondeterministic operation that amplifies the quadrature values while adding as little noise as the uncertainty principle permits.

Success probability is the currency. Each amplification attempt is a measurement that either succeeds or is discarded, and the total rate is the product of the probabilities of all attempts in the protocol, so an approach that raises each individual probability multiplies through. Putting the loss before the amplifier in one configuration and after it in another had been treated as equivalent in earlier analyses, and the new work shows that the symmetric arrangement is not equivalent.

Distributing the loss evenly means that each arm carries the same attenuation when it reaches the amplifier, which keeps the states presented to the amplification stage in the same regime and avoids the asymmetry that forces one arm into a harder case. The authors report that the resulting success rates scale better with channel loss, and the distillation rate they measure lies beyond the repeaterless bound for the same total loss.

Fidelity held through the change of ordering. The amplified states retained high overlap with a maximally entangled state, so the gain in rate did not come at the cost of the correlations the protocol exists to protect. The amplification gain was also maintained across the range of losses tested, which matters because a scheme that only works at one operating point cannot be deployed on a link whose attenuation drifts.

The result is a statement about the distribution of resources, so its consequences reach beyond the bench. Repeater architectures assume a fixed cost per probabilistic gate, and a gate whose success probability improves with the loss profile of the link changes which layouts are optimal. Networks that were dismissed as too lossy may become feasible if the amplifier is placed where the loss is balanced.

Open issues concern the amplifier itself. The current implementation is probabilistic and destructive, so a chain of them requires heralding and feed-forward, and the paper does not demonstrate a full repeater node with memory. Scaling the symmetric arrangement to multiple links also requires the loss to be balanced at each stage, which in a real fibre plant means adding attenuation rather than removing it. What the experiment establishes is that the ordering of operations in a probabilistic protocol is a design variable. Treating loss and amplification as commuting steps is an approximation that costs rate, and once the ordering is treated properly, the repeaterless bound stops being a wall and becomes a reference point that a tabletop setup can pass.
