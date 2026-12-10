---
slug: "algorithm-support-lifts-accuracy-and-widens-the-skin-tone-gap"
title: "Algorithm support raises accuracy while widening the skin-tone gap"
date: "2024-02-20T19:10:00+08:00"
categories: [science]
description: "In a teledermatology simulation with 848 physicians from 39 countries, fair decision support raised diagnostic accuracy by more than a third while widening the gap between light and dark skin for generalists, the authors report in *Nature Medicine*."
---

Physicians and image classifiers both err more often on skin they have seen less of, and a tool built to help the first can inherit the second's blind spots. Whether a physician and an algorithm together do better than either alone is an empirical question about the pair, not about the model, and it has rarely been tested at the scale a deployment would involve. Both parties also learn from the same skewed image collections, so their errors are not independent events.

The authors ran a store-and-forward teledermatology simulation with 389 board-certified dermatologists and 459 primary-care physicians from 39 countries. Each participant saw 364 images spanning 46 skin diseases and submitted up to four differential diagnoses, first unaided and then with the output of a deep learning system whose performance had been equalized across skin tones. Images were drawn from a set that deliberately oversampled dark skin, since otherwise the comparison could not be made at all. The pairing of each physician with the model output was fixed, so a gain cannot be credited to a lucky match.

Unaided, specialists reached 38 per cent accuracy and generalists 19 per cent. Both groups were four percentage points less accurate on images of dark skin than on light skin, a gap that held after the obvious confounders of image quality and disease mix were accounted for. A four-point deficit is small in isolation and consistent across both groups, which is what makes it structural rather than a sampling accident. Neither group, in other words, was working from a balanced picture of what skin disease looks like.

Support from the fair model raised accuracy by more than 33 per cent for both groups. For generalists it also widened the gap between tones, since the assistance helped most where the model was most confident and the physicians least, and that combination did not fall evenly across skin colours. Specialists gained without the same divergence. That asymmetry is what the headline number hides, since the aggregate gain is real and the distribution of it is not even.

The images are curated, the task stops at diagnosis rather than management, and the model was tuned for fairness before the experiment began, which is a favourable condition that deployed systems rarely meet. Participants also knew they were being studied, which tends to raise effort. Fairness was defined on a benchmark of images, and a benchmark is not a clinic, where lighting, cameras and the patient's own history differ.

A prospective deployment that measures diagnostic concordance and patient outcomes, rather than accuracy on a test set, would show whether the partnership holds in a clinic. The result already carries one lesson for procurement: an average gain and an even gain are different claims, and a vendor reporting the first has not shown the second. Regulators who ask for subgroup accuracy would at least make the asymmetry visible before procurement rather than after it. A tool that raises the average and leaves the tail where it was has moved the problem rather than solved it.
