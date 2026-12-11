---
slug: "cloudflare-pulls-its-resolver-from-belgium-rather-than-block-sites"
title: "Cloudflare pulls 1.1.1.1 out of Belgium rather than filter it"
date: "2026-12-11T16:20:00+08:00"
categories: [technology]
description: "Cloudflare said on 10 December that its public resolver would stop answering Belgian addresses from 2 January 2027, after a Brussels court ordered it to block alleged piracy sites and set a penalty of 100,000 euros a day."
---

Cloudflare will stop answering domain queries from Belgium on 2 January 2027, after the French-speaking enterprise court in Brussels ordered it to block allegedly infringing websites through its public resolver and set a penalty of 100,000 euros for each day of non-compliance. The company said the order left no route but to withdraw 1.1.1.1 and 1.0.0.1 from the country. It would restore them once the appeal is heard.

The resolver will answer an address geolocated to Belgium with an error instead of a record, so the visible effect is a page that does not load and no explanation for it. Because the service is built not to know who its users are, Cloudflare cannot write to them directly. Its network data shows 1.1.1.1 in use on every major internet provider in the country, and on the networks of government bodies, hospitals, universities, banks, rail and energy operators and European Union institutions.

Hardware is the harder part. Routers, thermostats and sensors are sometimes shipped with a public resolver written into the firmware, and the owner may have no way to change it or any memory of having set it up. Cloudflare said such devices may stop resolving names until somebody replaces them. Its geolocation is imperfect as well, so addresses in northern France and the southern Netherlands may lose the service along with Belgium's, and the company has asked the Belgian cyber security centre to help spread the warning.

The case began in March 2025, when the court issued an order at the request of the rightsholders DAZN and The 12th Player without Cloudflare in the room, and served it in April. The order covers Google and Cisco as well. Cloudflare has contested it for more than a year with expert reports and direct talks aimed at suspending the penalties, and the fines are due to begin in January before the appeal is heard, which is the timing that decided the outcome.

Precedent runs both ways in Europe. Courts in Germany and Portugal refused comparable orders, and a French court accepted that Cloudflare had complied by other means, while Quad9 left France in November after a broadcaster's demand. Google has chosen to comply in Belgium and stays available. Cisco withdrew OpenDNS from the country, restored it, and has told the court that it expects to leave again.

A resolver is the weakest place to enforce a block, because a household can point a router at a server in another country in under a minute and the blocked sites publish the addresses to use. What the order reaches instead is the ordinary traffic of a country that never asked to be filtered, the devices nobody can reconfigure, and the precedent that a national court can order a global service to filter one country's requests or leave. Cloudflare has not said when its appeal will be heard. The withdrawal stands from 2 January either way.
