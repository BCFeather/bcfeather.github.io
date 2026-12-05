---
slug: "a-graph-network-picks-enzymes-that-recycle-polyurethane"
title: "A graph network picks enzymes that recycle polyurethane"
date: "2025-10-30T14:50:00+08:00"
categories: [science]
description: "GRASE, a graph neural network that recommends active enzymes, identified urethanases that work under the glycolysis conditions industry already uses for polyurethane waste."
---

Polyurethane is a thermoset, and a thermoset cannot be melted and remoulded. Recycling it means breaking the urethane bond, and the bond is designed to be stable, which is why most polyurethane waste is landfilled or burned. A graph network is a natural fit for chemistry, since a molecule is a graph and a reaction is a change to its edges. A model that recommends is also a model that can be wrong, and the paper reports the fraction of its recommendations that were active.

Glycolysis is the industrial process that breaks a polyurethane down in a diol at temperature, and it works with a catalyst that is harsh. An enzyme that survived that condition would allow a gentler process. The authors built GRASE, a graph neural network that recommends candidate enzymes, and used it to find urethanases that work under glycolysis conditions. The study appeared in *Science* on 30 October 2025. Polyurethane foam is the largest fraction of the waste stream, and a process that handles foam handles the problem.

A recommendation model trained on sequence and structure is a way to search a space that a literature review cannot cover. The candidates it returns are hypotheses, and the paper tests them. Urethanases are a young enzyme family, and the number that have been characterised is small, which is why a model that recommends is useful.

Glycolysis conditions are hostile to a protein, since a diol at temperature denatures most enzymes. An enzyme that is active there is an enzyme with an unusual stability, and stability is the property that a screening campaign usually filters for last. A diol at temperature is also a solvent that dissolves the polymer, so the enzyme acts in a single phase rather than at a surface.

Together the enzyme and the chemical step could shorten a process, since a milder catalyst reduces the energy and the waste. A recycling route that produces a polyol that can be used again is a route that closes a loop. Recovery of the enzyme is the cost driver, and an immobilized enzyme that survives the diol is the version a plant would use.

The economics depend on the price of the virgin monomer, and a recycled polyol competes with a petrochemical one. A process that works is a process that also has to be cheaper than landfill, which is the real benchmark. The recycled polyol must match the specification of the virgin one, and a customer for a foam does not accept a variation in viscosity.

The demonstration is at laboratory scale, and a plant runs at tonnes. An enzyme that is stable in a diol still has to be recovered, reused and produced at a cost that a recycler will pay. The paper is a case where a machine learning model produced a wet-lab result, and the result is a specific enzyme rather than a ranking.
