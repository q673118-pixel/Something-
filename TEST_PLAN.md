# Creature prototype test plan

Only record a test as **PASS** after running it in the target environment. Until then, its status is **NOT RUN**.

## Environment record

- Starling version: 0.9.0
- Exact build identifier: not recorded yet
- Minecraft version reported by client: not verified yet
- Mod API / package format: not verified yet

## Test cases

| ID | Test | Procedure | Expected result | Status |
|---|---|---|---|---|
| MODEL-01 | Silhouette | Inspect the model from top, side, and front | Readable tarantula anatomy; no major intersections | NOT RUN |
| RIG-01 | Leg articulation | Move each leg through its intended range | Joints articulate without visible tearing or severe clipping | NOT RUN |
| ANIM-01 | Idle | Observe the creature while stationary | Subtle, stable idle motion; no foot jitter | NOT RUN |
| MOVE-01 | Walking | Move over a flat test surface | Feet contact the surface consistently; body does not visibly slide excessively | NOT RUN |
| COLL-01 | 1×1 opening | Approach and attempt to pass through a one-block-wide, one-block-high opening | Record whether the body and folded legs can pass without clipping or getting stuck | NOT RUN |
| MOVE-02 | Narrow turn | Turn inside a narrow corridor | No persistent wall penetration or collision lock | NOT RUN |
| COLL-02 | Floor and wall | Walk along a floor and test contact near a wall | Collision remains stable; no unexplained teleporting | NOT RUN |
| PERF-01 | Runtime cost | Observe frame stability with the creature active | Record frame rate and any visible stutter on the target device | NOT RUN |

## Required result format

For each run, record:
- Test ID
- Exact client/build and device
- PASS / FAIL / BLOCKED
- Steps actually performed
- Observed result
- Screenshot or short video, if available
- Relevant log/error output

Do not change expected results after a failure merely to make a test pass. If the requirement changes, document the change in DECISIONS.md.
