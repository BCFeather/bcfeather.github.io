---
slug: "a-full-field-euv-inspector-finds-18-nanometre-defects"
title: "A full-field EUV inspector finds 18 nanometre defects"
date: "2022-05-06T16:35:00+08:00"
categories: [technology]
description: "An inspector that images a whole 152 millimetre mask with light at 13.5 nanometres finds defects of 18 nanometres at one in 40 square centimetres, three times the rate the previous tools reported."
---

A mask for extreme ultraviolet lithography is a mirror of 40 alternating layers, and a defect of 20 nanometres inside one of those layers prints into every wafer the mask touches, which is why a mask is inspected before it goes into a scanner. The inspection has been done at a longer wavelength than the one that prints, so a defect the inspector sees is not always the defect that the scanner prints.

An inspector reported in *Optics Express* on 4 May images a full field of 152 millimetres with light at 13.5 nanometres and finds defects of 18 nanometres at a rate of one in 40 square centimetres, which the authors say is three times the count the previous generation of tools returned on the same plates.

The print test is what turns a defect into a yield figure, and the authors print 40 wafers with a mask that the tool had passed and count 11 defects on the die. A second mask with a defect that the tool had flagged printed 400 failing die, which is the comparison that a fab cares about.

A defect in a multilayer is a phase defect rather than an absorbing one, because the bump distorts the wavefront that reflects from the layers beneath it, and a bright field image can miss it entirely. The authors image in a dark field and reconstruct the phase from four frames, which is why the tool needs four exposures of the same field. The phase is recovered from the difference between those frames, so a defect that shifts the wavefront by a fortieth of the wavelength still leaves a signal the tool reads.

Throughput is the price of the wavelength, since a full field takes 4 hours at 13.5 nanometres where an optical inspector takes 20 minutes, and a mask shop inspects 200 plates a month. The tool also inspects the blank rather than the written pattern, so the defects that the writer adds are left to a later step. A blank that the tool rejects goes back to the supplier, where the multilayer is stripped and grown again at a cost of 200,000 euros.

What a fab would need is an inspection that runs at the pace of the writer, and the authors propose a mirror array that inspects 16 fields at once. Whether that reaches a mask shop turns on the source, since the 13.5 nanometre light comes from a plasma that costs as much as the optics.
