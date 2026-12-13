---
slug: "one-crowdstrike-file-grounded-airlines-and-locked-8-5-million-pcs"
title: "A single CrowdStrike file grounded airlines and locked 8.5 million Windows machines"
date: "2024-07-22T18:35:00+08:00"
categories: [technology]
description: "A faulty configuration update pushed by CrowdStrike at 4:09 UTC on 19 July crashed Windows machines worldwide, grounding flights and closing hospitals, and recovery required manual access to each affected computer."
---

At 4:09 UTC on 19 July, CrowdStrike pushed a configuration update to the Falcon sensor running on Windows machines. Within an hour, computers at airlines, banks, hospitals, retailers and railway operators were rebooting into blue screens, and some of them could not finish booting at all. The timing put the failure into the European morning and the American small hours, so the first people to notice it were hospital night staff, airport check-in desks and warehouse controllers on the early shift.

The faulty content was a channel file, numbered 291, that governs how the sensor evaluates the named pipes applications use to talk to one another. A logic error meant the sensor read more inputs than it was designed to handle, and the resulting out-of-bounds access happened inside kernel-mode code, where a mistake takes the whole operating system down with it.

CrowdStrike withdrew the file at 5:27 UTC, about 78 minutes after it went out. By then the damage was distributed across every customer that had auto-update enabled, which is the default and the recommended setting. The company's remediation guidance told customers to delete a specific file through a boot-time sequence, which is a procedure for a technician at a keyboard and not for a fleet of thousands of machines.

Microsoft estimated 8.5 million affected Windows devices, fewer than 1 per cent of the installed base. That fraction is small and the concentration is not: airlines run their departure systems, check-in and crew scheduling on Windows, so a small share of machines grounded a large share of flights. Delta Air Lines cancelled thousands of flights over several days, and hospitals in the United Kingdom and Germany postponed operations.

Recovery was the hard part. The fix required deleting the bad file, and the machines that were stuck in a boot loop could only be reached one at a time, in person, by booting into safe mode or by attaching the disk to another computer. Remote management tools run on the same crashed operating system, so the usual way of repairing a fleet did not work. Some organizations spent days rebooting servers by hand, and the backlog reached customers as cancelled flights, postponed operations and closed pharmacy counters rather than as an IT incident.

Two facts limit how this should be read. The event was not a cyberattack and no customer data was compromised; the failure was an error in a routine content update, delivered with the same trust as a security definition. And the concentration is a business model: thousands of organizations chose the same vendor because independent security operations are expensive to run.

The regulatory sequel is already under way, with questions about whether kernel-level access should be available to third-party software at all, and about how a single vendor's update can reach a large part of the world's infrastructure in minutes. CrowdStrike has said it will stage future updates and give customers more control over deployment, which addresses the delivery and not the design. Microsoft has since discussed moving security software out of the kernel, which would have prevented this particular failure and would change how the entire endpoint security market works. The lawsuits filed by Delta and by shareholders will settle the cost, and the certification of update pipelines will settle the risk.
