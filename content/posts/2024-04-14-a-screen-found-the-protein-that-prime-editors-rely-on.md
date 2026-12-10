---
slug: "a-screen-found-the-protein-that-prime-editors-rely-on"
title: "A screen found the protein that prime editors rely on"
date: "2024-04-14T20:15:00+08:00"
categories: [science]
description: "A genome-scale CRISPR interference screen identified the RNA-binding protein La as the strongest cellular mediator of prime editing, and fusing its RNA-binding domain to the editor produced a variant called PE7 with improved efficiency, the authors report in *Nature*."
---

Prime editing writes short sequences into a genome by reverse-transcribing a template carried at the end of the guide RNA, which makes the guide the most unusual component of the system. Efficiency varies by locus and cell type in ways the components alone do not explain, so the cell's own machinery must be helping or hindering. Finding which proteins matter is a screening problem. Every advance in this field has come from understanding one component better, whether the reverse transcriptase, the nicking guide or the nuclear localization signal.

The authors built scalable reporters in which a successful edit produces a measurable signal, then ran genome-scale CRISPR interference screens to knock down every gene in turn. One factor stood out: La, an exonuclease protection factor that binds small RNAs. Knocking it down reduced editing, and supplying more of it raised editing. Screens of that kind trade breadth for noise, and a hit that survives several reporters is more convincing than one that appears in a single assay.

La promoted prime editing across four versions of the editor, across substitutions, insertions and deletions, at endogenous loci and in several cell types. It had no consistent effect on editing that relies on standard guide RNAs without the extended 3' end, which points at that extension as the site of action. La is known to bind polyuridine tracts at the 3' ends of transcripts made by RNA polymerase III, and pegRNAs carry a tail of the same kind. The 3' extension is the part of the guide that RNA surveillance is most likely to attack, and La protects exactly such ends.

The interaction suggested an engineering move. Fusing the RNA-binding N-terminal domain of La to the prime editor produced PE7, which improved editing with ordinary pegRNAs, with engineered pegRNAs that carry a protective motif, and with synthetic pegRNAs designed for tighter La binding. Attaching the factor to the editor keeps it where the guide is, which is the logic behind every fusion in this family.

Gains of this kind are usually locus-dependent, and a screen in one cell line says little about a primary T cell or a hepatocyte. The size of the improvement is also modest beside the gains from better pegRNA architecture, and combining both may simply saturate. La is an abundant housekeeping protein, so a fusion that recruits more of it may be limited by what the cell can supply. Whether PE7 works in primary human cells is the experiment a therapeutic programme would run first, and the screen was done in an immortalized line.

Delivery remains the constraint on therapeutic editing, and a better editor does not solve it. What the result changes is the understanding of why prime editing works better in some contexts, which feeds into guide design and into the choice of cell type. For research use the practical effect is fewer failed attempts at a difficult locus, and that is worth more than it sounds.
