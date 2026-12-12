---
slug: "one-fundus-image-dates-diabetic-retinopathy-progression"
title: "One fundus image dates diabetic retinopathy progression within five years"
date: "2024-01-08T11:05:00+08:00"
categories: [technology]
description: "A deep learning system trained on more than 800,000 retinal photographs, described in *Nature Medicine*, predicts when diabetic retinopathy will progress and would stretch the average screening interval from twelve months to nearly 32."
---

Screening for diabetic retinopathy runs on a calendar, because the risk of progression varies between patients in ways a single examination cannot show. A deep learning system described in *Nature Medicine* on 4 January estimates the time to progression from fundus photographs alone, and its authors argue that the estimate could replace the fixed annual review with an interval fitted to each patient.

Training drew on 717,308 images from 179,327 people with diabetes for pretraining, followed by 118,868 images from 29,868 people in a multiethnic dataset for the supervised stage. The model, called DeepDR Plus, outputs a risk of progression at each year up to five, and the validation measured how well the ranking of patients matched the order in which their disease actually advanced.

Discrimination sat between 0.754 and 0.846 on the concordance index across the horizons tested, with integrated Brier scores from 0.153 to 0.241, which places the prediction well above chance without claiming precision at the individual level. Applied to a clinical workflow, the model shifted the recommended interval for 30.62 per cent of patients to one year, 20.00 per cent to two, 19.63 per cent to three, 11.85 per cent to four and 17.89 per cent to five, raising the mean interval from 12 months to 31.97. Delayed detection of progression to vision-threatening disease came to 0.18 per cent of the cohort.

Images alone carry the prediction, which is what makes the deployment plausible in clinics that have a camera and no grading service. The system was also tested in real-world cohorts rather than only in the held-out split, and the authors report the interval shifts that would follow from acting on its output, a step that most imaging models omit.

Several things keep the result short of practice. The 0.18 per cent figure describes delay under a recommended schedule, not the outcomes of patients who actually waited, and a screening interval stretched to five years assumes that patients return when told. Cameras differ in sensor, illumination and compression, so a model trained on one manufacturer's images needs recalibration before it reads another's. The study also cannot say whether earlier detection changes vision, since the endpoint is progression as graded rather than sight lost.

The trial that would settle the question randomises patients to model-guided intervals or annual review and counts cases of vision-threatening retinopathy found late. Until one reports, the contribution here is a prediction that can be checked against the images already in an archive, which is a cheaper test of the idea than a screening programme.