---
slug: "whole-body-mri-at-0-05-tesla-resolved-organs-on-standard-wall-power"
title: "Whole-body MRI at 0.05 Tesla resolved organs on standard wall power"
date: "2024-05-12T10:26:00+08:00"
categories: [science]
description: "A shielding-free whole-body scanner using a permanent 0.05 Tesla magnet and deep-learning interference removal produced abdominal, lung and knee images in healthy adults on ordinary wall power."
---

Magnetic resonance imaging has depended on high-field superconducting magnets since the 1.5 Tesla scanner appeared in 1983, which limits access in low-resource settings. A paper in *Science* reported a whole-body scanner built around a permanent 0.05 Tesla magnet, with deep learning used to remove electromagnetic interference and no dedicated shielding room. The system runs on standard wall power and produced images of the abdomen, pelvis, lungs and knee in healthy adult volunteers.

Each protocol took eight minutes or less. T1-weighted, T2-weighted and balanced steady-state free-precession images were acquired at roughly 2.3 by 2.3 by 8.0 millimetre resolution, while diffusion-weighted images used about 5.0 by 5.0 by 8.0 millimetre voxels and were reconstructed at 1 by 1 by 4 millimetres. The scans distinguished prostate substructures, pulmonary vessels, articular cartilage and the posterior horn of the meniscus. The low field shortens tissue T1 relaxation times, and the intrinsic bSSFP signal remained relatively high because it depends mainly on the T2-to-T1 ratio.

Low-field imaging trades spatial resolution for cost, power and portability. A permanent magnet avoids cryogens and the high power draw of superconducting coils, while deep-learning reconstruction suppresses the interference that would otherwise degrade a shielding-free system. The shorter T1 values at low field help contrast sequences, and the bSSFP sequence exploits the favourable T2-to-T1 relationship to keep signal usable. The design targets routine anatomy rather than the fine detail of a 3 Tesla research scan.

The demonstration involved healthy volunteers and a small set of anatomical regions, so diagnostic accuracy in patients remains untested. In-plane resolution is coarser than clinical high-field MRI, and small lesions or subtle cartilage changes may be missed. Deep-learning interference removal can introduce artefacts if the training data do not cover a new site, and the scanner has not yet been validated against standard field systems for diagnostic decisions. Cost and deployment claims also need real-world testing outside a research laboratory.

Clinical studies should compare the scanner against 1.5 or 3 Tesla systems in patients with abdominal, musculoskeletal and lung disease. Larger cohorts would establish sensitivity and specificity for common findings, and standardised quality control would show whether deep-learning denoising generalises across sites. Engineering work can then reduce footprint and cost while preserving the image quality that proved adequate for gross anatomy.

The result shows that useful whole-body MRI need not start at 1.5 Tesla. A permanent low-field magnet, ordinary power and learned interference removal open a route to scanners that can be installed where superconducting systems are impractical. The immediate contribution is a working imaging platform, and the longer-term question is whether its resolution and contrast are sufficient for the clinical tasks that matter most in underserved settings.
