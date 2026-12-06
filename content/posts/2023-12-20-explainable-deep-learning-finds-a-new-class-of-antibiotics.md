---
slug: "explainable-deep-learning-finds-a-new-class-of-antibiotics"
title: "Explainable deep learning finds a new class of antibiotics"
date: "2023-12-20T11:20:00+08:00"
categories: [science]
description: "A graph neural network trained to predict antibacterial activity, together with an explanation method that identifies the substructures responsible, led to a structural class of compounds that kills drug-resistant *Staphylococcus aureus* in mice."
---

New antibiotic discovery has slowed to the point where resistance outpaces the pipeline. Screening libraries is expensive, and the chemical space that a screen covers is a vanishing fraction of what could be made. A molecule that works is rare, and a screen of a million compounds finds few. The cost of synthesis limits how many can be tested at all.

Machine learning promised to search that space in silico, and the first models were black boxes that scored molecules without saying why. A score without a reason cannot guide a chemist who needs to improve a hit. An explanation that names a substructure is a hypothesis that a chemist can test. The model was trained on growth inhibition measurements, not on docking scores.

Work reported in *Nature* on 20 December used a graph neural network trained on measured antibacterial activity, and then applied an explanation method that attributes the prediction to particular substructures in the molecule. Substructure attribution was computed by masking fragments and measuring the change in prediction. The fragments that mattered were a fused ring and an amine that the model weighted heavily.

Attributions pointed to a scaffold that had not been developed as an antibiotic. Chemistry followed the explanation, analogues were synthesized, and the series showed activity against clinical isolates of *Staphylococcus aureus* that resist methicillin. Analogues were synthesized around the scaffold, and the series improved in potency. The best compounds cleared the pathogen at doses that mice tolerated.

These compounds act on the bacterial membrane and not on a single enzyme, which is the mechanism that makes resistance slow to emerge. A target encoded by one gene can mutate, and a lipid bilayer cannot. Membrane activity is broad, and broad activity is what makes resistance slow. The trade-off is selectivity, since a membrane is not unique to bacteria, and the therapeutic window depends on the lipid composition of the target organism, which is the reason a membrane target remains worth pursuing.

Mouse infection models showed efficacy with acceptable tolerability, and the pharmacokinetics supported a dosing schedule. Those results place the series at the beginning of a development path rather than at its end. Tolerability in mice is a first filter, and a human trial is a different test. The series is a lead, and a lead is a reason to start a programme.

A methodological point is that explanation is a design tool. A model that reports which part of a molecule carries the activity gives a medicinal chemist a starting point, and the loop between prediction and synthesis becomes short enough to iterate. A model that explains itself is a design tool for a chemist who has to choose the next analogue. The loop from prediction to synthesis to assay becomes an iteration instead of a lottery, which is the difference between a screen and a design, and the difference shows up in the number of compounds that reach a mouse.
