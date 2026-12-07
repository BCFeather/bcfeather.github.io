---
slug: "a-network-trained-on-raw-spirograms-finds-sixty-seven-new-loci-for-copd"
title: "A network trained on raw spirograms finds sixty-seven new loci for COPD"
date: "2023-04-17T14:05:00+08:00"
categories: [science]
description: "A deep convolutional network trained on noisy clinical labels predicts chronic obstructive pulmonary disease from raw spirograms, and its liability score replicates known loci and adds 67 new ones, as reported in *Nature Genetics*."
---

Chronic obstructive pulmonary disease is diagnosed by a threshold: a ratio of two spirometry volumes below a cut-off, adjusted for age and height. That definition is clinically useful and genetically wasteful, because a patient just above the line is treated as healthy and a patient just below is treated as a case, and both carry the same underlying liability. A test that treats a threshold as a diagnosis therefore discards the information in the distance from it. A paper in *Nature Genetics* from Google Health AI replaces the threshold with a continuous score learned from the raw curves.

What the authors train is a convolutional network on spirograms, the full flow-volume traces, with labels taken from self-report and from diagnostic codes rather than from expert adjudication. Those labels are noisy, and the authors use that noise deliberately: a network trained to predict a noisy label from a rich input can end up estimating the underlying quantity better than the label itself.

That score discriminates cases from controls, predicts hospitalisation for a COPD exacerbation without any clinical input beyond the spirometry trace, and associates with overall survival. Those are predictions of outcomes the label did not contain, which is the evidence that the network has learned something about the disease rather than about the coding practice of a hospital. A model that had merely memorised billing patterns would not forecast survival.

Genetics is where the method pays for itself. A genome-wide association study on the liability score replicated the loci already known for COPD and lung function and identified 67 new ones. A continuous phenotype has more power than a dichotomous one, so part of that gain is statistical, but the authors argue that part is also biological, because the score separates people whose spirometry is normal by the threshold but whose curves look like a mild case.

Transfer is the point of the framework, which the paper presents as such: use machine learning on raw measurements with medical-record labels to build a quantitative trait, then run genetics on the trait. No domain knowledge and no expert curation are required, which is what makes it applicable to diseases where adjudicated cohorts are small or expensive. The same recipe could be applied to any test that produces a curve rather than a number.

Caveats concern the labels and the population. Self-report and ICD codes carry ascertainment bias, and a score trained on them will inherit whatever biases exist in who gets tested. The cohort is a biobank, which is healthier and older than the population it is drawn from, and the spirometry was collected in a standardised setting rather than in a clinic where technique varies. Whether the score transfers to other health systems with different coding habits is an empirical question the paper does not answer. A model that reads the shape of a curve should travel better than one that reads a diagnosis code, and that is the argument for trying.
