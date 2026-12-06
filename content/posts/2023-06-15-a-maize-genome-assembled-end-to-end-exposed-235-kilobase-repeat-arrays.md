---
slug: "a-maize-genome-assembled-end-to-end-exposed-235-kilobase-repeat-arrays"
title: "A maize genome assembled end to end exposed 235-kilobase repeat arrays"
date: "2023-06-15T15:15:00+08:00"
categories: [science]
description: "Long-read sequencing produced a 2,178.6-megabase telomere-to-telomere assembly of the maize line Mo17, with each chromosome in a single contig and every centromere resolved, *Nature Genetics* reports."
---

Plant genomes are mostly repeats, and the repeats are where the assembly stops. Maize is the extreme case among crops: more than eighty per cent of its genome is transposable elements, and short reads collapse them into a fraction of their true length. Maize is the crop where the repeat problem has been most expensive, since a collapsed assembly turns thousands of structural variants into apparent absence.

A telomere-to-telomere assembly has now been finished for the maize inbred line Mo17, using ultralong Oxford Nanopore reads and PacBio HiFi reads at deep coverage. Each chromosome is traversed by a single contig. The genome is 2,178.6 megabases with a base accuracy above 99.99 per cent, and the details are in *Nature Genetics* on 15 June. Ultralong reads run to hundreds of kilobases, long enough to cross an entire repeat array in one pass.

What the assembly shows is the architecture of the parts that were previously unreadable. Simple-sequence arrays of TAG trinucleotides run up to 235 kilobases without interruption, which is an order of magnitude beyond what short-read assembly can resolve. Arrays of that length are invisible to short reads and unstable in bacterial artificial chromosomes, which is why the earlier reference left them as gaps or as collapses.

The nucleolar organizer region came out whole: a 26.8 megabase array carrying 2,974 copies of the 45S ribosomal RNA gene, with the duplication and transposon insertion patterns that produced it. All ten centromeres were assembled too, which allowed the repeat content of CentC-rich and CentC-poor centromeres to be compared directly. Ribosomal DNA at that copy number is a large fraction of the genome's transcription and an equally large fraction of its assembly problem, since the copies are nearly identical.

Why this matters is not only the sequence. Maize heterosis and the widespread structural variation between inbreds depend on repeats that recombine illegitimately, and a reference that resolves them lets structural variants be called instead of inferred. A centromere resolved into CentC-rich and CentC-poor regions also gives breeders a way to ask whether a meiotic drive element or a segregation distortion locus sits in one of them.

One inbred is one genome. Mo17 is a classic line, but B73 remains the reference, and the differences between them are exactly the kind of structural variation that a single assembly cannot describe. Pangenomes, not finished genomes, are where the field is heading. A pangenome built from several inbreds, which the same read technology now makes affordable, is the obvious next step.

The methods also carry a warning about cost and skill. Ultralong reads at this depth, plus the assembly and validation work, are within reach of a major centre and not of a small breeding programme, and the assemblies that follow will be judged by whether they change what breeders can select for. Whether the assembly changes what breeders can select for is the test, and the first place it will show is in structural variants that were previously scored as absent markers.
