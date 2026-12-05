---
slug: "two-exchange-only-qubits-run-in-parallel-on-six-dots"
title: "Two exchange-only qubits run in parallel on six dots"
date: "2025-11-26T10:40:00+08:00"
categories: [science]
description: "Six quantum dots in a line hosted two exchange-only qubits operated simultaneously, with randomized benchmarking showing that parallel pulses preserve control quality and with the first iSWAP gate and charge-locking readout for the encoding."
---

A quantum processor spends its coherence on control, and every nanosecond of a pulse sequence is time the qubits are not storing information. Running operations in parallel is therefore a way of buying fidelity without buying a better qubit. Exchange control is fast, since it comes from a voltage on a gate rather than from a microwave pulse. A schedule that interleaves the pulses of two qubits also shortens the wall-clock time of a two-qubit circuit, which is a resource in its own right. The study is reported in *Nature* on 26 November.

Six quantum dots in a linear arrangement hosted two exchange-only qubits, an encoding in which the logical state lives in the spin of three electrons and the operations are performed by modulating the exchange between neighbours. Each qubit needs its own set of barrier gates, and the two sets sit next to each other on the same device. Three electrons per qubit allow a logical state that is immune to a global magnetic field, which reduces the calibration burden. A linear array of six dots is the smallest device that can host two encoded qubits, and a demonstration at that size is the right place to start.

Parallelism is not free, since a pulse on one barrier changes the potential that the neighbouring qubit sees. The experiment issued pulses on all five barrier gates at once and used randomized benchmarking to compare the result with a sequential schedule, and the quality held. Gate fidelity in the high nineties is the threshold for a surface code, and the paper reports where its numbers sit.

The paper also reports an iSWAP gate for the encoding and a readout scheme that locks the charge during measurement, both of which are firsts for exchange-only qubits. A two-qubit gate and a readout that does not disturb the neighbouring dot are the two pieces a scaling argument needs. Charge noise is the dominant dephasing source in a silicon device, and the readout scheme is designed to suppress it.

Cross-entropy benchmarking validated the result, which matters because randomized benchmarking alone can hide coherent errors. The two benchmarks answer different questions, and reporting both is the standard a superconducting group would be held to. The five barrier gates are controlled by an arbitrary waveform generator, and the parallel schedule fits the bandwidth.

Semiconductor spins are attractive because a fab can make a large array, and the experiment is a demonstration on an array of six. A useful machine needs thousands, and the question is whether the crosstalk that the parallel pulses manage at six remains manageable at a hundred. A two-dimensional array is the next step, and the crosstalk measured here is the parameter that will decide its size.

Exchange-only encoding avoids the need for a magnetic field gradient and for individual addressability of every electron, which simplifies the wiring. The trade-off is a longer gate sequence per logical operation, and parallel execution is exactly what compensates for the length. Spin qubits inherit a fabrication process, and an array that a foundry can print is the reason the platform attracts investment.
