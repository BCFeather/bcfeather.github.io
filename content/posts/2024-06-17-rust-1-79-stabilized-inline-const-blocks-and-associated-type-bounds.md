---
slug: "rust-1-79-stabilized-inline-const-blocks-and-associated-type-bounds"
title: "Rust 1.79 stabilized inline const blocks and associated type bounds"
date: "2024-06-17T10:30:00+08:00"
categories: [technology]
description: "Rust 1.79.0 arrived on 13 June with stable inline const expressions, associated type bounds, longer temporary lifetime extension and a frame-pointer standard library, plus new tier-three targets."
---

Programming-language releases usually bundle small ergonomic fixes with a few features that change how code is written, and Rust 1.79.0 followed that pattern on 13 June. The headline additions stabilised inline const blocks and associated type bounds, two long-requested pieces of the type system, while the standard library began compiling with frame pointers for easier profiling. The release also extended temporary lifetime rules and added two new tier-three targets.

Inline const blocks let a constant expression appear directly in expression position, including expressions that depend on generic parameters and inferred types, instead of forcing a separate const item. Associated type bounds, tracked under RFC 2289, allow a trait bound to constrain an associated type inline, so a function can accept a trait object whose associated type satisfies another bound without naming it separately. The compiler also extended temporary lifetime extension to if and match expressions, and the standard library now builds with force-frame-pointers enabled. The release raised the minimum supported LLVM version to 17.

The two type-system features address recurring friction in generic code. Before inline const blocks, a value computed at compile time had to be declared as a named constant and then referenced, which scattered small constants across a module. Associated type bounds remove a workaround in which developers repeated the bound on every use of an associated type, and the compiler can now check the constraint at the call site. Frame pointers in the standard library make stack traces and profiler samples more reliable on platforms where the compiler previously omitted them.

Cargo gained a Microsoft-version-aware dependency selection mode that picks a compatible version for the declared minimum Rust version, and the file-list backend now defaults to gitoxide for faster git operations. The check-cfg compiler flag, which validates expected cfg names, was stabilised for the compiler even though the Cargo integration remained unstable. New tier-three targets include aarch64-apple-visionos for Apple's headset platform and riscv32ima-unknown-none-elf for bare-metal RISC-V, while several Windows targets moved to tier two.

The release is incremental rather than a breaking change, and projects on older toolchains still need to opt into the new features through the appropriate edition. The Cargo check-cfg integration and some web assembly features remain unstable, and tier-three targets receive no official prebuilt binaries or guaranteed testing. The frame-pointer change increases binary size and may affect performance-sensitive code, so teams should measure before adopting it for release builds.

Upcoming release cycles will show how quickly crate authors adopt inline const blocks and associated type bounds, and whether the Cargo MSRV-aware selection reduces the version-pinning work in large dependency trees. Teams can test the stable toolchain in CI before the next point release, while the tier-three targets remain useful for embedded and headset experiments. For most projects, 1.79 is a quiet upgrade that removes boilerplate and improves diagnostics without requiring a migration.
