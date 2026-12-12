---
slug: "deepminds-alphadev-writes-a-faster-sort-into-the-standard-library"
title: "DeepMind's AlphaDev writes a faster sort into the standard library"
date: "2023-06-07T19:10:00+08:00"
categories: [technology]
description: "An agent that treats assembly instructions as moves in a game found sorting routines up to 70 per cent quicker for short lists, and one of them is now in LLVM's standard library, *Nature* reports."
---

An agent built by DeepMind to play assembly language as though it were a board game has produced sorting routines that are faster than the ones human programmers have refined for decades, and one set of them entered the standard C++ library used by compilers this year. *Nature* published the work on 7 June, with the routines and the agent's design.

The program, called AlphaDev, was given the registers and the instruction set of a machine and asked to produce a sequence that puts numbers in order. It received no example code. Its reward was the number of instructions executed and the correctness of the output, and from those two signals it built up short routines by assembling moves that a compiler would not have chosen.

For lists of three, four and five items the routines it found run up to 70 per cent faster than the versions in the standard library, which matters more than the size of that list suggests, because sorting short runs is the part of a larger sort that is executed most often. When the agent's ideas were applied to longer sequences, a test on 250,000 values ran about 1.7 per cent faster, a margin that arrives without any change to the algorithm's structure.

The same approach improved a hash function for keys of nine to sixteen bytes by around 30 per cent. DeepMind submitted both changes to LLVM, the compiler infrastructure behind clang, and the sorting routines were accepted after review, the first replacement of those particular pieces of code in more than a decade.

There are limits worth stating plainly. The gains were measured on one processor and one compiler, they come from an exhaustive search over a small space, and a routine that is correct for every input had to be proved so by the people who reviewed it rather than by the agent that proposed it. The agent's search cost is also far larger than the cost of writing the code it replaced, which is why the method was pointed at routines that every program runs.

What the result shows is narrower than a claim about machine-written software and more useful. Instruction scheduling is a search problem with a measurable objective, the objective can be handed to a learning system, and the artefacts of that search can be dropped into an ordinary toolchain where nobody has to know where they came from.