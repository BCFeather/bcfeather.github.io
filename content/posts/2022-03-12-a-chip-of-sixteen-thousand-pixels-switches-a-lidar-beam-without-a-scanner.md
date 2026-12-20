---
slug: "a-chip-of-sixteen-thousand-pixels-switches-a-lidar-beam-without-a-scanner"
title: "A chip of sixteen thousand pixels switches a LiDAR beam without a scanner"
date: "2022-03-12T11:20:00+08:00"
categories: [technology]
description: "A 128 by 128 focal plane switch array on a silicon photonic chip covers a 70° field of view with 0.6° addressing and ranges to 1.7 cm."
---

A LiDAR measures distance by timing light, and the scanner that steers the beam has kept the instrument large, fragile and expensive. Rotating mirrors wear out, and each one adds a mechanical failure that a car cannot afford. Mechanical scanning also limits the rate, because a mirror that must turn through a field of view cannot revisit a region faster than its inertia allows.

Focal plane arrays replaced the scanner with a chip that switches between emitters, which removed the moving parts. Their resolution had stalled at 512 pixels or fewer, which is too few for a sensor that must see a whole scene. Switching in the electrical domain promised speed, and the arrays delivered it at a resolution that left the field narrow.

The array reported here carries 16,384 pixels in a \(128 \times 128\) grid of grating antennas. Microelectromechanical actuators switch between them, and both are monolithically integrated on a \(10 \times 11\) mm silicon photonic chip. Each pixel is an antenna that emits and receives, and the switch chooses which one is connected to the laser. The \(10 \times 11\) mm die holds the photonics and the mechanics together, which removes an alignment step.

Field of view is \(70^{\circ} \times 70^{\circ}\), with addressing at \(0.6^{\circ} \times 0.6^{\circ}\) and beam divergence of \(0.050^{\circ} \times 0.049^{\circ}\). The beam can be sent to any pixel rather than swept across the field, which lets a system spend its light where the scene has detail. Random access is the property a perception system wants, since a tracking loop can follow an object without scanning the space around it. The addressing also sets how much of a scene the receiver samples per second, which is the throughput a perception stack budgets for.

Ranging used frequency-modulated continuous waves in a monostatic arrangement, putting the local oscillator and the returning light on the same path. That yields a distance resolution of 1.7 cm and avoids the timing electronics a pulsed system needs. Coherent detection also measures velocity through the Doppler shift, which a pulsed time-of-flight sensor cannot do directly.

Limits are the tested fraction and the environment. A \(128 \times 96\) subarray was wire bonded and measured, so the full array is a design rather than a result. Temperature and vibration in a car are tests the paper does not report, and a MEMS switch that must move millions of times is a reliability question. Optical loss across the switch array is the other number that matters, because a beam that leaves the chip weak is a beam that cannot see far.

What it changes is the economics of a depth sensor. A chip that comes out of a CMOS foundry can be made in the volumes cars, drones and phones need, and the scanner that priced LiDAR out of those markets leaves the bill of materials. Range is the specification this paper leaves implicit, since 1.7 cm of resolution says nothing about how far the light travels before it is lost in noise.
