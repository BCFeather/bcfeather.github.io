---
slug: "human-ai-teams-lose-to-the-better-partner-on-decision-tasks"
title: "Human-AI teams lose to the better partner on decision tasks"
date: "2024-10-28T09:03:00+08:00"
categories: [technology]
description: "A meta-analysis of 106 experiments and 370 effect sizes finds human-AI combinations perform worse than the better of the two alone, with losses on decisions and gains on creative work."
---

The assumption behind most augmentation products is that a person plus a model beats either alone. The assumption is intuitive, it is rarely tested against the alternative it implies, and when it is tested it often fails. A product that asks a person to confirm a model's output has already decided which of the two is the senior partner.

Vaccaro, Almaatouq and colleagues tested it across the literature, publishing in *Nature Human Behaviour* on 28 October. Their preregistered review covered 106 experimental studies and 370 effect sizes, drawn from computer science, information systems and management journals between January 2020 and June 2023. The review was preregistered, which matters in a literature where the outcome depends on which studies a reviewer chooses to include. Studies were excluded if they measured only the combination, and that exclusion removed most of what has been published.

Every study had to measure three conditions on the same task: humans alone, the model alone and the combination. That requirement is what makes the comparison possible, and it eliminated most of the published work, which tends to report only the combination. The three-condition design is the minimum that can separate augmentation from substitution, and it is rare because it triples the cost of a study.

On average the combination was worse than the better of its two parts, with a Hedges' g of -0.23 and an interval of -0.39 to -0.07. A small average hides two patterns that point in opposite directions, and the paper separates them. An effect of -0.23 is small in the units of the statistic and consistent in sign across a heterogeneous literature.

Decision tasks lost ground. Classification, prediction and judgement are settings where the model's answer arrives as a confident recommendation, and people defer to it, which erases the independent signal they would have contributed. Content creation gained, because a draft that a person edits is a starting point rather than an answer. Automation bias is the name for the mechanism, and it was documented in aviation and radiology before these models existed. Creation tasks differ because the model's output is a draft rather than an answer, and a draft invites revision.

Asymmetry explains most of it, and the axis is who is better alone. Where humans outperformed the model on their own, the combination improved on both. Where the model outperformed humans, the combination fell below the model, because the human added errors and removed nothing. The same asymmetry explains why the best results in the literature come from systems that keep the model deliberately uncertain.

The practical reading is that augmentation should be designed around the weaker partner's contribution rather than around the average. A system that asks a person for a judgement the model has already made is a system that pays for a second opinion and discards it. Design that gives the human the part of the task where humans are better is a decision, and a cheaper one than a better model. A second opinion is worth paying for only when it is independent of the first.
