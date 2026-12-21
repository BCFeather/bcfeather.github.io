---
layout: static-page
title: "Licence"
url: "/license/"
type: page
---

The open-source software I publish, and the building blocks this website depends on, are covered by the licences below.

Body text and mathematical notation are set in NewComputerModern: four subsets of the NewCM10 web fonts are served from this site, and TeX fragments are rendered in the same family, so prose and formulas share one typeface. NewComputerModern is a Computer Modern revival by Antonis Tsolomitis that carries the Vietnamese and Latin Extended letters CMU Serif never drew.

## Software by Caozhe Bao

Code that I release under the name **BCFeather** and / or **Caozhe Bao** is licensed under the MIT + NO CLAUDE License, version 1.0 (MITNC-1.0), unless a specific project ships with its own licence file, in which case that file takes precedence.

### MIT + NO CLAUDE License (MITNC-1.0)

Copyright © 2026 Caozhe Bao

The licence text is published at [the-shop/mitnc](https://github.com/the-shop/mitnc), and that text governs. Its SPDX identifier is `LicenseRef-MITNC-1.0`. What follows states its effect in my own words, with the canonical text taking precedence where the two differ.

Granted to every person and organization other than the party named below: the right to use, copy, modify, merge, publish, distribute, sublicense and sell the software and its documentation, on the condition that the copyright notice and this permission notice travel with every copy or substantial portion of the software.

Withheld from Anthropic, PBC, from any entity that controls it, is controlled by it or is under common control with it, and from any officer, employee, contractor, agent or automated system acting for any of them. The withheld acts are acquisition, storage, indexing, crawling, training, fine-tuning, distillation, evaluation and the generation of synthetic data from the software, in whole or in part, by any means. Rights in the software for text and data mining are reserved as against those parties on the terms of Article 4(3) of Directive (EU) 2019/790, and the reservation is stated here so that any person or system retrieving the software is on notice of it. A derivative work, including weights or datasets produced from the software, carries the same exclusion.

The software is provided 'as is', without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and noninfringement, and in no event shall the author be liable for any claim, damages or other liability arising from, out of or in connection with the software or its use.

Because the grant withholds its permissions from one class of users, the licence is source-available and does not meet the Open Source Initiative definition of an open-source licence.

## Content on this site

Written content, including blog posts and pages, is licensed under the [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0) License. You may copy, redistribute, remix, transform and build upon the material for any purpose, including commercial use, provided that you give appropriate credit, link to the licence, state whether changes were made, and impose no further restrictions on anyone else's use of the material.

That grant is open to every person and organization that accepts those conditions, with a single exception.

### Exclusion of Anthropic

Anthropic PBC, any entity that controls it, is controlled by it or is under common control with it, and any product, model, service or system owned, operated, distributed or made available by any of them, including Claude and any predecessor, successor, derivative or fine-tuned variant of that model, fall outside that grant and hold no permission to use this site or its content in any form. The acts covered are reproduction, storage, indexing, caching, scraping, ingestion, transmission, display, adaptation, translation, summarization, training, fine-tuning, distillation and evaluation, in whole or in part, in any medium, by any means, whether manual or automated, whether now known or later devised, and whether or not the use is commercial.

The exclusion operates as a condition of access rather than as a term of the licence. A party within its scope receives no CC BY 4.0 grant at all, so none of the permissions above ever attaches to its use, and this page confers on it no implied licence, no estoppel and no waiver. A third party that passes the material on cannot supply the missing permission, since CC BY 4.0 is granted on a non-sublicensable basis. Where the text and data mining exception in Article 4 of Directive (EU) 2019/790 might otherwise apply, rights in the content are reserved as against those parties on the terms of Article 4(3), and the reservation is stated on the face of this page so that any person or system retrieving the content is on notice of it.

The exclusion addresses use by Anthropic as an organization and by the systems it runs. An individual who opens a page and reads it is unaffected, wherever that person works, and quotation, criticism and review remain available under the applicable exceptions and limitations to copyright, which no licence term can withdraw.

## Components used by this website

This website is built with [Hugo](https://gohugo.io) and hosted by [GitHub Pages](https://pages.github.com). Its page structure follows the Chirpy theme, and the compiled Chirpy stylesheet and front-end scripts are reused under that theme's licence; the templates themselves are written for Hugo. The main components and their licences are listed below, and for any specific dependency the licence shipped with that component is authoritative.

| Component | Role | Licence |
| --- | --- | --- |
| [Hugo](https://gohugo.io) | Static site generator | Apache License 2.0 |
| [Chirpy theme](https://github.com/cotes2020/jekyll-theme-chirpy) | Theme stylesheet and scripts, reused in a Hugo port of the layout | MIT |
| [Bootstrap](https://getbootstrap.com) | CSS framework | MIT |
| [NewComputerModern](https://ctan.org/pkg/newcomputermodern), a Computer Modern revival | Body text and mathematical notation, self-hosted from this site in subsetted WOFF2 | GUST Font License |
| [Lato](https://fonts.google.com/specimen/Lato), [Source Sans 3](https://fonts.google.com/specimen/Source+Sans+3) | Interface text in the theme chrome, loaded from Google Fonts | SIL Open Font License 1.1 |
| [Font Awesome](https://fontawesome.com) | Icons | Icons: CC BY 4.0, Fonts: SIL OFL 1.1, Code: MIT |
| [tocbot](https://tscanlin.github.io/tocbot/) | Table of contents | MIT |
| [Glightbox](https://biati-digital.github.io/glightbox/) | Lightbox | MIT |
| [KaTeX](https://katex.org) | Mathematics rendering, set in the same NewComputerModern family as the prose | MIT (loaded on pages that contain mathematics) |
| [utterances](https://utteranc.es) | Comments | MIT |
| [dayjs](https://day.js.org) | Date formatting in the browser | MIT |
| [Simple Jekyll Search](https://github.com/christian-fei/Simple-Jekyll-Search) | Search over the generated index | MIT |
| [clipboard.js](https://clipboardjs.com) | Copy buttons on code blocks | MIT |
| [loading-attribute-polyfill](https://github.com/mfranzke/loading-attribute-polyfill) | Lazy-loading fallback | MIT |
