---
slug: "a-plasma-proteomics-model-diagnoses-six-dementia-linked-conditions-at-once"
title: "A plasma proteomics model diagnoses six dementia-linked conditions at once"
date: "2026-03-31T16:30:00+08:00"
categories: [science]
description: "A deep joint-learning model trained on plasma proteomics from 17,187 people returns simultaneous probabilities for six conditions associated with dementia, with cross-validated balanced accuracy of 70 to 95 per cent, *Nature Medicine* reports."
---

Dementia is rarely one pathology, and a patient often carries a mixture of vascular, amyloid, tau and other changes. A diagnosis that names a single cause therefore misses part of the picture, and clinical management suffers for it. Sensitive and scalable biomarkers exist for a few neuropathologies and not for most. Plasma is the sample that a scalable test would use. A mixture of pathologies is the normal case, and a single-cause test is the wrong instrument for it. A test that names one condition hides the others, which is the diagnostic failure the model is built to avoid.

The authors built ProtAIDe-Dx, a deep joint-learning model trained on plasma proteomics from 17,187 patients and controls, with a mean age of 70.3 years and 53.2 per cent women. The model returns probabilistic diagnoses across six conditions associated with dementia in ageing. Performance was measured by cross-validation. The paper appeared in *Nature Medicine* on 31 March. Most neuropathologies have no in vivo marker, which is why a panel rather than a single analyte is the goal. Seventeen thousand participants is a cohort large enough to train a model with many parameters.

Cross-validated balanced classification accuracy is 70 to 95 per cent, and the area under the curve exceeds the usual threshold for a useful test. The model reports six conditions simultaneously rather than one against the rest. Cross-validation is the estimate reported, and an external cohort would be the stronger test.

Joint learning is what makes simultaneous output possible, since the model shares representations across conditions and uses the correlation between them. A one-versus-rest design would treat each condition independently and lose the information that co-pathology carries. Plasma proteomics supplies hundreds of proteins at once, and the model's task is to find the combinations that separate conditions. A range of 70 to 95 per cent across six conditions says the difficulty is uneven. Sharing representations is the technical choice, and it is what allows one sample to answer six questions.

Accuracy is measured against a reference diagnosis, and that reference is clinical rather than pathological in most cohorts. Balanced accuracy averages classes of unequal size, and a 70 per cent floor means one condition is much harder than the others. Plasma proteomics platforms differ in the proteins they measure, so a model trained on one may not transfer. Co-pathology means the labels are correlated, and a model that ignores that correlation discards signal. A clinical reference diagnosis is itself uncertain, which caps the accuracy any model can reach.

A test that returns six probabilities supports a clinician who is deciding what to investigate next. The next step is prospective validation in a population that was not enriched for dementia. Whether the model can be reduced to a panel of a few proteins is the question that decides whether it becomes affordable. Platform differences are the transfer problem, since protein panels are not standardized across laboratories.
