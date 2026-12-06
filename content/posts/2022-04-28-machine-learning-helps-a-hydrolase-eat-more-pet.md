---
slug: "machine-learning-helps-a-hydrolase-eat-more-pet"
title: "Machine learning helps a hydrolase eat more PET"
date: "2022-04-28T19:23:00+08:00"
categories: [science]
description: "A hydrolase engineered with machine-learning-guided mutations depolymerises polyethylene terephthalate faster and at lower temperature, which brings enzymatic recycling closer to an industrial process."
---

Polyethylene terephthalate is the plastic of bottles and of polyester fibre, and it accounts for a large share of solid waste. Chemical recycling can break the polymer down, and the conditions are harsh enough that the process competes with making new plastic from oil. An enzyme that works at moderate temperature would change that arithmetic, and the enzymes that nature provides are too slow. A process that runs at a temperature below the melting point of the polymer also runs at a temperature below the point where the product degrades.

From a parent enzyme that had already been engineered for activity on the polymer, the authors started from a hydrolase that had been engineered for activity on PET and used a machine-learning model to predict which further mutations would improve it. The model was trained on a set of variants with measured activity, and it proposed combinations that the authors had not tested. The best variant carried several mutations that the model ranked highly and that no rational design had suggested.

The improvement is substantial and it is measured on real substrate. The variant depolymerised commercial PET film and bottle waste, and it did so at a temperature below the glass transition of the polymer, where the material is not molten. The product was the monomer, and the monomer was repolymerised to show that the loop closes. A monomer that can be repolymerised is the difference between recycling and downcycling, and the paper makes the distinction with an experiment.

When the mutants were assayed separately, the kinetics explain the gain. The mutations increase the turnover rate and also increase the stability of the enzyme at the working temperature, and the two effects compound. The authors separate them by measuring activity and stability independently, and they show that the best variant improved on both.

The machine-learning part is a search over combinations, and the search space is enormous. The model is a surrogate that predicts activity from sequence, and the authors use it to prioritise experiments rather than to replace them. Each round of prediction was followed by synthesis and assay, and the cycle is what produced the variant. A surrogate model that ranks variants is only as good as the data set it was trained on, and the authors report how much of the improvement came from the model.

Because the search space of combinations is far larger than any laboratory can screen, the engineering constraints are the concentration of the enzyme and the accessibility of the polymer surface. A film is easier than a fibre, and a fibre is easier than a coloured bottle, and the authors report the differences. The pretreatment that makes the surface accessible is part of the process cost, and the paper includes it in the accounting.

For a process engineer, the economics depend on the price of the monomer and on the cost of the enzyme, the economics depend on the price of the monomer and on the cost of the enzyme, and neither is settled by this paper. What the paper establishes is a rate that is compatible with an industrial residence time, and a temperature that avoids degrading the product. Those are the two numbers that a process engineer needs before the rest of the calculation can start. A residence time of hours is the constraint that a reactor imposes, and the rate constant is what has to be improved to meet it.

