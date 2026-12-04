---
slug: "sprygests-cut-dna-at-sites-restriction-enzymes-cannot"
title: "A near-PAMless Cas9 variant cuts DNA at sites restriction enzymes cannot"
date: "2023-03-20T09:45:00+08:00"
categories: [science]
description: "The SpRY variant of Cas9 cleaves DNA at practically any sequence in vitro across more than 130 guide RNAs, enabling precise cloning at sites that restriction enzymes and standard CRISPR cannot reach, the team reports in *Nature Biotechnology*."
---

Molecular cloning still depends on restriction enzymes that recognize fixed motifs, and wild-type CRISPR nucleases require a protospacer adjacent motif next to the target. Sites that lack the right motif cannot be cut precisely, which forces awkward workarounds or leaves desired edits undone. A nuclease that cuts without a strict motif would make DNA digestion a general-purpose tool rather than a search for a compatible site.

In *Nature Biotechnology* in March 2023, the authors explore the near-PAMless SpCas9 variant SpRY as a universal DNA cleavage tool. They performed SpRY digests, called SpRYgests, with more than 130 guide RNAs sampling a wide diversity of PAMs, and compared the results with wild-type SpCas9 and restriction enzymes. The work also optimizes a rapid one-pot guide-RNA synthesis protocol so that the method can be implemented without specialized preparation.

The central result is that SpRY is PAMless in vitro and can cleave DNA at practically any sequence, including sites refractory to cleavage by wild-type SpCas9. Across the guide panel, the variant cut targets that canonical Cas9 could not, and the authors show that the precision improves several cloning workflows that were impossible with restriction enzymes or standard CRISPR. The breadth is demonstrated by the diversity of motifs tested rather than by a single favourable guide.

The mechanism lies in the relaxed PAM recognition of the engineered SpRY protein, which removes the sequence constraint that normally anchors Cas9 to its target. Because the enzyme still uses guide RNA for specificity, a researcher can direct cleavage to a chosen location, and the in vitro setting avoids the complexity of cellular repair and off-target effects. The one-pot guide synthesis lowers the barrier to routine use, since guides can be prepared quickly and combined with the enzyme in a digestion reaction.

Evidence comes from in vitro DNA cleavage and cloning, so it does not establish how SpRY behaves inside living cells, where PAMless activity could increase off-target cutting or interact with chromatin. The study demonstrates utility across many guides and workflows but does not report a universal success rate for every sequence, and digestion efficiency still varies with guide and target. The method is a tool for molecular biology rather than a therapeutic editing strategy, and its safety in cells would require separate work.

Testing SpRYgests across larger sequence libraries and in cellular contexts, with careful off-target measurement, would define the limits of the method and its possible use in genome engineering. For cloning, the practical gain is that researchers no longer need to design around a motif or choose a restriction enzyme, and the one-pot protocol makes the approach accessible to standard laboratories. The method also avoids the need to order custom restriction sites, and because the guide RNA defines the cut, the same enzyme can be redirected to many targets by changing only the guide sequence. The next step is integration with automated cloning pipelines, where predictable cleavage at chosen sites could shorten construct assembly.
