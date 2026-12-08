---
slug: "apple-watch-data-predict-peak-oxygen-uptake-in-a-free-living-heart-failure-cohort"
title: "Apple Watch data predict peak oxygen uptake in a free-living heart failure cohort"
date: "2026-03-20T11:20:00+08:00"
categories: [science]
description: "A deep learning model trained on Apple Watch data from 154 free-living heart failure patients, and validated on 63 others over a median of 94.5 days, estimates peak oxygen uptake measured by cardiopulmonary exercise testing, *Nature Medicine* reports."
---

Heart failure cycles between remission and exacerbation, and a clinic visit captures one point of that cycle. Static measures such as ejection fraction describe the heart and not the patient's capacity on a given day. Consumer wearables record continuously, and their use for heart failure has been little studied. A visit every few months cannot describe a cycle that turns in days. Remission and exacerbation are the two states, and a wearable is the only instrument that sees both.

The authors followed free-living patients in the TRUE-HF study for a median of 94.5 days. They trained a deep learning model on Apple Watch data from 154 patients, 46 women and 108 men, and validated it on a held-out set of 63 patients, 24 women and 39 men. The target was peak oxygen uptake measured by in-clinic cardiopulmonary exercise testing. The paper appeared in *Nature Medicine* on 20 March. Ejection fraction is a pump measurement and not a statement about what the patient can do. Ninety-four days of free-living data is a record of ordinary activity rather than of a laboratory protocol.

Estimates of peak oxygen uptake come from wearable data, and the validation set holds patients the model never saw. The cohort is small by the standards of wearable studies and large by the standards of exercise testing. A held-out set of 63 patients is small, and the confidence interval on the error is correspondingly wide.

Peak oxygen uptake is the gold standard for functional capacity because it integrates cardiac output, pulmonary exchange and muscle use. A wearable sees heart rate, motion and rhythm, and the model's task is to infer the integrated quantity from those surrogates. Daily recording captures the days around a test, which a single clinic measurement does not. Estimating a laboratory quantity from daily data is a surrogate-endpoint claim. Cardiac output, gas exchange and muscle metabolism all enter the peak value, and a wrist sensor sees none of them directly.

Reference testing is a maximal effort on a bicycle or a treadmill, and a patient who stops early produces a number that is not a true peak. Wrist photoplethysmography is noisy during motion, which is exactly when the signal matters. The cohort is single-centre, and Apple Watch hardware changes between generations. The days around a test give the model context that a single measurement cannot. A submaximal effort produces a peak that is low for reasons unrelated to the disease.

A daily estimate of functional capacity would let a clinic see a decline before an admission. Whether the model predicts an exacerbation rather than reflecting one is the harder question. Regulatory clearance would require a prospective trial with a clinical endpoint. Motion artefact is the known weakness of wrist optical sensing during exertion. A test that needs a laboratory and a maximal effort cannot be repeated weekly, and that is the gap a wearable fills.
A wearable that reports a number every day also changes what a patient does with it, and that behavioural effect is unmeasured.
