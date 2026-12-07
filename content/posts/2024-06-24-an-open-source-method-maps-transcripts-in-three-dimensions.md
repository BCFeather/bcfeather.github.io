---
slug: "an-open-source-method-maps-transcripts-in-three-dimensions"
title: "An open-source method maps transcripts in three dimensions"
date: "2024-06-27T08:20:00+08:00"
categories: [science]
description: "Open-ST is a sequencing-based spatial transcriptomics resource, open in experiment and in code, that reaches subcellular resolution in mouse brain and reconstructs three-dimensional organization in human tumours and lymph nodes."
---

Spatial transcriptomics has been expensive, closed and mostly two-dimensional, and a field that cannot afford a method cannot check it. A paper in *Cell* publishes a protocol, a pipeline and the data. A capture array carries barcodes at fixed positions, and each transcript is tagged with the address where it was captured. Resolution comes from the array pitch and the diffusion of transcripts, and both are documented. A tumour margin is a place where a cell state can be read from its neighbours, and a section is a slice through that relation.

Chemistry here is a patterned array with barcoded capture probes, and the tissue is imaged after capture so that the transcripts can be assigned to a position. Registration is done from the image rather than from a fiducial grid. Haematoxylin and eosin staining after capture gives an image that can be registered against the array, and registration is the step that other methods solve with a grid. Three dimensions require serial sections and a computational reconstruction, and the alignment is the least glamorous part. A pipeline that runs on a workstation rather than a cluster is a pipeline a small group can use.

In mouse brain the method resolved transcripts at subcellular scale and rebuilt cell types from their expression, which is the benchmark that any new method has to pass. A brain is the standard because its anatomy is known. Sections of ten micrometres are cut, and a stack of sections is a volume if the sections are aligned. A method that is open can be audited, and spatial transcriptomics needs auditing because the field is young. A volume is also a coordinate frame, and a coordinate frame is what a pathologist needs to compare two samples.

Primary head and neck tumours, with patient-matched healthy and metastatic lymph nodes, were profiled in three dimensions and validated against imaging-based spatial methods. Agreement between two chemistries is the calibration. Head and neck tumours are heterogeneous, and a three-dimensional map shows that the interfaces are where the interesting states sit. Open data means the same section can be analysed again with a better alignment, and that is how the method will be improved.

Cell states organize around structures, and a three-dimensional map shows which interfaces are crowded with immune cells and which are not. A distance in a section is a distance in a tissue only if the section is representative. A lymph node is a structure with a known architecture, and the method recovered it, which is a fair test.

The method is cheap enough for a laboratory that is not a sequencing centre, and the code is on a public repository. Access is part of the claim, and it is the part that changes who does the work. Cost per section is the number that decides whether a laboratory can adopt a method, and the authors report a figure that is low.

Resolution is subcellular and the throughput is modest, so a whole organ at that scale remains out of reach. The trade-off is stated, and the protocol invites improvement. The code is on GitHub and the protocol is in the supplement, and replication is the claim being made.
