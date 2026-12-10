---
slug: "a-wallet-signature-drains-146-billion-dollars-from-an-exchange"
title: "A wallet signature drains 1.46 billion dollars from an exchange"
date: "2025-02-26T18:20:00+08:00"
categories: [technology]
description: "Bybit lost about 401,000 ether to a compromised signing interface, the largest crypto theft on record, and the FBI attributed it to North Korea's Lazarus group within days."
---

Bybit, a crypto exchange based in Dubai, reported on 21 February that about 401,000 ether had left one of its cold wallets, worth roughly 1.46 billion dollars at the time. It was the largest theft in the industry's history and the largest by value in a single transaction. The transfer was spotted by on-chain analysts within minutes, and the chief executive confirmed it in a live session on X.

The mechanism was a signing interface, not a smart contract flaw. The exchange used a multisignature arrangement in which a provider, Safe, held a wallet interface and two signers approved transactions. Investigators at several firms concluded that a developer machine at the provider had been compromised and that the code presented to the signers was altered to show a routine transfer while the payload moved the funds. Safe said it had rebuilt the interface and rotated the credentials of the affected developer, and it published an incident report two days later.

Analysts traced the laundering within hours. The ether moved through hundreds of addresses, was split into smaller amounts and began converting into other tokens. Chainalysis and Elliptic attributed the pattern to TraderTraitor, the campaign that United States agencies link to the Reconnaissance General Bureau, and the FBI confirmed the attribution on 26 February. The funds passed through more than 11,000 addresses in the first 48 hours, a pattern analysts describe as a mixer in formation.

The exchange's response was financial. Bybit covered the shortfall from its own reserves and from a bridge loan, met withdrawal requests within a day and published a proof of reserves that showed customer assets above liabilities. Its token fell and recovered, and the firm said it would reimburse any user who lost funds in the incident. The bridge loan came from a group of trading firms, and the exchange said it had repaid a quarter of it by the end of March.

Operational security is the lesson that the industry keeps learning slowly. Hardware wallets and multisignature schemes protect keys, and they do not protect the screen on which a signer reads what is being signed. A compromised interface turns two honest signers into accomplices. The same technique was used against a hardware wallet provider in 2024, when a compromised library rewrote the address a user was approving.

North Korea's programmes have now taken more than any other actor in the sector, and the funds are used for procurement that sanctions cannot reach. The stolen ether will pass through mixers, over-the-counter brokers and exchanges in jurisdictions with weak supervision, and the recovery rate for thefts of this size has historically been small. Exchanges have since tightened withdrawal reviews, and several have frozen deposits linked to the identified addresses. The stolen funds represent about 0.5 per cent of the total value held on exchanges, a share large enough to move the market when it was first reported.
