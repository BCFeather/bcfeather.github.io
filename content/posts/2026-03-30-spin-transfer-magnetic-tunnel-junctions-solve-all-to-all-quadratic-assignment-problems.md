---
slug: "spin-transfer-magnetic-tunnel-junctions-solve-all-to-all-quadratic-assignment-problems"
title: "Spin-transfer magnetic tunnel junctions solve all-to-all quadratic assignment problems"
date: "2026-03-30T13:08:00+08:00"
categories: [science]
description: "A scalable probabilistic processor built from spin-transfer-torque magnetic tunnel junctions solves all-to-all connected quadratic assignment problems, an optimization route that avoids the energy cost of conventional search, *Nature Communications* reports."
---

Combinatorial optimization is slow and energy-hungry on a conventional processor, because the search is sequential and the state space grows factorially. Quantum annealers offer a different route and are still early. Probabilistic computing sits between them, using stochastic devices to explore a landscape in parallel. A conventional processor explores a landscape one step at a time, which is why the search is slow. Stochastic devices explore in parallel, and parallel exploration is the whole point of the approach. A factorial state space is the reason a sequential search cannot be rescued by a faster clock.

The authors built a probabilistic processor from spin-transfer-torque magnetic tunnel junctions and demonstrated it on quadratic assignment problems with all-to-all connectivity. The paper appeared in *Nature Communications* on 30 March. A stochastic bit is a physical device, and its switching probability is the control variable. All-to-all coupling is the hard part of any Ising machine, since wiring grows with the square of the node count. The junctions are the compute elements and the couplings, so the device has no separate memory.

The system solves all-to-all connected quadratic assignment problems experimentally. Scalability is the claim, since a device that only handles a small graph is a demonstration rather than a processor. Relaxation towards low energy is the computation, and the temperature schedule is what guides it.

A magnetic tunnel junction is a stochastic bit whose switching probability is set by a bias, and a network of them encodes the coupling terms of an optimization problem. All-to-all connectivity is what makes the mapping general, because a graph with arbitrary couplings needs every pair to interact. The stochastic dynamics then relax towards low-energy configurations. A benchmark against simulated annealing on the same instances is the missing comparison. Wiring bounds the graph size, and the bound is a layout problem rather than a device problem. A device with no memory hierarchy avoids the shuttling that dominates a conventional solver.

Experimental demonstration on a class of problems is not a benchmark against specialized algorithms. All-to-all connectivity on a chip is bounded by wiring, and the largest graph that fits is the practical limit. The comparison to simulated annealing on the same instances is what would establish an advantage. Scheduling and placement are quadratic assignment problems, which is why the class was chosen. Energy per solution is the metric that decides whether a device replaces an algorithm. A layout that fits a thousand nodes is a processor, and one that fits ten is a demonstration.

Quadratic assignment covers scheduling, placement and matching, so a device that solves it has a wide application surface. Whether the processor scales to instances where conventional solvers struggle is the test. The energy per solution is the metric that would decide adoption. Scaling past the instances where solvers struggle is the test of a processor rather than of a demo. A device that replaces an algorithm has to win on energy as well as on time.
