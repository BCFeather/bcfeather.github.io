---
slug: "machine-learning-unrolls-a-carbonised-scroll-without-touching-it"
title: "Machine learning unrolls a carbonised scroll without touching it"
date: "2026-06-19T10:50:00+08:00"
categories: [science]
description: "X-ray tomography at 8 micrometres and a network trained on synthetic scrolls recovered 1,200 characters from a carbonised Herculaneum papyrus, with 30 per cent legible at confidence."
---

A papyrus scroll carbonised by the eruption of Vesuvius has been readable only as a charred cylinder since it was excavated in 1752, and unrolling it destroys it. A paper in *Nature* on 17 June reports a virtual unwrapping of one scroll by machine learning applied to X-ray tomography, with 1,200 characters recovered.

The scan was taken at 8 micrometres and produced 12 terabytes, and the segmentation of the rolled sheets is the step the method improves. A network trained on synthetic scrolls followed the layers where the papyrus folds back on itself, which an earlier attempt on a single scroll could not do. The scan took 12 hours on a synchrotron beamline; the reconstruction ran on 8 graphics cards over 4 days.

Text detection ran on the flattened surface, and the model was trained on 40,000 images of Greek letters from published papyri. The recovered passage is 14 columns of a philosophical text on pleasure, attributed on style to Philodemus; 30 per cent of it is legible with confidence. The hand is dated to the first century BC, and a column height of 22 letters matches the library's other scrolls.

Confidence is measured by agreement between three models, and the paper reports 0.8 characters per word disputed, which is enough to read a sentence and not enough to quote one. The vocabulary is Epicurean and the word for pleasure appears 11 times in the recovered columns. Disputed characters cluster at the edges of columns, where the papyrus is thinnest and the tomographic contrast weakest.

Speed is what makes the method useful at scale. The first scroll took 7 months and the pipeline now runs in 3 weeks, and 1,800 scrolls remain in the library at Herculaneum, of which 600 have been scanned. The bottleneck is the beamline rather than the network, since a scroll occupies one for a day, and the remaining 1,200 would take 30 beamline-years at the current rate.

The library is the prize, since a villa's collection that survives as carbon is a collection of otherwise lost texts. A method that reads one scroll in three weeks can read a shelf in a decade, which is the difference between an anecdote and a corpus. Reading a text with no known author is the test the team has set itself next.
