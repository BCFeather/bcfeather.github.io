---
slug: "mobile-robots-ran-an-exploratory-chemistry-lab-on-equipment-that-people-also-use"
title: "Mobile robots ran an exploratory chemistry lab on equipment that people also use"
date: "2024-11-30T09:00:00+08:00"
categories: [technology]
description: "Robots that walk between instruments, run liquid chromatography and benchtop NMR, and decide what to make next were tested on three exploratory reactions, with reproducibility checked automatically."
---

An autonomous laboratory usually means a sealed box with a robot arm inside it, built for one class of reaction and unable to use the instruments that a chemistry department already owns. The economics of that are poor, because a bespoke enclosure costs more than the science it produces. A sealed enclosure also cannot use the mass spectrometer the department already maintains, so the science it can do is the science its builder anticipated.

Burger and colleagues took the opposite approach, publishing in *Nature* on 6 November. Their platform uses mobile robots that move between standard equipment, operate it through its own controls, and share it with human researchers rather than monopolising it. The robots are mobile manipulators that navigate a laboratory, load a sample and press the buttons on an instrument.

Workflow combines the robots, an automated synthesis platform, a liquid chromatography-mass spectrometer and a benchtop nuclear magnetic resonance spectrometer. Two orthogonal measurements is the minimum for deciding whether a reaction worked, and most autonomous systems have only one. Operating equipment through its own interface is slower than integration and requires no modification of the instrument. A shared instrument is available between experiments rather than around the clock, which is a constraint and also a form of insurance.

A heuristic decision-maker reads the measurements, selects the reactions to carry forward and checks the reproducibility of any screening hit by repeating it. The repetition step is the one that manual chemistry does informally and that an automated system has to be told to do. A heuristic is weaker than a learned policy and easier to audit, which matters when the system chooses which molecule to make next.

Three areas tested the approach: structural diversification chemistry, supramolecular host-guest chemistry and photochemical synthesis. The second is the hardest, because a host-guest reaction can yield several assemblies and the decision is about which product distribution is interesting. Structural diversification is a problem of enumerating analogues, and supramolecular chemistry is a problem of recognising an assembly.

In the supramolecular case the authors extended the loop to a function assay, measuring binding rather than structure and using the binding result to choose the next host. That closes the loop on a property rather than on a yield, which is what exploratory chemistry actually optimises. A function assay closes the loop on binding rather than on yield, which is what a supramolecular chemist wants to optimise.

The limits are about dexterity and about trust. A robot that operates a shared instrument has to be safe around people, and a laboratory that lets it run overnight has to accept that it will sometimes break something. Neither problem is solved here, and both are cheaper to solve than a new building. A robot that shares a bench with people has to be safe around them, and no current standard covers that case. A mobile manipulator costs a fraction of a bespoke enclosure, which is the argument for the approach.
