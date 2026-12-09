---
slug: "a-catalogue-of-863-498-microbial-peptides-yielded-79-working-antibiotics"
title: "A catalogue of 863,498 microbial peptides yielded 79 working antibiotics"
date: "2024-07-04T09:45:00+08:00"
categories: [science]
description: "Machine learning applied to 63,410 metagenomes and 87,920 prokaryotic genomes produced a catalogue of 863,498 non-redundant antimicrobial peptides, and 79 of 100 synthesized candidates killed pathogens, the authors report in *Cell*."
---

Resistance outruns the antibiotic pipeline because discovery is expensive and slow. Most antibiotics in use came from soil bacteria grown in the laboratory, and the fraction that can be cultured is a small share of the microbes that exist. Sequence the DNA instead and the peptides are there in the data, waiting for a way to tell which ones kill bacteria and which do nothing. A peptide antibiotic is a short chain of amino acids that inserts into a membrane and opens a pore, and the sequence that does it is learnable from examples.

The authors trained a model to predict antimicrobial peptides from sequence and applied it to 63,410 metagenomes and 87,920 prokaryotic genomes from environmental and host-associated habitats. The output was AMPSphere, a catalogue of 863,498 non-redundant peptides, most of which match nothing in existing databases. Because the source was sequence rather than culture, the catalogue samples a range of habitats that a petri dish never reaches. Metagenomes sample whole communities, so a peptide encoded by a rare organism is present in the data even when the organism has never been seen.

The catalogue also carries evolutionary information. Many peptides appear to arise by duplication or by truncation of longer genes, and production varies by habitat, which suggests the molecules serve ecology rather than medicine. A peptide that a gut bacterium makes to compete with its neighbours is a candidate drug by accident, and the same logic explains why so many are membrane-active.

Validation was the part that mattered. One hundred peptides were synthesized and tested against clinically relevant drug-resistant pathogens and against human gut commensals, in culture and in animal models. Seventy-nine were active, and 63 of those targeted pathogens rather than commensals, which is the selectivity a therapeutic needs. The mechanism was membrane disruption, the oldest and least resistance-prone mode of action. Testing against commensals as well as pathogens is the check that separates a broad-spectrum toxin from a selective agent.

Membrane-active peptides have failed in the clinic before, usually on toxicity or on stability in blood. A peptide that lyses bacterial membranes can lyse red cells at a higher concentration, and the therapeutic window is narrow. Nothing in the abstract reports the window for these candidates. A catalogue of 863,498 sequences is also a prediction set, and the hit rate of 79 per cent applies to the hundred chosen for synthesis.

For antibiotic discovery the shift is from screening to design. A catalogue this size can be filtered for properties that matter in a drug, and the filters can be applied before any synthesis. The open release of the data is part of the strategy, since a resource of that scale is more useful to a field than a compound. The next step is chemistry, and chemistry is where most peptide programmes stop. Synthesis and testing of a hundred peptides is a small fraction of the catalogue, and the precision of the model at that scale is the number to watch.
