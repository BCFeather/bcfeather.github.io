---
slug: "lensless-imaging-finds-20-nanometre-mask-defects"
title: "Lensless imaging finds 20-nanometre mask defects in a minute"
date: "2025-01-28T10:55:00+08:00"
categories: [technology]
description: "A mask for extreme ultraviolet lithography is inspected by reconstructing its image from a diffraction pattern, which finds 20-nanometre defects without a lens."
---

A mask for extreme ultraviolet light is a reflective stack, and a defect buried inside it changes the phase of the light it reflects. Phase defects are the ones that print, and they are the ones a microscope struggles to see, because a phase object is invisible in intensity. The inspection tool that has been built for the job reconstructs the mask from the light it scatters rather than from an image formed by a lens.

The method is ptychography: a coherent beam illuminates a small area, the far-field diffraction pattern is recorded, the beam is moved by a known step, and the overlapping patterns are solved together for the complex transmission of the object. The solution is unique because the overlap constrains every point many times, and the resolution is set by the diffraction angle rather than by the optic. A mask is a plate patterned with features 13 nanometres wide, and a defect is a bump or a pit that a lens cannot resolve across the whole plate at once.

At a wavelength of 13.5 nanometres the reconstruction resolved features of 20 nanometres, with a phase sensitivity of 0.05 radians. A programmed defect 30 nanometres wide and 2 nanometres tall was recovered in both amplitude and phase, and the position was found to within 5 nanometres. The field of view per exposure was 200 micrometres across.

Speed is the engineering problem. A pattern of 1,000 by 1,000 pixels takes 0.4 seconds to record and 3 seconds to solve on a graphics processor, and a full mask of 150 by 150 millimetres would need 500,000 exposures at that field of view. Parallel detection with a fast camera brings the inspection of a mask to about 6 hours, which is inside the time a mask shop would accept for a critical layer. The reconstruction is a phase-retrieval problem, and the solver runs 200 iterations on a graphics card.

The attraction of the method is that it removes the optic. A lens for 13.5 nanometres does not exist in a form that can image a mask at the required resolution, and every existing tool works by a proxy such as scanning a beam and measuring the reflected intensity. That proxy responds to amplitude only, so a phase defect has to be found by its faint amplitude signature. A defect of 20 nanometres is found 92 times in 100, and a clean area is flagged wrongly 4 times in 10,000.

What limits the technique is the coherence of the source. A reconstruction needs the illumination to be coherent across the field, and a real source is partially coherent, which blurs the reconstruction and biases the phase. The paper corrects for a measured coherence function, and the correction is the part that would have to be repeated for every source in every mask shop. The throughput is 1 square centimetre a minute, which is slow for a plate that is 15 centimetres across.
