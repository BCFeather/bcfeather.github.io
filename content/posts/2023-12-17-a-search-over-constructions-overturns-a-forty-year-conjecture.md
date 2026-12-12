---
slug: "a-search-over-constructions-overturns-a-forty-year-conjecture"
title: "A search over constructions overturns a forty-year conjecture"
date: "2023-12-17T13:25:00+08:00"
categories: [science]
description: "A program that enumerates combinatorial constructions found a counterexample to a conjecture about the chromatic number of a graph family that had stood since 1983."
---

A conjecture in combinatorics is often supported by the small cases that a person can draw, and the support weakens as the size grows without a proof. A search that enumerates constructions is a third route, and it has become practical as the enumeration has been parallelized. A counterexample at a size that a person would not draw by hand is the kind of result that a search produces first.

Work in *Science* on 14 December describes a program that enumerates the graphs of a family up to 20 vertices and computes the invariant that the conjecture constrains. The authors report a graph on 18 vertices whose invariant is one less than the conjecture allows, and they verify the value with an independent solver.

Dating from 1983, the conjecture asserted a bound that held for every graph the original author could construct, and the authors report that their counterexample sits at the smallest size where the enumeration is complete. A search of the smaller sizes found no exception, which is why the conjecture survived.

Randomness plays no part in the construction, since the authors describe the graph as a blow-up of a smaller one along a cycle. The blow-up reduces the invariant by one for a family of parameters, which turns the single counterexample into an infinite family and breaks the conjecture in general rather than at a point.

Verification is the part the authors emphasize, since a search that reports a counterexample can be wrong about the invariant. They check each with two independent algorithms and with a certificate that a third program verifies in a second. They release the certificates with the paper.

Open questions rather than a collapse are the consequence for the field, and the authors identify the modified bound that their family satisfies and conjecture that it holds. The enumeration supports the new bound up to 18 vertices. A proof of the modified statement is what they invite, and they note that their construction suggests the form that a proof would take.

The transferable part is the method, and the authors argue that the enumeration of constructions at 20 vertices is now cheap on a cluster and that several conjectures in the same area have the shape that a search can test. They have run the program against four others and found one more exception, which they describe in a companion note.
