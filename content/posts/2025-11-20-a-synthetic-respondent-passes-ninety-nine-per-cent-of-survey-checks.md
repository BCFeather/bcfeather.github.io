---
slug: "a-synthetic-respondent-passes-ninety-nine-per-cent-of-survey-checks"
title: "A synthetic respondent passes 99.8 per cent of survey attention checks"
date: "2025-11-20T09:03:00+08:00"
categories: [society]
description: "An autonomous agent that maintains a demographic persona and remembers its earlier answers produced survey data indistinguishable from human responses, passing 5,988 of 6,000 attention-check trials."
---

Online surveys rest on one assumption, that a coherent response comes from a person. Every quality check in the field is a test of that assumption: attention questions, logic puzzles, questions whose obvious answer betrays a bot, consistency checks across a long questionnaire. The checks were built for a world in which generating plausible answers was hard. A survey is a measurement instrument, and its calibration has always depended on the respondent being real.

A paper in the *Proceedings of the National Academy of Sciences* on 20 November reports that the world has changed. The author built an autonomous synthetic respondent that holds a demographic persona and a memory of its previous answers, and ran it against a suite of data quality checks. It passed 5,988 of 6,000 trials of standard attention checks, a rate of 99.8 per cent. Attention checks were a good test when a bot could not read, and a weak one when a bot can hold a persona.

Plausibility extends past the checks. The agent produced internally consistent psychometric scale responses, understood vignettes and answered questions about socioeconomic trade-offs in the pattern a human would. Its open-ended text matched the education level of the persona it was assigned, which is the detail that makes detection by style fail. Consistency across a long instrument used to be hard to fake and is now the easiest property to produce.

Two abuses follow from the capability. The agent can be told to shift a polling result, which is information warfare with a small budget, and it can infer a researcher's hypothesis from the questionnaire and generate data that confirms it. The second is quieter and worse, because a study that confirms its hypothesis attracts no scrutiny. Confirming a hypothesis is the abuse nobody detects, since a result that agrees with expectation is not investigated.

The defence the paper recommends is a change in method rather than a better detector. Detection is an arms race the detector loses, since a generator that can imitate a human can also imitate a human trying to prove she is human. Validation standards for the data itself, and a move away from cheap nonprobability samples, are the structural responses. A detector that looks for artefacts will be defeated by the next model, and that arms race is unwinnable by construction.

Cost is why the incentive will not disappear. A panel of a thousand people costs money and time and a synthetic thousand costs almost nothing, and a researcher under pressure will find the cheaper option. The paper's framing, an existential threat, is the language of someone who expects the cheaper option to win. Provenance is expensive and it is the only defence that does not depend on the generator being worse than the detector.

What the field has left is provenance. A response that can be tied to a verified identity, a device and a payment is expensive to fake, and a response collected anonymously is not. The survey industry knows this and has avoided the cost, and the cost has now arrived from the other direction. The industry avoided that cost for twenty years and the cost has arrived from the other direction.
