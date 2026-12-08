# Something — Tarantula Prototype

Native Rust `.hmod` for Starling 0.9.0 / Minecraft 26.3.

## Current prototype contents

- Custom `something:tarantula_whistle` item with a generated pixel-art texture.
- Right-click opens a cursor-driven radial command screen with ten placeholder slots and an AI status panel.
- `/summon something:tarantula` creates a content-defined living type based on the vanilla cat class. It uses a custom renderer and a native exploratory movement goal.
- The rendered body is a first-pass procedural low-poly model. The entity's underlying collision dimensions still come from its vanilla template and are not yet the final tarantula dimensions.

The ten menu entries are UI placeholders only. They do not issue commands yet.

## Build and install

GitHub Actions packages this folder as a flat `.hmod` archive and uploads it as a workflow artifact. It also checks formatting and validates the JSON and archive structure.

Open the resulting `.hmod` with Starling 0.9.0, enable the mod, then use **Options → Mods → Compile**. Native compilation is performed by Starling for the exact installed game build; GitHub Actions does not produce the phone's compiled native library.

Native code runs with the game's permissions. Install only builds you trust.
