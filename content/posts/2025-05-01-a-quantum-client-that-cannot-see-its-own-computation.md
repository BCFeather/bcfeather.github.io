---
slug: "a-quantum-client-that-cannot-see-its-own-computation"
title: "A quantum client that cannot see its own computation"
date: "2025-05-01T09:40:00+08:00"
categories: [science]
description: "Blind quantum computing lets a weak client delegate a calculation without revealing it, and a *Science* paper demonstrates the protocol on solid-state qubits across a network."
---

A client with a small quantum device and a server with a large one is the arrangement that quantum networks promise. The client wants the answer and not the algorithm, and the server wants the fee and not the data. Blind computing is the protocol that gives both of them what they want. A client that cannot afford the machine is a client that has to trust the party that owns it. Trust is what the protocol replaces with a proof, and a proof is what a business arrangement needs. A small device that hides a computation is a device that a hospital or a bank could own.

A paper in *Science* on 1 May 2025 implements the protocol with solid-state qubits at two nodes. The client prepares states that hide the computation, the server performs gates on them, and the client undoes the hiding at the end. Hiding and unhiding is the whole of the cryptography. The hiding is unitary, and a unitary that the client chooses is a key that the server cannot read. A key that is consumed per computation is a key that makes replay useless. The client's choices are classical, which is why the client's hardware can be modest.

Blindness rests on the client's ability to hide the input in a way that the server cannot detect. The server sees a sequence of states that could correspond to many computations, and the client's classical choice selects which one it was. The security is information-theoretic rather than computational, which is the strongest form available. Information-theoretic security does not depend on the hardness of a problem. That independence is the reason the protocol is interesting to people who do not trust number theory. A proof that rests on physics is a proof that outlives the cryptanalysis that breaks number theoretic schemes.

Distributed means that the two nodes are separate and connected, and a solid-state implementation means that the qubits are superconducting circuits and not photons in fibre. Circuits are the platform on which a large quantum computer would be built, so the demonstration is on the right platform. Photons travel well and circuits compute well, and a network needs both. The demonstration joins the two, and the join is what a real deployment would look like. Superconducting circuits are what the largest machines use, and the protocol is demonstrated on that platform.

The scale is the caveat. The computation demonstrated is small, and the number of qubits that a server needs grows with the size of the problem. A protocol that works for a few gates works in principle for many, and the engineering that would scale it is the open problem. The number of server qubits is the resource that grows, and growth is where cost lives. The number of gates that the demonstration runs is small, and the scaling is the open engineering.

What the demonstration establishes is that the protocol can run on hardware that a company might sell. That is a statement about feasibility and not about security in practice, and both are needed before a client would trust a server. Trust in a vendor is the alternative to a protocol, and an alternative that costs less until it fails.
