---
slug: "a-pathology-model-trained-on-100-million-tissue-images-matched-specialist-systems-across-34-tasks"
title: "Training on 100 million tissue images matched specialist pathology systems across 34 tasks"
date: "2024-03-19T11:50:00+08:00"
categories: [science]
description: "A self-supervised vision model trained on more than 100 million images from diagnostic pathology slides performed at or above specialist level on 34 tasks, the authors report in *Nature Medicine*."
---

Computational pathology has been built label by label: a task, a dataset, an annotated cohort, a model. Whole slide images are gigapixel objects, and the annotation required for each new question scales with the number of questions rather than with the difficulty of any one of them. That cost is visible in the literature: models are published per task and rarely reused, because each new question needs its own annotations.

UNI takes the other route. The model is a vision transformer pretrained without labels on more than 100 million images drawn from over 100,000 diagnostic haematoxylin and eosin stained slides, more than 77 terabytes of data, across 20 major tissue types. The corpus spans the specimens a general pathology service sees, a deliberate choice in favour of breadth over depth.

Evaluation covered 34 representative computational pathology tasks of varying diagnostic difficulty. The model outperformed previous state of the art across that set, and the authors demonstrate capabilities the earlier task-specific systems did not have, including tissue classification that holds across magnifications and slide classification from a handful of class prototypes. Few shot classification matters most for rare entities, where a service may hold a dozen examples and no more. It is reported in *Nature Medicine* on 19 March.

Resolution agnosticism matters more than it sounds. A pathologist moves between magnifications to judge architecture and then nuclear detail, and a model tied to one magnification is blind to half of that reasoning. Few shot classification matters for the same reason: most diagnostic questions arrive with a dozen examples, not a thousand. A single representation also makes comparison between tasks possible, since the same features are probed, where task-specific models tune their features to each question.

The training objective is self-supervised, so the representation is learned from the structure of the images themselves rather than from labels attached to them. That is what allows one model to serve 34 tasks, and it is also why the model cannot be audited by inspecting its training targets, which were none. Self-supervision is what makes training at this scale possible, because labels for 100 million images do not exist.

Limits here attach to every foundation model in medicine. The pretraining corpus is haematoxylin and eosin only, and special stains, immunohistochemistry and frozen sections are different image distributions. The 34 tasks are curated benchmarks, not consecutive clinical cases. No prospective deployment is reported, and scanner and stain variation across laboratories is the failure mode that benchmarks hide best. Benchmark tasks are also drawn from the institutions that contributed slides, which inflates performance relative to a new laboratory.

Adoption will depend on whether a hospital's own slides fall inside the pretraining distribution, and on whether a model that cannot explain its attention is acceptable to a diagnostic discipline built on documented criteria. Those are regulatory and professional questions, and the technical one is now largely answered. The immediate use is triage and retrieval, and diagnosis is a separate claim that regulators will examine.
