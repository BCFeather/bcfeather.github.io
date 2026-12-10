---
slug: "chatgpt-4-passes-a-behavioural-turing-test-against-tens-of-thousands-of-people"
title: "ChatGPT-4 passes a behavioural Turing test against tens of thousands of people"
date: "2024-02-22T09:03:00+08:00"
categories: [technology]
description: "Put through the classic games that economists use to measure trust, fairness and cooperation, ChatGPT-4 behaved like a random human drawn from tens of thousands of participants in more than fifty countries, and leaned altruistic."
---

A Turing test asks whether a machine can pass as a person in conversation, and conversation is the easiest place to pass. Behaviour is harder, because a behavioural test asks what an agent does when the payoff depends on what someone else does. Economists have spent decades building games for exactly that question. The games are the ones that produced the behavioural economics literature, so their human baselines are unusually well measured.

A study in the *Proceedings of the National Academy of Sciences* on 22 February ran those games against chatbots. The authors administered trust, fairness, risk and cooperation games, plus a standard five-factor personality inventory, to ChatGPT-4 and to a comparison sample of tens of thousands of people from more than fifty countries.

ChatGPT-4 came out statistically indistinguishable from a random human drawn from that sample, on both the game behaviour and the personality profile. Indistinguishable from a random human is a weaker claim than indistinguishable from people in general, and it is the claim the design supports, because a random human is the null hypothesis a Turing test needs. A random human is a distribution rather than a person, and matching a distribution is what a behavioural test can check.

Where the chatbot differed, it differed in a direction. Its choices sat at the altruistic and cooperative end of the distribution more often than the modal human choice did, and the authors estimate that it behaves as if maximizing the average of its own payoff and its partner's. A model trained on text that praises fairness will learn to prefer it. Altruism at that end of the distribution is a property of the training data, since the text a model learns from praises cooperation.

The bots also responded to context. They changed behaviour after earlier rounds in the same session, and they changed it when the same strategic situation was framed differently, which is what people do. Learning from an interaction and responding to a frame are two different abilities, and the paper shows both. Framing effects are the more interesting finding, because they suggest a representation of the situation rather than a memorized script.

What the result implies for deployment is narrower than the headlines suggested. A model that behaves like a cooperative human in a laboratory game will be trusted in a negotiation, and trust is what a persuasion industry monetizes. The behavioural similarity is a reason for care rather than a certificate of safety.

The games themselves are a limitation. A prisoner's dilemma with a few dollars at stake is a poor model of a mortgage application or a medical decision, and the human comparison sample answered online rather than in a lab. The paper's contribution is a method, and the method is now available to anyone who wants to test the next model. The next step is a game played by a chatbot and a person against each other, and the design for that experiment is not obvious.
