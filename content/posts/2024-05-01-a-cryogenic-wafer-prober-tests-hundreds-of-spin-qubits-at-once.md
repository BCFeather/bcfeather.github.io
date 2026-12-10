---
slug: "a-cryogenic-wafer-prober-tests-hundreds-of-spin-qubits-at-once"
title: "A cryogenic wafer prober tests hundreds of spin qubits at once"
date: "2024-05-01T13:03:00+08:00"
categories: [technology]
description: "A 300-mm prober cooled to 1.6 kelvin measured hundreds of industry-fabricated silicon spin qubit devices, automating the operating point of each and showing that CMOS-scale processing keeps disorder low."
---

A quantum processor needs millions of qubits, and a laboratory that tests one device a day will never supply them. The bottleneck is the statistics of a manufacturing line rather than the physics of a qubit, since yield and variation decide whether a technology can be built at all. A million qubits is a manufacturing target, and manufacturing targets are met with statistics rather than with heroics.

A paper in *Nature* on 1 May reports a testing route borrowed from the chip industry. The authors use a cryogenic wafer prober that holds a 300-millimetre wafer at 1.6 kelvin and measures hundreds of spin qubit devices fabricated on it, one after another, without warming the wafer between devices. A prober holds a wafer on a chuck and steps a probe card across it, and the cold version of the same tool does this at liquid helium temperatures.

Silicon spin qubits are attractive because they are made in a CMOS-compatible process, and the same compatibility is what makes wafer-scale testing possible. A device that can be measured on a prober is a device that can be screened the way a transistor is screened, and screening is what turns a laboratory result into a yield. A technology that cannot be screened cannot be yielded, and a technology that cannot be yielded cannot be sold.

Measurements map the transition of single electrons across a full wafer, and the analysis of operating voltages gives a distribution rather than a number. A narrow distribution across 300 millimetres is evidence that the fabrication process controls disorder, and the authors attribute the narrowness to process optimization rather than to luck. A median voltage says nothing on its own, while a tail that reaches outside the control window kills a design.

Automation is the practical advance. Finding the operating point of a spin qubit is a search over gate voltages, and doing it by hand for a thousand devices is not a plan. The prober runs the search for every device in the array and returns a table that a process engineer can act on. Each search is a sequence of gate sweeps, and the prober records where a single electron enters the dot and where it leaves.

Temperature is a reminder of what is not solved. A prober at 1.6 kelvin is a tool for characterization and not for operation, since a real processor has to run its qubits and its control electronics in the same cryostat. Recent work on hot qubits is aimed at that gap. Running qubits and their control electronics inside one cryostat is a packaging problem that no prober solves.

Yield is the result that matters to a fab. A spin qubit technology that reaches the variation of a mature CMOS node would be manufacturable in a way that superconducting circuits, built one dilution refrigerator at a time, are not. A fab that already owns 300-millimetre tools can adopt the process without building a new line.
