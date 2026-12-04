---
slug: "seven-thousand-tumours-get-their-own-network-models"
title: "Seven thousand tumours get their own network models"
date: "2025-05-23T09:40:00+08:00"
categories: [science]
description: "A method in *PNAS* learns a transcriptional network for each tumour rather than one per cancer type, and the individual networks differ in ways that the type does not."
---

A cancer type is a category and a tumour is an individual, and a model built per type averages the individuals away. The averaging is convenient and it discards the variation that a treatment response depends on. A model per tumour is the alternative and it needs a method that can be learned from one sample. A category is a summary, and a summary is what a treatment decision cannot use. A treatment decision is made for a person, and a category is a population.

A paper in *PNAS* on 23 May 2025 learns a sample-specific network from the expression of a single tumour, using a prior trained across a large collection. The prior supplies the structure that one sample cannot estimate, and the sample adjusts it. Sharing structure across samples is what makes one sample enough. A single sample gives a hundred measurements and a network needs thousands of parameters. A prior is the device that supplies the parameters, and the sample adjusts the ones that matter. A prior is a set of edges learned across many samples, and the learning is what a single sample cannot do.

The individual networks differ in the edges that connect regulators to targets, and the differences cluster into groups that the type labels do not reproduce. A grouping that the labels do not reproduce is a grouping that the field has been missing. Edges that differ are the differences that matter, and the paper reports which ones. A grouping that the labels miss is a grouping that the labels were hiding. A grouping that the labels miss is a grouping that a clinical trial would need if it wanted to stratify.

The authors test whether the individual networks predict a dependency, and they report the accuracy against held-out data. Prediction is the test that a network has to pass before it is a model rather than a summary. A held-out prediction is the only test that distinguishes a fitted model from a fitted noise. A fitted model that predicts nothing is a model that has learned the noise.

A prior is the limit. A prior trained on one population will transfer imperfectly to another, and the authors report the transfer across cohorts. Transfer is where a method either works or reveals that it learned the batch. Cohort effects are what a prior learns when it learns the site rather than the biology. A cohort effect is the commonest form of batch, and every prior carries some.

What the paper offers is a way to use the individual variation that a cohort contains. Cohorts are collected for statistics and they are full of individuals, and a method that keeps the individuals is a method that uses the data twice. Using the data twice is what a hierarchical model does, and the paper is a hierarchical model. A hierarchical model is the formal version of using the data twice.
