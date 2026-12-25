---
slug: "a-charge-aware-potential-scales-linearly-and-reproduces-molten-salt-densities"
title: "A charge-aware potential scales linearly and reproduces molten salt densities"
date: "2026-12-17T15:05:00+08:00"
categories: [science]
description: "A machine-learned potential that equilibrates atomic charges from local neighbours instead of solving a global system reaches linear scaling and gets the structure of a molten salt right, its authors report in Nature Computational Science."
---

Machine-learned interatomic potentials now carry most molecular dynamics run at density-functional accuracy, and the leading architectures treat atoms as neutral, which serves where bonding is covalent. In a molten salt, charge decides the structure. At the interface between a solid electrolyte and lithium, it decides which reaction runs. Charge-aware models exist, and they pay for their electrostatics with a global solve at every step, so the cost grows faster than the atom count.

A paper in *Nature Computational Science* on 11 December replaces that solve with a local scheme. Charge-equilibrated TensorNet assigns each atom a charge through an equilibration step that can be solved analytically from its neighbours, which makes the cost linear in atom count rather than cubic. Training drew on a dataset spanning 86 elements, built from distorted structures and high-temperature ab initio molecular dynamics.

Accuracy holds on the benchmarks that the field uses for charged systems. Energy errors stay below 1 meV per atom on four test sets, with the charged silver trimer as the exception, and force errors stay below 20 millielectronvolts per ångström. On standard materials benchmarks the potential matches the leading charge-agnostic models, and the difference appears where electrostatics dominate: molten NaCl-CaCl\(_{2}\) keeps the structure and the density that charge-blind models miss.

Beyond structure, the paper tests dynamics in a memory alloy and at a battery interface. The potential reproduces the crystallization of Ge\(_{1}\)Sb\(_{2}\)Te\(_{4}\), the phase-change memory alloy, which a charge-agnostic model gets wrong. Fine-tuned on the relevant chemistry, it also follows reactions at a Li/Li\(_{6}\)PS\(_{5}\)Cl interface and runs under an applied electrochemical potential, the condition a battery electrolyte actually meets.

Linear scaling is the practical point. A cubic solve caps a simulation at tens of thousands of atoms, and an electrochemical interface needs a cell wide enough to hold a space-charge layer and a run long enough to watch it form. Removing the global solve brings those sizes within reach of ordinary hardware. The paper demonstrates cells larger than the cubic models could carry.

The benchmarks remain small charged clusters and liquid cells, and the training set fixes what the model can be asked. Local equilibration assumes that charge rearranges over a short range, an assumption that holds for ionic liquids and weakens where a metallic electrode polarizes an entire cell. Agreement with experiment at the electrolyte interface is the test outstanding, and it is the one that would decide whether the architecture replaces the global solve or sits beside it.
