---
slug: "generative-models-design-antibiotics-that-kill-resistant-gonococci-and-mrsa"
title: "Generative models design antibiotics that kill resistant gonococci and MRSA"
date: "2025-08-15T13:40:00+08:00"
categories: [science]
description: "A generative framework screened more than ten million fragments in silico, produced 24 compounds of which seven were selective, and left two leads active against multidrug-resistant isolates in mice."
---

Screening libraries finds molecules that resemble what is already known, because the libraries were built from chemical space that medicinal chemistry has already explored. Against a pathogen that has evaded every previous class, that is a narrow way to look for something new.

A paper in *Cell* on 14 August 2025 describes a generative route that starts from fragments rather than from finished compounds. Two methods run in parallel: a fragment-based search that scores more than ten million fragments against *Neisseria gonorrhoeae* or *Staphylococcus aureus* before expanding the promising ones, and an unconstrained generator that proposes structures without a template, both driven by genetic algorithms and variational autoencoders.

The funnel is the substance of the work. Scoring ten million fragments in silico costs compute rather than synthesis, so the expensive step is reserved for a short list. Of the compounds that were made, 24 were synthesized and tested, and seven showed selective antibacterial activity, which is a hit rate that reflects the filtering rather than luck.

Two leads went further. Both were bactericidal against multidrug-resistant clinical isolates, and both worked through mechanisms distinct from those of the standard classes, a point the paper establishes with resistance-selection and biochemical experiments rather than with structural similarity. In mice, the compounds reduced bacterial burden in a vaginal infection model of *N. gonorrhoeae* and in a skin infection model of methicillin-resistant *S. aureus*.

The caveats are pharmacological. A bactericidal molecule in a mouse is a starting point for a medicinal chemistry programme, not a drug: solubility, half-life, plasma protein binding and the toxicology of a novel scaffold all lie ahead, and the paper does not report them. Resistance will also be selected in the laboratory within weeks, and the question is how many mutations it takes. What would settle the platform's value is a second round. If the same generators produce leads against Gram-negative pathogens with intact efflux and outer membranes, where chemical entry is the real barrier, then the approach has widened the accessible space. If they only work where entry is easy, the result is a good start for two diseases and a method still searching for its hardest case. Chemistry has the next word. A novel scaffold that kills in a dish still has to be made in kilogram quantities, formulated for a route a patient will accept, and dosed to an exposure that clears an infection without touching human cells. Those steps take years per compound, which is why the platform's value will be judged by how many of its leads survive them rather than by how many it produced.

The design of the study also sets a benchmark for the field. Generative chemistry papers have been criticized for reporting molecules that look novel and behave conventionally, and the test here is a set of functional assays run on resistant clinical isolates rather than on laboratory strains. That standard is worth adopting, because it separates a molecule that kills a reference strain from one that might treat a patient.
