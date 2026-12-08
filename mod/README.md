# Something — Tarantula Prototype

Native Rust .hmod for Starling 0.9.0 / Minecraft Java 26.3.

## Inventory items

The mod adds a dedicated **Something** creative tab with two custom items:

- `something:tarantula_spawn_egg` — custom spawn egg based on the vanilla spider spawn egg. Its `minecraft:entity_data` component targets `something:tarantula`; its icon is a bespoke gold-and-brown egg with a tarantula emblem.
- `something:tarantula_whistle` — the control item, with its own icon. Right-click is intended to open the cursor-controlled radial menu with ten placeholder entries and an information panel.

The generated 32×32 pixel-art icons are created by `tools/generate_assets.py` during CI.

## Prototype entity

- Custom entity ID: `something:tarantula`.
- Command fallback:
  `/summon something:tarantula`
- The renderer draws a first-pass procedural low-poly tarantula silhouette from cuboids.
- A native exploratory movement goal is attached to the living type.

## Known prototype limits

Starling 0.9.0's documented data-defined living types copy a limited set of vanilla mob classes. A spider class is not in the documented template list, so this prototype temporarily uses the cat class as its underlying living type. Its inherited cat behavior and collision dimensions remain. The visible model is a tarantula, but this is not yet a fully independent spider entity.

The model is not yet the final segmented rig. Its leg motion is only a small visual swing; it does not yet fold around nearby blocks. The 1×1 opening requirement has not been tested or implemented as collision-aware leg adaptation.

The ten menu entries are selectable UI placeholders. They do not issue commands yet. The status panel currently displays prototype labels, not live biological telemetry.

## Build and install

GitHub Actions generates all item textures, validates JSON and package pins, and packages this folder as a flat .hmod archive. The workflow artifact is named `something-native-hmod`.

1. Open the repository's Actions tab and select the latest successful "Something native mod" run.
2. Download its `something-native-hmod` artifact ZIP and extract the .hmod file.
3. Open the .hmod with Starling 0.9.0 and enable the mod.
4. In Options → Mods, run Compile. Starling compiles the native Rust source for the exact installed game build.

GitHub Actions validates and packages the source; it does not compile the target native game library. Rust API compatibility is not yet confirmed until the Starling Compile step succeeds on the target client.

Native code runs with the game's permissions. Install only builds you trust.
