---
slug: "a-dna-tape-records-the-order-in-which-genes-fire"
title: "A DNA tape records the order in which genes fire"
date: "2022-07-27T09:23:00+08:00"
categories: [science]
description: "Retrons copy a barcode of each active gene into a growing stretch of DNA, so sequencing the array recovers the sequence of events inside a cell."
---

A cell that switches a gene on and then off leaves almost nothing behind, and a durable record of that order is what the new method supplies. Bacteria carry retrons, small elements that copy a short RNA into DNA, and the copied stretch can be pasted into an array that grows with each event. The design couples the two steps so that a gene that is active at a given moment contributes its own barcode at that moment.

The array is the tape and the barcode is the signal, and the order of the inserts is the order of expression. Sequencing the array at the end of an experiment therefore recovers a timeline and not a single snapshot, which is the difference that matters for a population of cells that respond at different speeds. No imaging is involved and the readout is a sequencing run that any laboratory can order.

Writing depends on a reverse transcriptase that travels with the retron RNA, and on a nuclease that opens the array at one end. Both activities are provided by the cell itself once the constructs are in place, which keeps the recording passive and lets it run for days without an external clock. The authors tune the rate so that inserts accumulate at a useful pace.

A barcode has to be distinguishable from its neighbours after it is written, and the paper uses stretches long enough to be unique but short enough to be copied in one pass. Errors that occur during copying are rare and they are detectable, because a corrupted barcode does not match any of the designed sequences and can be discarded during analysis. The authors report the error rate and the fraction of unusable inserts.

Validation comes from a case in which the answer is known in advance, and the tape reproduces that answer for single cells and for populations. The authors then record a response to a stimulus that arrives at different times in different cells and recover the spread of latencies, which is the kind of measurement that a bulk assay averages away. The recovery is noisy but the ordering holds.

A record that persists in DNA survives fixation and storage, so samples can be collected, frozen and sequenced later without losing the temporal information. That property separates this approach from fluorescent reporters that have to be watched while the cells are alive, and it makes the method suitable for tissue that cannot be imaged continuously. The authors demonstrate the point in a small animal model.

What the tape cannot do is record a gene that is never transcribed, and the resolution is set by how often an insert lands, and the biology being observed sets no limit at all. The authors treat the array as a log with a sampling interval, and they argue that a log of this kind is enough to order events in a response that unfolds over hours. The next step is to push the interval down towards minutes.
