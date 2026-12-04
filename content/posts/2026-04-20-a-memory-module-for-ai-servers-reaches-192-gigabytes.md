---
slug: "a-memory-module-for-ai-servers-reaches-192-gigabytes"
title: "A memory module for AI servers reaches 192 gigabytes"
date: "2026-04-20T17:40:00+08:00"
categories: [technology]
description: "SK hynix began mass production of a 192-gigabyte low-power memory module built on its sixth-generation ten-nanometre process and designed for the next NVIDIA platform."
---

A server's memory has usually been a stick of DDR5 sitting in a slot beside the processor. Accelerators changed that: a GPU with a terabyte of high-bandwidth memory still needs ordinary memory to hold the model before it is loaded, and the module that carries it has to fit into a chassis already full of power and cooling equipment.

SK hynix said on 20 April that it had begun mass production of a 192-gigabyte SOCAMM2 module, built on its sixth-generation 10-nanometre LPDDR5X process. The form factor is a compression-attached module, thin and short enough to sit close to a board, and the product is described as designed for NVIDIA's Vera Rubin platform. Capacity per module is twice what the previous generation offered in the same footprint.

The advantage claimed is bandwidth and efficiency rather than raw capacity. LPDDR5X runs at lower voltage than registered DDR5, and the company says the new module roughly doubles bandwidth while improving power efficiency by more than 75 per cent against the previous generation. Memory power is a growing share of a rack's total, and a module that draws less leaves headroom for the accelerator.

A 192-gigabyte module also halves the number of slots needed for a given capacity, which shortens the trace to the processor and improves signal integrity. That matters in a rack where the boards are dense and the airflow is already decided by the layout, because a shorter trace is easier to route and cheaper to build.

The production start is a statement about yield as much as about design. A 10-nanometre DRAM process has been in volume for a couple of years, and stacking it into a module that passes server qualification is the part that takes time, because a single failing die sends the module back. Qualification includes thermal cycling, voltage margin and the error rates a long training run exposes.

Dependence on one customer is the risk the announcement carries without saying so. A module designed for a specific platform lives or dies with that platform's schedule, and NVIDIA's own roadmap has slipped before. Whether low-power memory becomes the norm for accelerators depends on how the efficiency claim survives a real rack, and that is a measurement no press release can make.

The wider question is whether low-power memory becomes the standard for accelerators. It began as a mobile technology, it has been adapted to servers, and each adaptation has required new controllers and new validation. The capacity also competes for fab output with the phones that use the same process, and a boom in AI servers is a claim on wafers that handset makers also want. If the efficiency claim holds in a rack, the module is a step in that direction rather than a product in isolation, and the memory industry will have moved a little further from the register-and-slot design it has sold for twenty years.
