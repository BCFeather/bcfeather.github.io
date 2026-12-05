---
slug: "filling-in-the-metabolome-with-a-manifold"
title: "Manifold fitting recovers metabolic subgroups from missing biobank values"
date: "2025-04-22T09:50:00+08:00"
categories: [science]
description: "A method in *PNAS* fits the geometry of metabolic measurements across a biobank cohort, recovering structure that missing values would otherwise hide."
---

Metabolomics produces hundreds of measurements per person and misses many of them. A value that is below the detection limit is not a zero and not a random absence, and treating it either way corrupts the analysis. Missingness in this kind of data is structural. A value that is absent because the instrument could not see it is a value that differs systematically from one absent by chance. Systematic absence is the case that imputation has to handle, and naive methods handle it badly.

A paper in *PNAS* on 22 April 2025 fits a manifold to the measurements and uses its geometry to fill the gaps. The idea is that the measurements of one person lie near a surface defined by the population, and a point on that surface can be estimated from its neighbours. Estimation from neighbours is interpolation with a shape assumption. A point estimated from neighbours is an average of the nearby population, which is a reasonable guess and a guess. The guess is better than a mean because it uses the local shape rather than the global one.

The shape assumption is the contribution. A linear model assumes that the population lies on a plane, and a metabolic state space is not a plane. A manifold method allows for curvature, and curvature is where the interesting variation sits. Curvature in a state space is where a nonlinear relation between metabolites appears. A plane would force that relation to be linear and would remove the structure the paper is looking for.

Applied to a national biobank, the method recovers subgroups that a linear analysis merges. The subgroups differ in the combinations of metabolites that move together, and those combinations are the phenotype. The authors report the associations of the subgroups with disease outcomes. Subgroups defined by co-varying metabolites are phenotypes, and phenotypes are what a cohort can be stratified by. A clustering that follows the manifold is a clustering that respects the data. A subgroup that a linear method merges is a subgroup whose metabolome is organized nonlinearly.

The validation is the weak point of any imputation. A method that fills a gap can be tested by removing a known value and predicting it, and the prediction error is an estimate of the method's accuracy. The authors do that, and they also report how the downstream associations change when the imputation is varied. Holding out a value is the only honest test of an imputation, and it is cheap to run. An imputation that changes the association is an imputation that has inserted a finding. The authors report both directions of that sensitivity test, which is the useful way to present it.

What the paper offers is a way of using data that would otherwise be discarded. A biobank with structural missingness is a biobank whose analyses exclude many participants, and excluding them is a silent selection. Recovering them is a gain in both size and representativeness. Representativeness is a property of a cohort and it is also a property of an analysis.
