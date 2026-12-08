# Creature prototype test plan

Only record a test as PASS after running it in the target environment. Until then, its status is NOT RUN.

## Environment record

- Starling version: 0.9.0
- Starling game build pin: ff303502a4f7982551a0e0d3622d9268efe9e829
- Minecraft version: Java 26.3
- Mod API: Horizon Mod API 0.2
- Package format: native .hmod
- Device/client native compile: not yet run

## Automated checks

| ID | Test | Procedure | Expected result | Status |
|---|---|---|---|---|
| CI-01 | Package pipeline | Run GitHub Actions after resource generation and manifest validation | PNG texture generated; JSON validated; .hmod archive passes ZIP integrity and is uploaded | PASS (run #5; native Rust compilation not included) |
| CI-02 | Native Rust compilation | Install the .hmod in Starling 0.9.0 and use Options → Mods → Compile | Starling accepts the pinned API and compiles the mod without Rust errors | NOT RUN |

## In-game test cases

| ID | Test | Procedure | Expected result | Status |
|---|---|---|---|---|
| ITEM-01 | Whistle registration | Run /give @p something:tarantula_whistle | Item is granted and displays its custom pixel-art texture | NOT RUN |
| UI-01 | Radial menu | Right-click the whistle | Ten selectable command slots and the tarantula information panel open | NOT RUN |
| UI-02 | Menu input | Select each radial slot and close the screen | Cursor selection works; placeholder slots do not issue game commands; screen closes cleanly | NOT RUN |
| MODEL-01 | Silhouette | Run /summon something:tarantula and inspect from top, side, and front | Readable tarantula anatomy; no major intersections | NOT RUN |
| AI-01 | Autonomous exploration | Observe the summoned entity on flat ground | It moves slowly and explores without attacking while calm | NOT RUN |
| RIG-01 | Leg articulation | Move the creature and inspect each leg | Joints articulate without visible tearing or severe clipping | NOT RUN |
| ANIM-01 | Idle | Observe the creature while stationary | Subtle, stable idle motion; no foot jitter | NOT RUN |
| MOVE-01 | Walking | Observe it over a flat test surface | Feet contact the surface consistently; body does not visibly slide excessively | NOT RUN |
| COLL-01 | 1×1 opening | Approach and attempt to pass through a one-block-wide, one-block-high opening | Record whether the body and folded legs can pass without clipping or getting stuck | NOT RUN |
| MOVE-02 | Narrow turn | Turn inside a narrow corridor | No persistent wall penetration or collision lock | NOT RUN |
| COLL-02 | Floor and wall | Walk along a floor and test contact near a wall | Collision remains stable; no unexplained teleporting | NOT RUN |
| PERF-01 | Runtime cost | Observe frame stability with the creature active | Record frame rate and any visible stutter on the target device | NOT RUN |

## Required result format

For each in-game run, record:
- Test ID
- Exact client/build and device
- PASS / FAIL / BLOCKED
- Steps actually performed
- Observed result
- Screenshot or short video, if available
- Relevant log/error output

Do not change expected results after a failure merely to make a test pass. If the requirement changes, document the change in DECISIONS.md.
