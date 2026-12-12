---
slug: "intel-lunar-lake-ai-pc-chip-pushed-npu-to-forty-eight-tops-at-computex"
title: "Intel's Lunar Lake AI PC chip pushed its NPU to forty-eight TOPS at Computex"
date: "2024-06-11T10:18:00+08:00"
categories: [technology]
description: "At Computex 2024 Intel unveiled the Lunar Lake client SoC with a fourth-generation NPU rated at 48 TOPS, up to 40 per cent lower SoC power and a Q3 launch, alongside Xeon 6 E-core servers and Gaudi 3 accelerator pricing."
---

The AI PC category has shifted from marketing labels to concrete NPU performance targets, and Intel used its Computex keynote on 4 June to show the chip it hopes will close the gap with Arm-based laptops. Lunar Lake is a ground-up client processor for thin laptops, built around a fourth-generation neural processing unit and a redesigned Xe2 graphics tile. Intel also launched the first Xeon 6 server processors with efficiency cores and announced pricing for Gaudi 3 accelerator kits.

The NPU 4 block reaches 48 TOPS of AI compute, four times the peak of the NPU in Meteor Lake, and the full platform totals up to 120 TOPS when the Xe2 GPU and CPU are counted. Intel quoted up to 40 per cent lower system-on-chip power than the previous generation and 1.5 times the graphics performance from the new Xe2 integrated GPU. The chip combines Lion Cove performance cores with Skymont efficiency cores on a TSMC N3B compute tile, and it is scheduled for the third quarter of 2024. More than 80 laptop designs from over 20 partners were announced.

Packaging and a dedicated low-power island carry the efficiency story. The compute tile uses TSMC's N3B process while the platform controller tile stays on N6, joined through Intel's Foveros 3D packaging, and the NPU handles sustained inference without waking the main CPU. The Xe2 GPU adds a second AI accelerator with up to 67 TOPS through its XMX matrix units, which matters for local image and content-generation workloads. The platform is positioned to meet the 40-TOPS requirement for Copilot+ PCs.

Data-centre announcements ran alongside the client chip. Xeon 6 processors with efficiency cores, codenamed Sierra Forest, launched with a claimed three-to-one rack consolidation and up to 4.2 times rack-level performance and 2.6 times performance per watt on media transcoding against second-generation Xeon. An eight-accelerator Gaudi 3 kit with a universal baseboard was listed at 125,000 dollars, roughly two-thirds the cost of comparable platforms, and Intel projected up to 40 per cent faster training time for an 8,192-accelerator cluster than an equivalent H100 cluster.

Keynote figures supplied architecture and projections rather than shipping benchmarks, and Lunar Lake laptops were not yet available for independent review. The 120-TOPS platform figure sums three separate engines, while the Copilot+ requirement is measured on the NPU alone at 40 TOPS, so the headline total and the certification threshold answer different questions. Intel's data-centre comparisons used selected workloads and projected cluster sizes, and the Gaudi 3 cost claim depends on the comparison platform. Battery life and real application performance remain the tests that matter at launch.

Shipping laptops in the third quarter will show whether the 40 per cent power claim translates into battery life and whether the NPU sustains local AI workloads. Independent tests should separate NPU, GPU and CPU TOPS and measure the Copilot+ features that actually run on the chip. For Intel, the launch is a chance to defend the AI PC narrative against Arm-based competition, and the server side tests whether Gaudi 3 can broaden its accelerator footprint beyond the early adopters.
