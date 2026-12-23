# SteveCrawler — native Sunrise mod bootstrap

This branch is the isolated Starling 0.9.3 port. It deliberately starts with a small native mod before adding the entity, model or animations.

## Build target

- Starling source/build: `e8f7d1528fd3384287110e52b62f770e0bae0df6`
- Game line: Minecraft Java 26.3
- Rust toolchain: read from the pinned Starling checkout's `tools/ci/rust-version` (currently 1.99.1)
- Mod format: Sunrise native `.smod`

The Starling build does not have a published Sunrise SDK release under its source commit. The workflow therefore builds a **local SDK from that exact Starling checkout** using the repository's official `tools/developer_sdk.sh`, builds the matching `cargo-sunrise-mod` tool, and generates the project with `cargo sunrise-mod new --template native --sunrise <commit>`.

The ID `0a875da91dbb0fdcb7ba8c42c11341aa229af51a` found in the working World Atlas `.hmod` is retained as provenance only. It is a Horizon SDK identifier, not the Sunrise build pin, and must not be substituted for the Starling/Sunrise commit.

## Phase 1 scope

- Generate a native Sunrise project using the official CLI template.
- Compile and package the minimal native hook.
- Run the template's Rust test.
- Upload the resulting `.smod` and generated source project as GitHub Actions artifacts.

No custom entity, spawn egg, model, texture conversion, AI or animation is included in this phase. Those are subsequent phases after the native project builds against the exact target SDK.

## Build

Push to `something` or run **SteveCrawler phase 1** manually in GitHub Actions. The workflow builds the local SDK and uses the official `cargo sunrise-mod check` and `cargo sunrise-mod build` commands. It does not hand-write a mod manifest or package the archive with a custom script.
