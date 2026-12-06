---
slug: "a-cloud-search-finds-a-hundred-thousand-new-rna-viruses"
title: "A cloud search finds a hundred thousand new RNA viruses"
date: "2022-01-26T11:58:00+08:00"
categories: [science]
description: "A sequence alignment infrastructure running on cloud computers searched 10.2 petabases of genetic data and found well over 100,000 previously unknown RNA viruses, expanding the known diversity of the group by roughly an order of magnitude."
---

Public sequence databases hold more genetic material than any group of researchers can read, and most of it has never been examined for the viruses it contains. The obstacle is computational: aligning query sequences against 20 petabases of assembled and unassembled data requires a search that scales with the corpus. An infrastructure described in *Nature* on 26 January 2022 was built for that scale and then pointed at the viral hallmark gene. The corpus grows faster than any single laboratory can search it, which is why the method had to be built around rented machines.

Searches targeted RNA-dependent RNA polymerase, the enzyme that all RNA viruses need to copy their genomes and that mutates slowly enough to be recognizable across distant relatives. Roughly 5.7 million biologically diverse samples, amounting to 10.2 petabases, were screened on cloud computing instances that were rented, filled and released rather than owned.

More than 100,000 novel RNA viruses came out of the screen, which expands the number of known species by about a factor of ten. Among them the authors describe relatives of coronaviruses, of hepatitis delta virus and of the large phages, and for each group they analyse where the sequences came from, which is a map of environmental reservoirs.

Expanding the tree changes what can be inferred from it. Evolutionary origins of viruses that emerge in human populations are usually reconstructed from a handful of close relatives, and a fuller tree puts those relatives in context. Surveillance benefits in the same way, because a probe designed against a narrow family misses the branches that sit between the known members. A probe designed from a narrow family of sequences will miss the branches that sit between the known members, and those branches are where the next emergence is likely to come from.

Sampling is biased by what has been sequenced, and what has been sequenced is biased towards organisms that people study, places where sampling is funded and environments that yield intact nucleic acid. A tenfold expansion of known diversity measured against that corpus is a statement about the database as much as about the world. The authors make the data and the tools free, which is the condition for anyone else to correct the bias.

Quality control matters at this scale. A search that returns 100,000 hits returns errors with them, and the paper filters by completeness of the polymerase gene, by genomic context and by the consistency of the alignment. The viruses characterized in detail are a small fraction of the total, and the rest sit in a database as sequences with a predicted host range and little else. Sequences that pass the filters are still predictions, and a prediction about host range is the easiest kind of claim for a later study to overturn.

The precedent is the useful part. Metagenomic discovery used to be limited by sequencing, then by assembly, and now by the cost of searching what has already been assembled. Cloud infrastructure that is provisioned for a run and then released changes the economics of that search, and the viral tree is only the first corpus to which it has been applied.
