---
slug: "one-toolkit-measures-water-at-every-interface-the-same-way"
title: "Open-source toolkit measures water at every interface the same way"
date: "2026-12-12T16:30:00+08:00"
categories: [science]
description: "MAICoS computes density, orientation and dielectric profiles for planar, cylindrical and spherical confinements inside one Python library, with error estimates that carry the covariances between observables."
---

Interfacial water is studied in at least four geometries, between two flat sheets, inside a pore, around a cylinder and on the surface of a droplet, and each has tended to grow its own analysis code with its own conventions for where the interface sits. A preprint posted on 9 December describes an open-source Python library that treats all of them within one framework, so that a number obtained in a nanotube can be compared with one obtained at a lipid bilayer without a conversion nobody documents.

MAICoS builds on MDAnalysis and computes density, velocity, orientation and dielectric profiles, along with planar and cylindrical pair distribution functions. The geometries share base classes that handle coordinate transformation, spatial discretization and statistical error estimation, and the last of those includes the covariances between observables, which is the part most scripts omit.

The reason covariances matter is that interfacial quantities are correlated by construction. A density profile and a dielectric profile computed from the same trajectory fluctuate together, so quoting separate error bars as if the two numbers were independent overstates the precision of any combination of them. Carrying the covariance through the analysis makes the error on a derived quantity, such as a dividing surface or a capacitance, defensible.

Tests against analytically known results guard each module, which is the appropriate check for a library whose value lies in conventions rather than in algorithms. The demonstrations run from water at a lipid bilayer through water in carbon nanotubes and between graphene sheets to a droplet in hexane, and the paper uses consistently constructed Gibbs and dielectric dividing surfaces to show that the axial dielectric profile of a confined system depends on which surface is chosen.

The limitation is the one that belongs to any tool of this kind. A shared framework makes results comparable only if the underlying simulations are comparable, and the library cannot enforce that the force field, the thermostat or the system size were chosen sensibly. What it can do is remove an excuse, since a discrepancy between two laboratories can no longer be attributed to two definitions of the interface, and that is the point at which a disagreement becomes informative.
