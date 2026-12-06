---
slug: "a-computer-plans-a-route-from-chemical-waste-to-a-drug"
title: "A computer plans a route from chemical waste to a drug"
date: "2022-04-28T11:36:00+08:00"
categories: [science]
description: "A synthesis-planning algorithm treats industrial waste streams as feedstocks and designs routes to known drugs, which turns a disposal problem into a supply of starting materials."
---

Across most of the chemical industry, the chemical industry produces waste streams that are mixtures of molecules nobody wants, and the usual response is to burn them or to bury them. A waste molecule is still a molecule with functional groups, and a functional group is a handle that a synthesis can use. The obstacle is that planning a route from an unusual starting material requires a chemist who knows both the waste and the target. A chemist who knows the target and the waste can solve the problem for one molecule, and the difficulty is doing it for many molecules at once.

Rather than searching a catalogue of published reactions, the authors built a planning algorithm that searches a network of reactions backwards from a target molecule and forwards from a set of waste substrates, and it reports routes where the two searches meet. The network encodes reaction rules rather than a catalogue of published steps, so it can propose transformations that no paper has reported with that particular substrate. The search is constrained by the availability of the waste and by the cost of the other reagents. A rule that is plausible in the abstract can fail on a particular substrate, and the algorithm cannot tell the difference without an experiment.

With the routes in hand, the authors validated the routes in the laboratory. Several drugs and drug-like molecules were made from waste-derived starting materials, and the yields were high enough to be useful rather than merely detectable. A route that works on paper and fails in a flask is not a route, and the paper reports the experiments alongside the plans. A yield that is high enough to isolate is the threshold that separates a demonstration from a synthesis.

Because disposal costs money, the economics are the reason the approach matters. A waste stream has a negative cost, because someone has to pay to dispose of it, so a synthesis that starts there can be cheaper than one that starts from a purchased building block. The authors estimate the cost of the routes and compare them with conventional ones, and the comparison is favourable for several targets.

The algorithm is not a chemist. It proposes transformations that a chemist would reject on grounds of selectivity or of safety, and the authors filter the output with rules and with expert review. The filter is where the tacit knowledge lives, and the paper is explicit about how much of the selection was automated. A proposal that ignores selectivity is worse than no proposal, because it costs a week in the laboratory to discover the problem.

The approach generalises beyond waste. Any constraint on the available starting materials, whether a shortage, a price or a regulation, turns a synthesis into a planning problem with a restricted feedstock, and the same algorithm handles the restriction. That is a broader claim than the recycling story, and the authors make it in the discussion rather than in the results. A shortage of a common building block would create the same kind of problem, and the algorithm would handle it with a different set of constraints.

What the work does not do is close the loop. A route that consumes a waste molecule consumes it once, and a circular scheme would need the product to return as a substrate at the end of its life. The authors describe the routes as a first step towards circular chemistry, and the language is appropriately modest about how far the circle is closed. A molecule that returns as a substrate at the end of its life is the case that the circular label properly describes.

