---
slug: "microsoft-pushed-recall-to-windows-insiders-and-added-just-in-time-decryption"
title: "Microsoft pushed Recall to Windows Insiders and added just-in-time decryption"
date: "2024-06-19T10:36:00+08:00"
categories: [technology]
description: "Microsoft delayed the broad Recall preview for Copilot+ PCs and moved it to Windows Insiders first, adding Windows Hello-backed just-in-time decryption for locally stored snapshots ahead of the 18 June PC launch."
---

A flagship AI feature for the new Copilot+ PCs changed its rollout plan just as the hardware reached shelves. On 13 June, Microsoft updated its Recall preview post to say the feature would first reach Windows Insiders in the coming weeks, rather than opening broadly on 18 June with the first Copilot+ PCs. The company paired the delay with a security redesign that decrypts snapshots only after Windows Hello authentication, responding to concerns about the sensitivity of stored screen captures.

Recall uses the on-device neural processing unit to capture periodic screenshots of apps and websites, then indexes the content so users can search for a past activity by description. The feature stores snapshots locally on the PC and analyses them on the device, with no cloud upload of the screen images. At launch it was designed to run on Copilot+ PCs with a 40-TOPS NPU, and Microsoft said the index database and snapshot store were encrypted at rest. The preview would initially be limited to Windows Insiders before a wider release.

The June update added a just-in-time decryption layer protected by Windows Hello Enhanced Sign-in Security. Snapshots remain encrypted while stored, and the decryption key is released only after the user authenticates with the secured sign-in path, so an attacker who removes the drive cannot read the capture database offline. The search index database is also encrypted. The feature runs under the user's account with controls to pause capture, filter specific apps and websites, delete individual snapshots and clear the history. InPrivate browsing content is excluded from capture.

The timing separates the hardware launch from the software preview. Copilot+ PCs from manufacturers went on sale on 18 June with the NPU and other AI features, while Recall itself arrived later through the Insider programme and then a broader preview. Microsoft framed the extra time as a security and reliability step under its Secure Future Initiative, a company-wide effort to harden Windows and cloud services. The delay also gave the firm time to address early researcher findings about how unlocked snapshots could be accessed.

No firm Insider date appeared in the 13 June post, and the security design had not yet been independently audited at the time of writing. Just-in-time decryption protects data at rest and offline access, while a signed-in and unlocked PC remains exposed to malware or a physical attacker with active access. The feature also depends on the NPU and on supported apps, and search quality for screenshots that contain little text remained an open question. The broader rollout schedule was still subject to change.

Insider previews will reveal whether the just-in-time decryption and user controls hold up under real use, and independent security testing should examine key handling and snapshot deletion. Early Copilot+ PC buyers will get the hardware and the other local AI features before Recall reaches them, so the launch story shifts from a single headline feature to a phased rollout. The next concrete milestone is the first Insider build with the redesigned Recall experience.
