# Project decisions

This file is the source of truth for decisions explicitly agreed for Something. Proposals and unverified assumptions must be labeled as such.

## Confirmed

| Topic | Decision |
|---|---|
| Project name | Something |
| Target client | Starling 0.9.0 |
| Minecraft target | Java 26.3; exact compatibility still to be verified |
| Mod implementation | Native Rust using the Horizon Mod API, packaged as `.hmod` |
| Mod package | Native `.hmod` package |
| Build automation | GitHub Actions validates resources and packages `.hmod` on every push/PR; manual workflow dispatch is also enabled. Starling performs the target-native compile on device/service |\n| Native build pins | Starling v0.9.0 game build `ff303502a4f7982551a0e0d3622d9268efe9e829`; Horizon Mixins revision `5a64af938ec86b00d53d16a408aabc0038fb3e57` |
| Main creature | *Grammostola pulchripes* (Chaco golden knee tarantula) |
| Initial scope | Test prototype: model, rig, animation, movement, collision |
| First spatial test | Attempt to pass through a 1×1-block opening |
| Locomotion prototype | Hybrid gait: coordinated leg groups during ordinary walking, with individual leg adaptation around obstacles |
| Prototype model scale | Large: approximately one Minecraft block in leg span; exact body and collision dimensions remain to be measured and tested |
| Prototype model detail | Medium: anatomically segmented legs and realistic body silhouette, with primary surface details; fine hair/detail density is deferred |
| Prototype movement surfaces | Ground and ordinary blocks only; wall and ceiling climbing are deferred until ground locomotion and collision tests pass |
| Control item and menu | Add a textured in-game item; right-click opens a polished cursor-based menu intended to contain at least 10 interesting commands. Command behaviors are not implemented yet; the tarantula remains autonomous for now |
| Control item name | Tarantula Whistle |
| Command menu layout | Hybrid: radial command wheel plus a separate tarantula information panel |
| Tarantula information panel | Show biological state and behavior only for now; hunger and thirst systems are excluded from the current scope |
| Prototype control | The tarantula currently moves autonomously under AI; player-follow behavior is also part of the intended control direction, but its exact activation is not yet defined |
| Mod direction | Realistic creature behavior, with optional arachnophobia/accessibility settings |
| Calm behavior concept | Natural, slow, exploratory; does not attack while calm |
| Aggression concept | May become faster, pursue, and attack when aggressive |
| Aggression triggers | Player within 2 blocks, or the spider receives damage |
| Asset policy | Do not use the paid FeralMotion tarantula asset without an appropriate license; create an original model |

## Not yet decided / must be verified

- Exact Starling 0.9.0 build identifier and exact Horizon SDK commit, including the pinned Rust toolchain and mod API contract.
- Supported native package manifest fields and build toolchain for the selected Starling 0.9.0 build.
- Whether custom entities, item registration/use, custom screens, rendering, collision, and AI are all available through that exact API.
- Model scale and collision-box dimensions.
- Passage-through behavior: the tarantula should realistically bend and reposition its legs to adapt to a 1×1-block opening; this is the selected prototype target.
- Rig topology, animation system, texture resolution, and performance budgets.
- Aggression cooldown and calming duration.
- Arachnophobia/accessibility options and their exact effects.

## Change control

When a confirmed decision changes, update this file and explain why in the commit message. Do not silently replace a confirmed requirement with an assumption.