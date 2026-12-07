---
slug: "routine-haematoxylin-slides-predict-who-will-answer-a-parp-inhibitor"
title: "Routine haematoxylin slides predict who will answer a PARP inhibitor"
date: "2026-11-30T13:40:00+08:00"
categories: [science]
description: "Trained on platinum-taxane outcomes as a surrogate and tested in 3,905 patients, a deep learning model reads standard H&E slides of high-grade serous ovarian cancer and separates risk groups that hold in a niraparib cohort of BRCA-wildtype patients."
---

PARP inhibitors changed the treatment of high-grade serous ovarian cancer, and the biomarkers used to decide who receives them remain imperfect. BRCA status covers part of the population, homologous recombination assays are slow and uneven between laboratories, and a test that needs new tissue is unavailable where the diagnosis was made elsewhere. Even the improved functional assays consume tissue that a small biopsy may not have. A group at the University of British Columbia has trained a model on the slides every one of those patients already has.

The input is a haematoxylin and eosin section, the routine stain that pathology departments produce by default. A deep learning framework learns tissue architecture from those images and outputs a risk score, without being told the genomic state or the treatment.

Labels were the obstacle, because large cohorts of patients treated with a PARP inhibitor and followed long enough do not exist. The authors used platinum-taxane response as a surrogate, on the argument that both drug classes exploit the same repair defect, and trained on 519 patients who received that chemotherapy.

Validation used two independent cohorts totalling 3,905 patients, and the model stratified them by overall survival despite variation in scanners, staining protocols and institutions. That robustness across centres is the part that matters for a test meant to be deployed outside the hospital that produced the training data, and the cohorts differ in size, country and follow-up, which is what makes a stable stratification informative.

The decisive test was prospective in design, if retrospective in data. Applied to 118 patients with BRCA-wildtype disease receiving first-line niraparib, the risk predictions associated with progression-free and overall survival independently of clinical covariates. This is the group where existing biomarkers give the least guidance, since these patients carry no BRCA mutation to justify treatment.

Limitations are those of a surrogate. Platinum response is not PARP inhibitor response, and a model trained on one can inherit the mismatch between them; the niraparib cohort is small and single-arm, so the association is not a randomized comparison. The authors also do not report performance in patients who received no PARP inhibitor, which is the comparison a clinician would want. Without it, the score ranks risk within a treated population and says nothing about who should be spared the drug, which is the decision most often contested at the bedside.

Deployment questions follow. A slide-based score can be computed at diagnosis for every patient at essentially no additional tissue cost, which is its attraction, but it also inherits the stain variability of the laboratory that produced the slide, and the paper's cross-centre validation covers a handful of sites rather than a health system. Prospective trials with the score as the entry criterion are the next step the authors propose. A score that drifts with staining time or fixation delay would be unusable in practice, and the paper reports no stress test of that kind.
