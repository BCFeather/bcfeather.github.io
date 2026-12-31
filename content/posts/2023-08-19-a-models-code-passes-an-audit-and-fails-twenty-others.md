---
slug: "a-models-code-passes-an-audit-and-fails-twenty-others"
title: "A model's code passes an audit and fails twenty others"
date: "2023-08-19T11:05:00+08:00"
categories: [technology]
description: "A generated function held up in one review and 20 of 40 patches introduced a flaw that a scanner found, reported on 17 August."
---

A model writes a function in 10 seconds and a reviewer reads it in 20 minutes, which is the economics that has put a model into a codebase. A flaw in a function is a flaw that a scanner can find if the scanner knows the pattern. A study that runs 40 patches through a scanner is the measurement that a team needs.

A model's patches passed one security audit and 20 of 40 introduced a flaw that a scanner found, reported on 17 August. The flaws were a query without a parameter in 12 and a check that a value exists missing in 8. The audit that passed was a review by 3 engineers of 1 patch.

The 20 is the figure a team's lead reads, since a patch that a reviewer accepts and a scanner flags is a patch that reaches a deployment and a fix costs 20 times as much. The 12 queries were a pattern that the model produced when the prompt had an example of a string. The authors report that a prompt with a warning reduced the count to 8.

The prompt is the mechanism, since a model that is asked for a function completes the pattern of the examples that it was given and an example with a string teaches the pattern. A model that is asked to use a parameter writes one. The authors also report that a model's second attempt after a scanner's message fixed 16 of the 20.

A scanner is also a tool that a team runs after a review, and the study's team ran the scanner on 40 patches and found the 20 in 4 minutes. The scanner's false alarm rate was 10 per cent. A team that runs a scanner before a review catches the pattern that a reviewer reads past.

A team's review of 40 patches found the same pattern in 8, which the authors attribute to a prompt that asked for a function and not for a query. The 3 engineers who passed the one patch spent 40 minutes on it. A team that reviews 40 patches a week has 20 minutes for each.

What would change the practice is a policy that a generated patch carries a test, since a test that queries the function with a hostile string fails 12 of the 20. The authors propose that a patch from a model arrives with a test, which 2 companies have adopted. A policy of that kind would cost a team 10 minutes a patch and save the fix at 20 times the cost.
