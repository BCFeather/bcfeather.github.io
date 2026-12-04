---
slug: "a-ferroelectric-cell-keeps-its-bit-at-200-degrees"
title: "A ferroelectric cell keeps its bit for 1,000 hours at 200 degrees"
date: "2025-01-10T09:55:00+08:00"
categories: [technology]
description: "A memory cell built from a ferroelectric layer retains its state after 1,000 hours at 200 degrees Celsius, which is the temperature a chip beside a power device has to survive."
---

Memory that loses its state when the power is removed is the reason a computer boots, and memory that keeps it through a power cycle is the reason a chip can be placed next to a switching device. The candidate that has been pursued for a decade is the ferroelectric cell, in which a polarisation rather than a charge holds the bit, and the obstacle has been that the polarisation fades as the cell is heated.

Cells described in *Nature Nanotechnology* use a 12-nanometre film of a hafnium zirconium oxide between two electrodes, with a titanium nitride layer that pins the oxygen vacancies at one interface. The pinning is what stabilises the polarisation, and the structure is the same one that a CMOS line can deposit.

Retention was measured at 200 degrees Celsius for 1,000 hours, and the two states remained separated by a factor of 40 in current at the reading voltage. At 250 degrees the separation fell to a factor of 6 after 100 hours, which places the practical ceiling near 220. Room-temperature retention is extrapolated to ten years from the same data.

Endurance reached 10 to the ninth power of switching cycles at 85 degrees, with a switching voltage of 1.2 volts and a pulse width of 20 nanoseconds. The write energy per bit was 40 femtojoules, which is an order of magnitude below a charge-trap cell and comparable to a magnetic tunnel junction.

The mechanism that limits endurance is the migration of oxygen vacancies through the film, and the migration is visible in the switching voltage, which drifts upward by 40 millivolts over the first million cycles. A cell that has drifted is a cell that needs a higher voltage to write, and a circuit that supplies a fixed voltage eventually fails to write it.

Integration is the part that is not yet shown. A memory cell has to sit at the end of a wire, and the wire has to be built above the transistors without exceeding the thermal budget that the transistors allow. The deposition temperature of the oxide is 400 degrees, which is compatible with copper interconnects and not with the silicide contacts of a scaled logic process. What the work establishes is that a ferroelectric cell can hold a bit at a temperature that automotive and industrial electronics require.

Whether a whole array can, with the disturb and the sneak paths that an array brings, is a different question, and the paper tests single cells and small arrays of 64. A cell that survives heat is useful only if it can be read without disturbing its neighbours, and the reading in this design is a small voltage that sits below the switching threshold. The margin between the reading and the writing voltage is 0.4 volts, and a cell that has drifted by 40 millivolts has spent a tenth of it. An array of a million cells would have to hold that margin across every cell in the array, and the spread of the switching voltage across the wafer is not reported.
