---
slug: "gpt-4-recovers-the-typicality-that-people-judge"
title: "GPT-4 recovers the typicality that people judge"
date: "2023-11-30T15:40:00+08:00"
categories: [science]
description: "A measure of concept typicality built from GPT-4 embeddings tracks human judgments of how well an item represents a category, which supports the use of large language models as instruments for social-science measurement."
---

Concepts have structure. A robin is a better example of a bird than an ostrich is, and the gradient that people report when they judge exemplars is one of the most replicated findings in cognitive psychology, with consequences for how categories are learned, remembered and used in inference. Category structure is one of the most replicated findings in cognitive psychology. Typicality shapes learning, memory and inference in ways that a membership list cannot.

Measuring that gradient at scale has been slow, because typicality has to be elicited from people, item by item, and the resulting datasets are small and tied to the population that produced them. A model that could predict the judgments would be a measurement instrument. Eliciting typicality requires a respondent for every item, which limits the scale. Small datasets also tie the norms to the population that produced them.

The study reported in *Proceedings of the National Academy of Sciences* on 30 November builds the measure from GPT-4. A text document is embedded, a concept is embedded, and the similarity between them is taken as typicality, so that a single computation yields the quantity that a survey would otherwise have to ask about. Embeddings place a document and a concept in one space, and cosine distance is the measure. The computation is cheap, reproducible and available for any text in any language the model reads.

Predictions matched human typicality judgments across several datasets, including the classic norms and newer collections, and the model captured the graded ordering and not merely the yes-or-no membership. Classic norms and newer collections both reproduced, which spans several decades of methods. Graded ordering appeared, which a binary classifier could not produce.

Its result has a methodological consequence for the social sciences. If a language model reproduces a human judgment, then it can be used as a cheap and reproducible instrument for that judgment, which is what a survey is, and the instrument can be applied to texts that no respondent would ever be asked to rate. An instrument that reproduces a human judgment can be applied where no respondent could be asked. Text archives become measurable in a way that surveys never allowed.

Validity is the constraint. The model was trained on text written by people, so it inherits their associations, including the biases that a measurement instrument is supposed to detect. A model that agrees with the average judgment of its training corpus agrees with the average, and the disagreement of a subgroup is invisible. Bias is inherited from the corpus, and the instrument cannot see a subgroup that the average hides. Calibration against human ratings is therefore the price of using the tool.

An appropriate use is therefore a comparison across texts and a screening tool for hypotheses, with human validation on the constructs that matter. The paper makes the case that the instrument is good enough to be useful, and the case that it has to be calibrated before a number from it becomes a finding. Comparison across texts and screening of hypotheses is the appropriate use. A number from the model becomes a finding only after that calibration.
