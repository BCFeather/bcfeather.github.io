---
slug: "a-faulty-security-update-grounds-8-5-million-windows-machines"
title: "A faulty security update grounds 8.5 million Windows machines in one morning"
date: "2024-07-20T11:00:00+08:00"
categories: [technology]
description: "A configuration file shipped to Falcon sensors on 19 July crashed the machines that received it, and the recovery required a manual reboot into safe mode."
---

At about four in the morning UTC on 19 July, a configuration update began arriving at Windows machines running a particular endpoint security sensor. The file was malformed in a way that the sensor's parser did not catch, and the driver that sits between the sensor and the operating system's kernel read memory it should not have read, which took the machine down before Windows could finish starting. The machines that received the update crashed, and on restart they crashed again, because the file was already on disk.

Microsoft put the number at 8.5 million devices within a day, which is under 1 per cent of the Windows installed base and enough to ground a large share of the world's civil aviation, close hospital appointment systems in several countries, stop parcel sorting and take payment terminals offline in retail chains. The affected machines shared one characteristic: a security product that runs in kernel mode, which is the privilege level that a crash cannot recover from. Recovery meant booting into safe mode, deleting a file, and rebooting, which for a fleet of machines in a data centre or an airport gate meant a person at each console.

The failure mode is a design choice. Endpoint agents run in kernel mode because that is where they can see file system calls, network traffic and process behaviour before malicious code acts, and a security product that runs in user mode can be disabled by the malware it is meant to stop. The price of that privilege is that a defect in the agent takes the whole machine with it, and every operating system vendor has spent a decade trying to build alternatives, with limited success and against the resistance of the security industry.

The economic damage will be counted in three places. Airlines cancelled thousands of flights over three days and one carrier alone reported a cost above 500 million dollars, most of it in refunds and crew repositioning. Hospitals postponed procedures. Retail and logistics firms lost a day of trading in the countries where the outage coincided with a Friday. Insurance policies written after 2017 typically exclude systemic cyber events, so much of the loss will fall on the companies themselves.

Concentration is the underlying issue. A handful of firms supply endpoint protection to most of the world's large organizations, and the update pipeline that delivers their configurations is automated because manual review cannot keep pace with the volume of threats. The same concentration exists in cloud infrastructure, in payment networks and in the domain name system, and each has produced outages of a similar shape over the past decade, shorter in duration and narrower in reach.

Regulators have begun to treat the pipeline as critical infrastructure. The European Union's cyber resilience rules, which take effect next year, require security update processes to be tested and incidents to be reported within 24 hours, and the British and American agencies have asked for post-incident reviews within weeks. What the reviews will establish is whether a staged rollout, in which a small fraction of customers receive an update before the rest, would have caught the defect, and whether a product that can brick a fleet should be certified to run at kernel privilege at all.
