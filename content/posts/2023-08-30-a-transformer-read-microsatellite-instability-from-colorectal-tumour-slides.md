---
slug: "a-transformer-read-microsatellite-instability-from-colorectal-tumour-slides"
title: "A transformer read microsatellite instability from colorectal tumour slides"
date: "2023-08-30T15:30:00+08:00"
categories: [science]
description: "Trained on more than 13,000 patients from 16 cohorts, a transformer pipeline predicted microsatellite instability from routine histology with a sensitivity of 0.99 and a negative predictive value above 0.99, *Cancer Cell* reports."
---

Microsatellite instability decides treatment in colorectal cancer: it identifies the tumours that respond to checkpoint blockade and the ones that carry Lynch syndrome, and it is measured by sequencing or by immunohistochemistry on every resection. Attention over patches lets the model weight the regions that carry the signal, which is closer to how a pathologist scans a slide than a fixed grid of tiles is.

Both methods cost money and time, and both are unavailable in the settings where colorectal cancer is most common. A model that could read the status from the haematoxylin and eosin slide that every patient already has would change the triage, and convolutional networks have been tried for it with modest success. Training used only the slide-level biomarker label, so no region annotations were needed and the model could be built from routine archives.

Their architecture replaces the convolutional backbone with a transformer. A pre-trained transformer encoder reads image patches, a second transformer aggregates the patches into a slide-level representation, and the whole pipeline is trained end to end on the biomarker rather than on hand-crafted features. The negative predictive value is stable across the 16 cohorts, which suggests the model has learned morphology rather than the staining protocol of one laboratory.

Scale is what makes the result credible: more than 13,000 patients from 16 colorectal cancer cohorts, which is an order of magnitude larger than the studies that came before. On surgical resections the model reached a sensitivity of 0.99 with a negative predictive value above 0.99 for microsatellite instability, as reported in *Cancer Cell* on 30 August. Biopsies are smaller, distorted by the endoscope and often fragmented, and the transfer of performance to them is the strongest evidence that the representation generalises.

The clinically interesting finding concerned biopsies. A model trained only on resection specimens reached clinical-grade performance on endoscopic biopsy tissue, which is the sample that exists before surgery and the one that decides whether a patient goes to immunotherapy first. Interpretability was assessed by attention maps, and the regions the model highlighted corresponded to tumour, stroma and lymphoid aggregates.

A high negative predictive value is the useful property here. The test can rule out instability and spare the sequencing, and the small number of cases it flags can be confirmed by the standard method, which is a workflow, and not a replacement. Lynch syndrome screening is the other use, since instability in a young patient triggers germline testing, and a slide-based triage would shorten that pathway.

Slide preparation differs between laboratories in stain intensity, scanner and section thickness, and 16 cohorts is evidence of robustness instead of proof of it. A prospective deployment in one health system is the next test, and none has been published in a health system so far. Deployment would require regulatory clearance as a diagnostic aid, and no such approval exists for a pathology foundation model in any jurisdiction.
