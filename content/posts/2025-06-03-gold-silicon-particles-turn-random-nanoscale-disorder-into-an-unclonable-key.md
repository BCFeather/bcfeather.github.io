---
slug: "gold-silicon-particles-turn-random-nanoscale-disorder-into-an-unclonable-key"
title: "Gold-silicon particles turn random nanoscale disorder into an unclonable key"
date: "2025-06-03T16:08:00+08:00"
categories: [science]
description: "Multi-resonant gold-silicon particles carry random nanoscale structure that shifts their photoluminescence spectra, giving an optical fingerprint too fine to copy and small enough to serve as a label, a mapping system and a one-time password token."
---

Physical unclonable functions are the hardware answer to a problem cryptography cannot solve on its own: proving that a physical object is the original. A PUF is a structure whose response to a challenge is unpredictable but repeatable, because it derives from randomness fixed at fabrication, and copying it requires reproducing that randomness exactly.

The optical versions built so far encode randomness in microscopic spatial patterns, which have become vulnerable as manufacturing and manipulation tools reached the scale of the features. A structure whose identity rests on shapes a microscope can see is a structure that a sufficiently equipped counterfeiter can read and reproduce.

A paper in *Nature Communications* on 2 June from ITMO University moves the randomness to the nanoscale. The authors fabricated multi-resonant particles of gold and silicon in which random structural variation inside each particle shifts its photoluminescence spectrum, and the strong optical resonances amplify those shifts into features that are unique to the particle and stable over repeated measurement.

A spectrum replaces the image as the carrier of identity. Reading a photoluminescence spectrum is faster and cheaper than imaging a microstructure at high resolution, and the response can be encoded as a key that is compared against a stored template. Because the information sits in the resonant response rather than in diffraction-limited geometry, the approach escapes the resolution limit that constrains earlier designs.

Three demonstrations follow from the material. One security label uses photoluminescence mapping across a surface, so an object can be authenticated by scanning a patch. A second uses direct imaging of particle emission, which suits inspection with a camera alone. A third builds an all-optical one-time password token, where a challenge light pattern produces a response that is valid once, and the authors report an exceptionally high storage density of unique information per token, which is the quantity that determines how many distinct keys a single label can hold.

The storage claim is the one that matters for applications. A token that carries many bits of unpredictable response can replace a list of codes or a rotating password, and an optical readout avoids the electronics that hardware tokens require. That combination suits access control, anti-counterfeiting on pharmaceuticals and authentication of spare parts, where the label has to be small, passive and impossible to duplicate.

Two practical questions remain. Stability under heat, light and handling determines how long a key survives in the field, and the readout hardware has to reproduce the same excitation and collection geometry for a template to match. The paper establishes the physical principle and three use cases; the deployment case depends on whether a reader can be made cheap enough to sit at a pharmacy counter or a factory gate, and particle batches would have to produce spectra that stay comparable over months, which is the difference between a demonstration and a supply chain, and that step is where most optical security concepts have stalled.
