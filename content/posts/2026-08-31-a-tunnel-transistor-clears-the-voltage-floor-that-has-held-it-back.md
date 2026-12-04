---
slug: "a-tunnel-transistor-clears-the-voltage-floor-that-has-held-it-back"
title: "A tunnel transistor clears the voltage floor that has held it back"
date: "2026-08-31T15:30:00+08:00"
categories: [technology]
description: "A bismuth and indium selenide heterostructure switches at 60 millivolts per decade while carrying about 10 microamps per micrometre, the combination that tunnel transistors have failed to deliver."
---

Every logic transistor faces the same floor. Thermal emission over a barrier gives a subthreshold swing of at least 60 millivolts per decade at room temperature, which sets the minimum supply voltage and therefore the energy per switching operation. A tunnel field-effect transistor escapes the floor by injecting carriers through a barrier instead of over it, and the escape has been theoretical for twenty years. The floor is thermodynamic rather than manufacturing, and no amount of process improvement moves it.

The obstacle is current. A tunnel junction can switch sharply, but it delivers so little current that the circuit is too slow to be useful, and attempts to raise the current by doping more heavily tend to broaden the transition. The metric that captures both requirements is the current at which the swing reaches 60 millivolts per decade, written \(\mathrm{I}_{60}\), together with the ratio between on and off states.

A bismuth and indium selenide heterostructure now delivers both. The device reaches an \(\mathrm{I}_{60}\) of about 10 microamps per micrometre, with an on/off ratio above \(10^{7}\), figures that the authors present against the targets in the industry roadmap for logic devices. The structure is a van der Waals stack, assembled from flakes and never grown epitaxially, which keeps the interface between the two materials clean. The on-current remains below what high-performance silicon provides, which confines the device to circuits where leakage dominates the energy budget.

Cleanliness is doing the work. A tunnel junction's current depends exponentially on the density of interface states, and a disordered boundary pins the Fermi level and smears the transition, and a single atomic layer of oxide at the junction is enough to double the swing. Growing the stack under vacuum and transferring it without air exposure preserves a sharp interface, and band engineering across the heterojunction aligns the bands so that tunnelling turns on within a narrow gate-voltage window.

What the device has not shown is endurance at scale. The measurements come from individual transistors, and a technology needs millions of them with uniform thresholds, plus a fabrication route that survives the thermal budget of the rest of the process. The on-current, while a record for the class, is still below what high-performance silicon provides, so the near-term application is low-power logic, with high-performance computing left to silicon.

The result matters because it moves the argument. Tunnel transistors have been dismissed as a device that cannot carry current; this one carries enough to be measured against a roadmap, which turns the remaining problems into engineering questions. The measurements come from individual devices, and uniformity across millions of them is the property that decides whether a laboratory record becomes a product.

Temperature is the second open question. Tunnelling current depends on band alignment, which shifts with heat, and a device that meets its specification at room temperature may drift at the hundred degrees a packaged chip reaches. The measurements reported here are at room temperature, and the drift across a realistic operating range is not characterized. Whether the interface survives the etches and anneals of a full process flow is the question a demonstrator would answer and a paper cannot.
