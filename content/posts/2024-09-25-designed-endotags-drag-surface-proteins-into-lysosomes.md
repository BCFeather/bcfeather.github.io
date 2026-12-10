---
slug: "designed-endotags-drag-surface-proteins-into-lysosomes"
title: "Designed EndoTags drag surface proteins into lysosomes"
date: "2024-09-25T10:15:00+08:00"
categories: [science]
description: "Small designed proteins that trigger endocytosis on their own sent surface targets to the lysosome, amplified signalling a hundredfold and built logic gates for degradation."
---

Targeted protein degradation has relied on two tricks. One builds a bifunctional molecule that brings a target next to an E3 ligase, which works for proteins with a suitable surface. The other hijacks a receptor that already endocytoses, by attaching a target-binding domain to a natural ligand of that receptor. Both tricks depend on the cell's own machinery, and a degrader that cannot reach a lysosome does nothing however tightly it binds.

The second approach carries a constraint that limits it: it needs a native ligand, it competes with that ligand in the body, and a chemical conjugate is hard to encode genetically. A paper in *Nature* on 25 September replaces the ligand with a designed protein that triggers endocytosis on its own, and calls the module an EndoTag. A designed protein can be encoded in the same vector as the binder it serves, which collapses two components into one construct. The pipeline started from a receptor's known endocytic behaviour and produced a small protein that binds it and pulls it inward.

EndoTags were designed for four receptors: IGF2R, ASGPR, sortilin and the transferrin receptor. Fusing a tag to a binder against a surface protein sent the complex into lysosomes and degraded the target, and because the four receptors differ in where they are expressed, the choice of tag decides which tissue sees the degrader. Tissue distribution is the practical dividend: ASGPR sits on hepatocytes, so a tag built for it sends a degrader to the liver and spares the rest.

Two applications reach beyond degradation. Fusing an EndoTag to a PD-L1 antibody improved efficacy in a mouse tumour model well beyond antibody alone, and combining two tags created an AND gate, so degradation happens only where both receptors are present. Localized secretion of a tagged degrader from engineered cells is the third use, confining the effect to a neighbourhood. The AND gate is the elegant part, since requiring two receptors restricts degradation to a cell type that expresses both, which no single tag can do.

The signalling result is the one that reframes the field. Promoting endocytosis of an engineered ligand-receptor pair increased downstream signalling almost a hundredfold, which means the same module that destroys a protein can amplify a signal, depending on what it is attached to. Endocytosis turns out to be a knob that works in both directions. Signalling amplification of that size suggests the receptor's endocytic rate was the limiting step all along, rather than the number of receptors on the surface.

Genetically encodable degraders are easier to deliver as nucleic acid than as a drug, and harder to dose. Whether a designed tag provokes an immune response after repeated dosing is the question a first-in-human study will answer, and it is the same question that has slowed every therapeutic built on a non-native scaffold. Dose control is harder for a genetically encoded drug, since a cell that secretes a degrader keeps secreting it until the cell is removed.
