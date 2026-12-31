---
slug: "openai-folds-operator-into-chatgpt-agent-and-gives-it-a-virtual-computer"
title: "OpenAI folds Operator into ChatGPT agent and gives it a virtual computer"
date: "2025-07-17T22:20:00+08:00"
categories: [technology]
description: "OpenAI merged its browsing agent, its research agent and a code terminal into a single product on 17 July, available to Pro, Plus and Team subscribers through an agent mode that runs on a virtual computer."
---

OpenAI put three of its earlier products into one on 17 July, releasing a mode in ChatGPT that browses websites, runs code in a terminal and writes reports or spreadsheets from what it finds, and announced that the standalone Operator site would close within weeks. The new capability is selected from the tools dropdown in the composer as agent mode, and it is open from that day to Pro, Plus and Team subscribers, which makes it the first agent OpenAI has sold to the whole paying base rather than to the top tier alone.

Behind it sits a virtual computer, and the interesting part of the design is that the tools on that machine share state. A visual browser handles the pages that need clicking, a text browser reads the ones that do not, a terminal with restricted network access runs code and builds files, connectors reach into a Google Drive account, and an image generator draws what the answer needs. A model that has all of these in one environment can search, then compute, then produce a deck, without a person moving the intermediate results between systems.

OpenAI reported that the agent scores 41.6 per cent on Humanity's Last Exam when it can use its tools, roughly double what its reasoning models managed on the same test, and 27.4 per cent on FrontierMath with tools against a previous high of 6.3. Figures of that kind measure the value of tool use more than the value of the model, since a calculator and a search engine lift a modest reasoner far above a strong one that has neither.

The safety apparatus is the part that changed most from the Operator preview. The agent asks for permission before actions with consequences, a watch mode opens a window on the browser when it is handling anything sensitive, memory is switched off during agent tasks so that a page cannot plant an instruction that persists, and the terminal's network access is limited by an allowlist. OpenAI said it treats the release as high capability in the biological and chemical domain under its preparedness framework, a classification that switches on further safeguards, and it added that it has no definitive evidence the model could help a novice cause severe harm and is acting on precaution anyway.

The commercial logic is straightforward, since an agent that finishes tasks consumes far more inference than a chat that answers questions, and a subscription that bundles both spreads that cost across the base. Whether the bundle survives depends on reliability rather than on benchmarks, because a task that fails one time in five is a task a person stops delegating, and the failure modes that matter are the quiet ones, where the agent books the wrong flight or submits a form to the wrong office.

For a reader trying to place the release, the useful comparison is with the Operator preview of January. That product could drive a browser and nothing else, cost 200 dollars a month, and was limited to one country. Six months later the same abilities come with a terminal, a document pipeline and a memory restriction, at a price that most subscribers already pay, which is what the arrival of a capability looks like once it stops being a demonstration.
