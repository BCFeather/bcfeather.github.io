---
slug: "one-configuration-learns-150-control-tasks-and-finds-diamonds-in-minecraft"
title: "One configuration learns 150 control tasks and finds diamonds in Minecraft"
date: "2025-04-04T09:20:00+08:00"
categories: [technology]
description: "The third Dreamer learns a model of its environment and plans inside it, matching or beating specialists across more than 150 tasks with a single set of hyperparameters."
---

Reinforcement learning has produced spectacular results in domains that were tuned for it, and the tuning is the problem. A method that wins at one game arrives with a configuration of learning rates, normalization schemes and exploration settings that a specialist adjusted over months, and moving it to a new domain restarts that process from nothing. The gap between a benchmark paper and a working system is therefore measured in engineering months that nobody publishes.

The third generation of Dreamer, reported in *Nature* on 2 April, is an attempt to remove the restart. It learns a model of the environment from experience and then improves its behaviour by imagining trajectories inside that model, so the policy is trained on imagined data and the real environment is used mainly to correct the model. Imagination is cheap because the model is a neural network, and the agent can therefore practise a task thousands of times without touching hardware.

Generality comes from robustness techniques rather than from scale. Normalization of returns, balancing of the losses between the model and the policy, and transformations that keep targets within a workable range allow one configuration to survive domains as different as locomotion, manipulation and a video game with sparse rewards. Each technique addresses a failure mode that appears when a loss is trained across domains whose rewards differ by orders of magnitude in scale and frequency.

Across more than 150 tasks the single configuration matches or beats methods built for those tasks, which is the claim that matters. A specialist can still win on its own benchmark; a general method that is close everywhere changes what a practitioner has to do before the first experiment. The set spans continuous control from pixels, proprioceptive control, locomotion and Atari, which is the widest spread any single configuration has been asked to cover.

Minecraft is the headline demonstration. The agent collects diamonds from scratch, without human demonstrations and without a curriculum, which requires exploring an open world, learning to craft intermediate tools and pursuing a goal whose reward arrives after thousands of steps. Diamond ore sits deep underground, so the agent has to learn to make a wooden pickaxe, then a stone one, then an iron one, before the reward becomes reachable at all.

The caveats concern the model and the budget. Learning a world model costs compute that a model-free method does not spend, and the imagined rollouts inherit the model's errors, which compound over long horizons in exactly the tasks where planning is most valuable. The comparison also fixes a compute budget that may favour one family of methods. Model-based methods spend computation on learning dynamics and model-free methods spend it on interaction, and no budget makes those two expenditures comparable.

What the work suggests is that the bottleneck in applied reinforcement learning is configuration rather than algorithm. A method that works out of the box lowers the cost of trying, and the cost of trying is what decides whether a technique leaves the benchmark and reaches a factory floor. That claim will be tested by practitioners rather than by reviewers, and the test is whether the same configuration survives a plant with noisy sensors and a safety envelope.
