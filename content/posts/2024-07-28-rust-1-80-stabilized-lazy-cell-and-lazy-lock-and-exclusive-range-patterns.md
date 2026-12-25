---
slug: "rust-1-80-stabilized-lazy-cell-and-lazy-lock-and-exclusive-range-patterns"
title: "Rust 1.80 stabilized lazy initialization and exclusive range patterns in match arms"
date: "2024-07-28T10:36:00+08:00"
categories: [technology]
description: "Rust 1.80 stabilized LazyCell and LazyLock for delayed initialization, exclusive range patterns in match arms and prelude size and alignment functions, alongside Cargo and Rustdoc improvements."
---

Rust releases arrive on a fixed six-week cadence, and version 1.80.0 landed on 25 July with a small set of features that simplify common patterns. The headline additions stabilised lazy initialization types and exclusive range patterns in match arms, while the standard library added four size and alignment functions to the prelude. The release also advanced the compiler's configuration checking and the Cargo update workflow.

LazyCell and LazyLock delay initialization until a value is first accessed, with the initialization function stored inside the cell. The thread-safe LazyLock suits static values, while LazyCell omits synchronization and fits thread-local storage. Both types extend the OnceCell and OnceLock types stabilized in version 1.70 by carrying the initializer with them, which removes the need to call get_or_init at every access. The language also stabilized exclusive range patterns, so a match arm can express a half-open range such as a..b without a workaround.

The prelude addition brings size_of, size_of_val, align_of and align_of_val into scope without an explicit import, and the compiler now treats the check-cfg flag as always enabled after its stabilization in 1.79. Cargo stabilized updating a dependency to a yanked version with `cargo update --precise`, and cargo add no longer changes the permissions of an existing Cargo.toml file. Rustdoc gained reference search and a stable option for custom code classes in documentation.

The compiler side includes C23-style variadics without a named parameter, zero-byte offset reads on arbitrary pointers and a new tier-three target for x86_64-unknown-linux-none. The release also changed some compatibility details: ReentrantLockGuard no longer implements Sync when its wrapped value is not Sync, and type inference for Box<str> iteration can break older versions of the time crate. Rustfmt estimates line lengths differently for non-ASCII characters, which may shift formatting in projects with multilingual strings.

Version 1.80 is incremental rather than a breaking change, and projects on older toolchains can adopt the stable features through the appropriate edition. LazyCell and LazyLock do not remove the need to reason about initialization order or thread safety, and the new range patterns only apply inside match expressions. The check-cfg integration and the yanked-version update address developer friction, but they do not change the language's memory-safety guarantees. Teams should run the full test suite before upgrading, because the inference and formatting changes can surface in existing code.

Upcoming release cycles will show how quickly crate authors adopt LazyLock for global state and exclusive range patterns in match arms, and whether the prelude functions reduce boilerplate in low-level code. Teams can test the stable toolchain in CI before the next point release, while the tier-three target remains useful for niche Linux environments. For most projects, 1.80 is a quiet upgrade that removes boilerplate and tightens tooling without requiring a migration.
