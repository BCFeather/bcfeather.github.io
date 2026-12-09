---
slug: "graph-networks-found-2-2-million-stable-crystals-beyond-the-known-hull"
title: "Graph networks found 2.2 million stable crystals beyond the known hull"
date: "2023-08-05T09:20:00+08:00"
categories: [science]
description: "Scaling a graph network over 48,000 known crystals produced 2.2 million predicted stable structures, and 736 of them have already been made in a laboratory."
---

Inorganic crystal discovery has run on trial and error for a century. A laboratory proposes a composition, fires it, characterises what comes out, and the failures are as informative as the successes and are usually discarded. The number of compounds that could exist is far larger than the number anyone has tried. The Materials Project holds the results of millions of calculations, and the number of entries has grown faster than the number of compounds anyone has made.

A paper in *Nature* on 29 November trained graph networks at scale on the roughly 48,000 stable crystals that earlier screens had established. The result is a model whose generalisation improved with data and compute in the way language and vision models do, and the improvement translated into an order of magnitude more efficient search. Graph networks represent a crystal as atoms and bonds rather than as an image, which suits a material whose properties depend on local coordination.

That efficiency produced 2.2 million candidate structures lying below the convex hull of known stability, many of which no chemist would have proposed. Screening them for layered materials and for solid electrolytes gave shortlists, and 736 of the predicted structures have since been synthesised independently, which is the test a prediction has to pass.

The screening output is not a list of products. A structure below the hull is thermodynamically favoured relative to competing phases and says nothing about whether it can be made, whether it is stable in air, or whether its properties are useful. The experimental realisation rate is what converts the number into a claim about discovery. A structure below the hull is often a slight distortion of a known compound rather than a new family, and the shortlists separated the two cases.

Downstream models came out of the same calculation. Hundreds of millions of first-principles calculations trained interatomic potentials accurate enough for molecular dynamics in the condensed phase, and a potential that predicts ionic conductivity without further fitting is the kind of tool a battery group can use immediately. Zero-shot ionic conductivity is the strongest result, since a model fitted to formation energies predicts a transport property it never saw.

The caveat is the training distribution. A model trained on the phases that have been studied will be most confident where data are dense, and the interesting materials are often where data are thin, so the frontier of the predicted hull is where the error is largest. The frontier is where a chemist should look first and trust last, since the model has least evidence there.

What has changed is the ratio. A field that used to test a few hundred compositions a year now has a candidate list of millions, and the bottleneck has moved to synthesis, which is the problem the next paper in this batch addresses. An order of magnitude in candidate generation changes how a synthesis campaign is planned, and laboratories are reorganising around lists rather than hypotheses.
