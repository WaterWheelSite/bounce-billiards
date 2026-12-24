# Levels and Content Design — Bounce Billiards: The Last Rebound

Owner of the 16-level launch scope, difficulty curve, `bounce-level/1` data format, full sample levels, content pipeline and level acceptance criteria. Mechanics and physics rules are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; feedback by `reward-map.md`; asset IDs by `art-assets.md`.

## 1. Structure

- **Chapters:** 4 (`CHAP-01`..`CHAP-04`), 4 handcrafted levels each, **16 levels total** (`LVL-01-01`..`LVL-04-04`).
- **Content types:** 2 Tutorial (`LVL-01-01`, `LVL-01-02`), 9 Standard (`01-03`, `02-01`, `02-02`, `02-03`, `03-01`, `03-02`, `03-03`, `04-01`, `04-02`), 4 Story (`01-04`, `02-04`, `03-04`, `04-03`), 1 Spectacle (`04-04`, which also carries the finale story beat and final choice).
- **Difficulty tiers:** Tutorial 2, Easy 3, Medium 4, Hard 5, Expert 2. No Relax, Bonus, Daily or Endless type exists at launch: the finite story adventure has no fail-free scoring variant, daily puzzle or generated content.
- **Relief after ramps:** lower-load levels with no new mechanic follow each ramp: `LVL-01-03` (after two tutorials), `LVL-02-01` (after the Chapter 1 story level), `LVL-03-01` (introduces compounding in a forgiving single-cradle loop), and `LVL-04-01` (a mastery remix of the Chapter 3 pattern before the Expert levels).
- **Optional Memory Echoes:** exactly **12** (`MEM-01`..`MEM-12`) across the launch map, at most 1 per level, all reachable in a single save; each unlocks an Echo Log vignette (`AST-ECHO-001`..`AST-ECHO-012`). Chapter distribution: 2 / 3 / 3 / 4.
- **No timer, no daily gate, no purchase gate:** each level has a par shot count and a shot limit of par + 3; optional echoes affect stars and Echo Log only.
- **Full samples:** 9 levels are specified in full in section 4: `LVL-01-01`, `LVL-01-02`, `LVL-01-04`, `LVL-02-01`, `LVL-02-04`, `LVL-03-02`, `LVL-03-04`, `LVL-04-02`, `LVL-04-04`.

### Chapter overview

| Chapter | Title | Location | Levels | Summary | Restoration |
|---|---|---|---|---|---|
| `CHAP-01` | The First Bounce | Kinetic Station | LVL-01-01..LVL-01-04 | Bobo wakes in a dormant energy station and learns to aim, launch, read four elastic materials, wake a rotor and relight the station heart. | RESTORE-01 and RESTORE-02 |
| `CHAP-02` | The Lost Trajectories | Driftfall Canyon | LVL-02-01..LVL-02-04 | Bobo meets Pell in a frozen canyon, captures and replays a sleeping giant's last leap and a broken rotor's last turn, and wakes the canyon. | RESTORE-03 and RESTORE-04 |
| `CHAP-03` | The Endless Rebound | The Switchyard | LVL-03-01..LVL-03-04 | Nim admits she switched off the Pulse to stop an infinite loop; Bobo learns to fuse two echoes and restore a bounded governor. | RESTORE-05 and RESTORE-06 |
| `CHAP-04` | The Final Shot | The First Table | LVL-04-01..LVL-04-04 | Bobo, Nim and Pell reach the First Table, master every collision skill, meet the Pulse Warden and choose how Rebound will bounce again. | RESTORE-07 and RESTORE-08 |

### Launch map

| Level | Title | Ch. | Tier / type | Par (limit) | Optional | New idea | Teaching purpose | Restoration | Story before / after |
|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | First Spark | 1 | Tutorial / Tutorial | 2 (5) | 0 | Aim, launch, rubber bounce, Pulse Seal, Goal Well | Aim and launch Bobo, bounce off coral rubber, light one seal and enter the Goal Well. | N/A | STB-001, STB-002 |
| `LVL-01-02` | Two Beats | 1 | Tutorial / Tutorial | 2 (5) | 1 | Multi-collision shot with a two-hit seal; Stone versus Rubber | One launch can hit several targets; light both pips of a two-hit seal. | RESTORE-01 | STB-003 |
| `LVL-01-03` | Ice Lane | 1 | Easy / Standard | 3 (6) | 0 | Ice tangent slide, curved bumper and three-seal route | Use an ice surface to slide around a corner while hitting two seals in one shot. | N/A | N/A |
| `LVL-01-04` | Station Heart | 1 | Easy / Story | 4 (7) | 1 | Membrane boost, Rotor Gate reaction and memory-bearing station heart | Chain a membrane boost into a rotor hit, wake the station heart and collect a hidden Memory Mote. | RESTORE-02 | STB-004, STB-005 |
| `LVL-02-01` | The Leap That Sleeps | 2 | Easy / Standard | 3 (6) | 0 | Capture a Launch Echo from Mossback and replay it at its Echo Cradle | Capture the sleeping giant's last leap, carry it to the Echo Cradle and cross the canyon. | N/A | STB-006, STB-007 |
| `LVL-02-02` | Two Memories | 2 | Medium / Standard | 5 (8) | 1 | Two Echo Ring slots; choosing which stored leap to spend first | Manage two stored Launch Echoes and choose the order of two canyon leaps. | RESTORE-03 | STB-008 |
| `LVL-02-03` | The Rotor Remembers | 2 | Medium / Standard | 3 (6) | 1 | Capture a Mechanism Echo and replay it at an Echo Socket to extend a bridge | Capture the broken rotor's last rotation, replay it at the Echo Socket and cross the extended bridge. | N/A | STB-009 |
| `LVL-02-04` | Wake the Canyon | 2 | Medium / Story | 5 (8) | 1 | Combine a Launch Echo and a Mechanism Echo across all four materials | Use both echo kinds in one route, wake the canyon and collect its hidden Memory Mote. | RESTORE-04 | STB-010, STB-011 |
| `LVL-03-01` | Loop Line | 3 | Medium / Standard | 4 (7) | 0 | Compound Echo: fuse two Launch Echoes into one new trajectory | Capture two Launch Echoes, fuse them at an Echo Cradle and use the compound launch to light two seals. | N/A | STB-013, STB-014 |
| `LVL-03-02` | Two Into One | 3 | Hard / Standard | 4 (7) | 1 | Compound Echo under pressure with two-hit ice, membrane, stone and rubber seals | Bank two strong Launch Echoes and spend them in one precise compound launch. | RESTORE-05 | STB-015 |
| `LVL-03-03` | Governor's Knot | 3 | Hard / Standard | 5 (8) | 1 | Mechanism Echo and Compound Echo chained in one route | Decide when to spend the Mechanism Echo before banking two Launch Echoes. | N/A | STB-016 |
| `LVL-03-04` | The Endless Rebound | 3 | Hard / Story | 6 (9) | 1 | Full mechanism -> launch -> compound chain with three two-hit seals | Hold two different echo kinds, preserve the right Launch Echo for the compound and restore the governor ring. | RESTORE-06 | STB-017, STB-018 |
| `LVL-04-01` | Dawn Calibration | 4 | Hard / Standard | 5 (8) | 1 | Mastery remix of mechanism, compound and two-hit stone | Recall the full mechanism-plus-compound pattern without a new mechanic. | N/A | STB-019, STB-020 |
| `LVL-04-02` | Ring of Comets | 4 | Hard / Standard | 5 (8) | 1 | Curved membrane arcs and three contacts in one compound shot | Chain two contacts on a curved ice wall inside a single compound launch. | RESTORE-07 | STB-021 |
| `LVL-04-03` | The Warden's Question | 4 | Expert / Story | 6 (9) | 1 | Expert synthesis of every material and both echo kinds before the final choice | Demonstrate every mastered skill in one long chain while the Warden watches. | N/A | STB-022, STB-023 |
| `LVL-04-04` | The Last Rebound | 4 | Expert / Spectacle | 6 (9) | 1 | Finale: every material, every echo type, three two-hit seals and the final choice | Use every mastered skill to wake the First Table, then choose how the Pulse will return. | RESTORE-08 | STB-024 |

### Optional Memory Echo placement

| Memory | Title | Level | Echo Log art | Vignette text |
|---|---|---|---|---|
| `MEM-01` | The First Laugh | `LVL-01-02` | `AST-ECHO-001` | Bobo's first bounce in the station nursery made every lamp flicker with laughter. |
| `MEM-02` | Nim's First Switch | `LVL-01-04` | `AST-ECHO-002` | A young Nim learned that every line she connected carried someone else's next step. |
| `MEM-03` | Pell's Highest Leap | `LVL-02-02` | `AST-ECHO-003` | Pell once jumped the whole canyon just to return a dropped satchel to Nim. |
| `MEM-04` | Mossback's Garden | `LVL-02-03` | `AST-ECHO-004` | The sleeping giant used its last leap to bring water to a garden on the far rim. |
| `MEM-05` | The Quiet Relay | `LVL-02-04` | `AST-ECHO-005` | The first keepers passed a small pulse hand to hand so no island carried it alone. |
| `MEM-06` | Two Trajectories | `LVL-03-02` | `AST-ECHO-006` | Two comets crossed once and taught the builders that a new path can be made from two old ones. |
| `MEM-07` | The Governor's Lullaby | `LVL-03-03` | `AST-ECHO-007` | The governor ring was built to hum a steady rhythm, not to stop the music. |
| `MEM-08` | Nim Closes the Gate | `LVL-03-04` | `AST-ECHO-008` | Nim pulled the great switch with shaking hands because she could not find another way to stop the loop. |
| `MEM-09` | Dawn Calibration | `LVL-04-01` | `AST-ECHO-009` | At dawn the First Table drew one perfect arc and every floating island leaned toward it. |
| `MEM-10` | Comet Ring | `LVL-04-02` | `AST-ECHO-010` | Young comets once orbited the First Table in a laughing ring, each one bouncing the next. |
| `MEM-11` | The Warden Waits | `LVL-04-03` | `AST-ECHO-011` | The Warden kept its post for generations, waiting for someone who would ask before turning the key. |
| `MEM-12` | The Last Rebound | `LVL-04-04` | `AST-ECHO-012` | The final memory is not of a locked door, but of a pulse shared by hands that chose its rhythm together. |

## 2. Difficulty curve

Targets are `ASM` starting values to validate in prototype and vertical-slice playtests. The curve ramps over roughly three levels, then offers a lower-load relief level or a new idea in a safe shape. First-try targets fall from 95% in the tutorial to 28% in the finale; hints and assists are always free.

| Level | Tier | Type | Par / limit | Target first-try (`ASM`) | Avg. time (`ASM`) | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | Tutorial | Tutorial | 2 / 5 | 95% | 2 min | Curiosity and safety | Aim, launch, rubber bounce, Pulse Seal, Goal Well |
| `LVL-01-02` | Tutorial | Tutorial | 2 / 5 | 90% | 3 min | Competence and delight | Multi-collision shot with a two-hit seal; Stone versus Rubber |
| `LVL-01-03` | Easy | Standard | 3 / 6 | 82% | 3 min | Curiosity, low pressure | Ice tangent slide, curved bumper and three-seal route |
| `LVL-01-04` | Easy | Story | 4 / 7 | 72% | 5 min | Competence, relatedness | Membrane boost, Rotor Gate reaction and memory-bearing station heart |
| `LVL-02-01` | Easy | Standard | 3 / 6 | 78% | 4 min | Wonder at echo discovery | Capture a Launch Echo from Mossback and replay it at its Echo Cradle |
| `LVL-02-02` | Medium | Standard | 5 / 8 | 66% | 5 min | Autonomy in echo order | Two Echo Ring slots; choosing which stored leap to spend first |
| `LVL-02-03` | Medium | Standard | 3 / 6 | 66% | 4 min | Competence, spatial insight | Capture a Mechanism Echo and replay it at an Echo Socket to extend a bridge |
| `LVL-02-04` | Medium | Story | 5 / 8 | 56% | 6 min | Relatedness, mastery blend | Combine a Launch Echo and a Mechanism Echo across all four materials |
| `LVL-03-01` | Medium | Standard | 4 / 7 | 62% | 5 min | Insight, creative combination | Compound Echo: fuse two Launch Echoes into one new trajectory |
| `LVL-03-02` | Hard | Standard | 4 / 7 | 48% | 6 min | Focused mastery | Compound Echo under pressure with two-hit ice, membrane, stone and rubber seals |
| `LVL-03-03` | Hard | Standard | 5 / 8 | 44% | 7 min | Planning and synthesis | Mechanism Echo and Compound Echo chained in one route |
| `LVL-03-04` | Hard | Story | 6 / 9 | 36% | 8 min | Relatedness, earned pride | Full mechanism -> launch -> compound chain with three two-hit seals |
| `LVL-04-01` | Hard | Standard | 5 / 8 | 52% | 8 min | Confidence, familiar pattern | Mastery remix of mechanism, compound and two-hit stone |
| `LVL-04-02` | Hard | Standard | 5 / 8 | 34% | 8 min | Mastery peak | Curved membrane arcs and three contacts in one compound shot |
| `LVL-04-03` | Expert | Story | 6 / 9 | 28% | 9 min | Reflection, full vocabulary | Expert synthesis of every material and both echo kinds before the final choice |
| `LVL-04-04` | Expert | Spectacle | 6 / 9 | 28% | 10 min | Awe, ownership, shared choice | Finale: every material, every echo type, three two-hit seals and the final choice |

## 3. Content unit data format — `bounce-level/1`

Each level is stored as JSON under `data/levels/<level-id>.json`. All 16 launch levels are present and validate against the field and state rules below. Geometry positions in the final build are authored in the Unity Level Definition asset and exported to the same schema; the canonical solution is an event-level plan (sequence of launch events, echo operations and contacts) checked by `tools/verify_level_solutions.py`.

| Field | Rule |
|---|---|
| `schema` | Must be `bounce-level/1`. |
| `id` | Unique `LVL-<chapter>-<index>`; 16 values `LVL-01-01`..`LVL-04-04`. |
| `chapter`, `index` | Integer chapter 1-4 and index 1-4 matching the ID. |
| `titleKey`, `title` | Localization key and English working title. |
| `tier`, `type`, `difficulty` | Allowed enums: tier `Tutorial/Easy/Medium/Hard/Expert`; type `Tutorial/Standard/Story/Spectacle`. |
| `parShots`, `shotLimit` | Integer par 2-6; shot limit equals par + 3. |
| `starRules` | Fixed rules: 1 star = goal complete; 2 stars = complete with shots <= par + 2; 3 stars = complete with shots <= par and all optional motes collected. |
| `optionalEchoTotal`, `optionalMoteIds`, `motes` | Count equals optional mote list length (0 or 1 at launch); each mote ID exists in `MEM-01..MEM-12` and is placed once across the launch map. |
| `music`, `storyBefore`, `storyAfter`, `restoration` | Existing IDs from `animation-audio.md`, `narrative.md`; `null` allowed for story/restoration where not applicable. |
| `nodes`, `startNode`, `goalId` | Rest-point IDs; start and goal nodes must exist; goal is `G`. |
| `seals` | Each seal has `id`, `hits` 1 or 2, `material` in `rubber/stone/ice/membrane`, `required: true`. |
| `sources` | `kind` is `launch` (with vector `[vx,vy]`, magnitude 4-16 m/s) or `mechanism`. |
| `cradles`, `sockets` | Each references an existing node; sockets match a mechanism source and open an existing bridge. |
| `rotors`, `bridges` | Rotors reference existing bridges; bridges start closed unless `initiallyOpen`. |
| `canonicalSolution` | Ordered launch events (`shot`, `from`, `mode`, `aimDeg`, `powerPct`, `echo`, `fuse`, `contacts`, `restAt`) and mechanism replay events (`action: replayMechanism`, `at`, `echo`). Normal shots require aim 0-360 and power 20-100; echo shots require the echo in the ring and a matching cradle at `from`; compound shots require two distinct launch echoes in the ring and a cradle at `from`; contacts are ordered and validated against seals, motes, sources, rotors, bridges and goal. |
| `targetFirstTry`, `expectedMinutes` | Positive starting values labelled `ASM` until playtest; not used by runtime rules. |

**Validation rules:** unique IDs; all referenced node, source, cradle, socket, rotor, bridge, seal and mote IDs exist; positions in-bounds and non-overlapping in the Unity authoring asset; canonical shot count equals par; every required seal completes before the goal contact; goal is the final contact; every optional mote is collected in the canonical solution so three stars are reachable; echo ring never exceeds 2; captured sources do not capture again; compound vector stays within 4-16 m/s; bridge crossing requires the bridge open; no shot after goal.

**Example file:** [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json). All 16 JSON files follow the same shape.

## 4. Full sample levels

### `LVL-01-01` — First Spark (Tutorial Tutorial)

| Field | Content |
|---|---|
| Goal | Aim from Bobo, launch, bounce off coral rubber and light one seal; then settle and roll into the Goal Well. |
| Layout | One sealed chamber with a launch pad on the left, a curved coral rubber wall on the right, one pulse seal above the wall and a Goal Well on the lower ledge. |
| Layout note | Node P_start at left pad (x=2,y=3); rubber curve on right face; S1 above the bounce; P_pad1 on the middle ledge; Goal Well G lower-right; void boundary outside chamber. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber surface; OBJ-006 Pulse Seal S1 (1 hit, rubber); OBJ-013 Goal Well; OBJ-016 Perch (2). |
| Limits and stars | Par **2** shots; shot limit **5**; optional Memory Echoes **0**. 1 star = complete; 2 stars = complete within 4 shots; 3 stars = complete within 2 shots. |
| Canonical solution | Shot 1: aim 18 degrees, power 60%, bounce off the coral rubber wall into S1, settle on the middle pad. Shot 2: aim 35 degrees, power 55%, roll into the Goal Well. |
| Optional echoes | None |
| Teaching purpose | Aim and launch Bobo, bounce off coral rubber, light one seal and enter the Goal Well. |
| Expected time (`ASM`) | 2 minutes; first-try target 95% (`ASM`) |
| Psych Rationale | Competence (Research): one clean causal chain from aim to visible seal light; autonomy (Research): power and angle are freely chosen with no timer. |
| Data mapping | `data/levels/LVL-01-01.json`; music `MUS-003`; story before `STB-001`; story after `STB-002`; restoration `N/A` |

**Three-star check:** the canonical replay uses 2 shots, lights all 1 seals with no optional echoes in this level. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-01-02` — Two Beats (Tutorial Tutorial)

| Field | Content |
|---|---|
| Goal | One launch lights both pips of a two-hit rubber seal and a stone seal; a second launch collects the Memory Mote and enters the Goal Well. |
| Layout | A long rubber back wall with two seal pips, a slate stone bumper under the bounce line, an optional Memory Mote in a high alcove and a Goal Well behind the wall. |
| Layout note | S1 on the upper rubber wall, S2 on a slate bumper below the return line, MEM-01 in a side alcove, Goal Well right of the upper pad. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber wall; OBJ-003 Stone bumper; OBJ-006 Pulse Seal S1 (2 hits, rubber) and S2 (1 hit, stone); OBJ-014 Memory Mote MEM-01; OBJ-013 Goal Well. |
| Limits and stars | Par **2** shots; shot limit **5**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 4 shots; 3 stars = complete within 2 shots and collect MEM-01. |
| Canonical solution | Shot 1: aim 22 degrees, power 72%, bounce S1 then S2 then S1 again in one trajectory, settle on the upper pad. Shot 2: aim 150 degrees, power 65%, collect MEM-01 and enter the Goal Well. |
| Optional echoes | MEM-01 |
| Teaching purpose | One launch can hit several targets; light both pips of a two-hit seal. |
| Expected time (`ASM`) | 3 minutes; first-try target 90% (`ASM`) |
| Psych Rationale | Competence (Research): a multi-contact shot makes the 'one trajectory, many targets' promise tangible; curiosity (Limited): the optional mote invites a second route without pressure. |
| Data mapping | `data/levels/LVL-01-02.json`; music `MUS-003`; story before `N/A`; story after `STB-003`; restoration `RESTORE-01` |

**Three-star check:** the canonical replay uses 2 shots, lights all 2 seals and collects MEM-01. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-01-04` — Station Heart (Easy Story)

| Field | Content |
|---|---|
| Goal | Light membrane, stone, rubber and ice seals, turn the great rotor to extend the bridge, collect MEM-02 and enter the Goal Well. |
| Layout | The station heart chamber has a stretchy mint membrane rail on the left, a copper rotor gate above the central gap, a retracted spring bridge to the goal side and an ice rail on the far wall. |
| Layout note | Membrane rail left, stone ledge below, rotor R1 above central gap, bridge B1 between P_pad2 and P_pad3, MEM-02 tucked beside ice seal S4. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-004 Ice; OBJ-005 Membrane; OBJ-006 Pulse Seals S1 (2 hits, membrane), S2 (stone), S3 (rubber), S4 (ice); OBJ-011 Rotor Gate R1; OBJ-012 Spring Bridge B1; OBJ-014 Memory Mote MEM-02; OBJ-013 Goal Well. |
| Limits and stars | Par **4** shots; shot limit **7**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 6 shots; 3 stars = complete within 4 shots and collect MEM-02. |
| Canonical solution | Shot 1: aim 16 degrees, power 70%, hit the membrane seal S1, stone S2 and membrane S1 again. Shot 2: aim 75 degrees, power 60%, hit rotor R1 to extend bridge B1 and hit rubber S3. Shot 3: aim 160 degrees, power 65%, cross B1, collect MEM-02 and hit ice S4. Shot 4: aim 30 degrees, power 55%, enter the Goal Well. |
| Optional echoes | MEM-02 |
| Teaching purpose | Chain a membrane boost into a rotor hit, wake the station heart and collect a hidden Memory Mote. |
| Expected time (`ASM`) | 5 minutes; first-try target 72% (`ASM`) |
| Psych Rationale | Competence (Research) and relatedness (Research): the station visibly wakes in response to the player's chain; the optional mote rewards curiosity gently. |
| Data mapping | `data/levels/LVL-01-04.json`; music `MUS-003`; story before `STB-004`; story after `STB-005`; restoration `RESTORE-02` |

**Three-star check:** the canonical replay uses 4 shots, lights all 4 seals and collects MEM-02. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-02-01` — The Leap That Sleeps (Easy Standard)

| Field | Content |
|---|---|
| Goal | Hit the sleeping Mossback to capture its Launch Echo, light S1, carry the echo to the Echo Cradle on the canyon edge, replay the leap to light S2 and S3, then reach the Goal Well. |
| Layout | A canyon split with the sleeping giant Mossback on the left ledge, a coral rubber seal above it, an Echo Cradle at the edge, a stone seal on the far wall and a mint membrane seal beneath it. |
| Layout note | Mossback E_moss on a left ledge above P_start; S1 on coral rubber above it; P_edge and C_moss at the canyon rim; far wall holds S2 and S3; G on the far shelf. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-005 Membrane; OBJ-007 Echo Source E_moss (Launch vector 10,6); OBJ-009 Echo Cradle C_moss at P_edge; OBJ-006 Pulse Seals S1 (rubber), S2 (stone), S3 (membrane); OBJ-013 Goal Well. |
| Limits and stars | Par **3** shots; shot limit **6**; optional Memory Echoes **0**. 1 star = complete; 2 stars = complete within 5 shots; 3 stars = complete within 3 shots. |
| Canonical solution | Shot 1: aim 20 degrees, power 65%, hit Mossback E_moss to capture its Echo and light S1, settle at P_edge. Shot 2: at C_moss replay Echo E_moss; the stored leap crosses the canyon and hits S2 and S3, settle on P_far. Shot 3: aim 335 degrees, power 55%, enter the Goal Well. |
| Optional echoes | None |
| Teaching purpose | Capture the sleeping giant's last leap, carry it to the Echo Cradle and cross the canyon. |
| Expected time (`ASM`) | 4 minutes; first-try target 78% (`ASM`) |
| Psych Rationale | Curiosity (Limited) and competence (Research): discovering that a creature's past motion can become a reusable tool is the chapter's central 'aha'. |
| Data mapping | `data/levels/LVL-02-01.json`; music `MUS-004`; story before `STB-006`; story after `STB-007`; restoration `N/A` |

**Three-star check:** the canonical replay uses 3 shots, lights all 3 seals with no optional echoes in this level. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-02-04` — Wake the Canyon (Medium Story)

| Field | Content |
|---|---|
| Goal | Light membrane, stone, ice and rubber seals, capture a Launch Echo and a Mechanism Echo, replay the mechanism at the socket, replay the launch echo across the gap, collect MEM-05 and enter the Goal Well. |
| Layout | A wide canyon hall: membrane rail and stone seal on the left, broken rotor above the Echo Socket, a spring bridge to a vine ledge, an ice seal and hidden Mote beside the cradle, and a rubber seal on the far shelf. |
| Layout note | Membrane and stone rails left; E_moss and E_rotor near P_socket; K_rotor on P_socket; B1 to P_edge; S3 and MEM-05 on the vine ledge; C_moss at P_edge; S4 and G on the far shelf. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-004 Ice; OBJ-005 Membrane; OBJ-007 Echo Source E_moss (Launch 10,7); OBJ-008 Echo Source E_rotor (Mechanism); OBJ-009 Echo Cradle C_moss at P_edge; OBJ-010 Echo Socket K_rotor at P_socket; OBJ-012 Spring Bridge B1; OBJ-006 Pulse Seals S1 (2 hits, membrane), S2 (stone), S3 (ice), S4 (rubber); OBJ-014 Memory Mote MEM-05; OBJ-013 Goal Well. |
| Limits and stars | Par **5** shots; shot limit **8**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 7 shots; 3 stars = complete within 5 shots and collect MEM-05. |
| Canonical solution | Shot 1: aim 15 degrees, power 70%, capture E_moss, hit membrane S1 once and stone S2, settle at P_socket. Shot 2: aim 250 degrees, power 65%, capture E_rotor and hit S1 again, settle at P_socket. Replay E_rotor at K_rotor to extend B1. Shot 3: aim 80 degrees, power 60%, cross B1, hit ice S3 and collect MEM-05, settle at P_edge. Shot 4: replay E_moss from C_moss, hit rubber S4, settle on P_far. Shot 5: aim 350 degrees, power 55%, enter the Goal Well. |
| Optional echoes | MEM-05 |
| Teaching purpose | Use both echo kinds in one route, wake the canyon and collect its hidden Memory Mote. |
| Expected time (`ASM`) | 6 minutes; first-try target 56% (`ASM`) |
| Psych Rationale | Relatedness (Research): the canyon wakes as Pell watches, tying the player's growing mastery to a visible relationship; autonomy (Research): echo order is chosen by the player. |
| Data mapping | `data/levels/LVL-02-04.json`; music `MUS-004`; story before `STB-010`; story after `STB-011`; restoration `RESTORE-04` |

**Three-star check:** the canonical replay uses 5 shots, lights all 4 seals and collects MEM-05. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-03-02` — Two Into One (Hard Standard)

| Field | Content |
|---|---|
| Goal | Light a two-hit ice seal, capture two Launch Echoes, collect MEM-06, fuse them to hit membrane, stone and rubber seals, then enter the Goal Well. |
| Layout | A split-level switchyard with an ice rail above the start, two Launch Echo sources near the central cradle, a three-material seal bank on the far side and a hidden Mote beside the ice rail. |
| Layout note | Ice rail top-left holding S1; E_a and E_b flank P_cradle; MEM-06 near S1 return lane; S2, S3 and S4 lined across the far arc; G on exit. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-004 Ice; OBJ-005 Membrane; OBJ-007 Echo Sources E_a (13,3) and E_b (1,12); OBJ-009 Echo Cradle C_a at P_cradle; OBJ-006 Pulse Seals S1 (2 hits, ice), S2 (membrane), S3 (stone), S4 (rubber); OBJ-014 Memory Mote MEM-06; OBJ-013 Goal Well. |
| Limits and stars | Par **4** shots; shot limit **7**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 6 shots; 3 stars = complete within 4 shots and collect MEM-06. |
| Canonical solution | Shot 1: aim 10 degrees, power 75%, capture E_a and hit ice S1 once, settle at P_cradle. Shot 2: aim 300 degrees, power 70%, capture E_b, hit ice S1 again and collect MEM-06, settle at P_cradle. Shot 3: fuse E_a + E_b into compound vector (7,7.5); hit membrane S2, stone S3 and rubber S4, settle on P_far. Shot 4: aim 345 degrees, power 55%, enter the Goal Well. |
| Optional echoes | MEM-06 |
| Teaching purpose | Bank two strong Launch Echoes and spend them in one precise compound launch. |
| Expected time (`ASM`) | 6 minutes; first-try target 48% (`ASM`) |
| Psych Rationale | Competence (Research): a demanding but legible optimisation; the visible seal pips and echo tokens make success attributable to the player's plan. |
| Data mapping | `data/levels/LVL-03-02.json`; music `MUS-005`; story before `N/A`; story after `STB-015`; restoration `RESTORE-05` |

**Three-star check:** the canonical replay uses 4 shots, lights all 4 seals and collects MEM-06. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-03-04` — The Endless Rebound (Hard Story)

| Field | Content |
|---|---|
| Goal | Light membrane, stone, ice and rubber seals (two-hit membrane and stone), open the bridge with a Mechanism Echo, fuse a Launch Echo and an Impact Echo, collect MEM-08 and enter the Goal Well. |
| Layout | The governor chamber: a membrane rail and stone seal near the rotor socket, a spring bridge to a wide cradle arc, an ice seal and hidden Mote on the lower ring, and a rubber seal before the Goal Well. |
| Layout note | Rotor and membrane rail top-left; B1 spans to P_cradle; E_moss and E_spark flank the cradle; S2 below; S3 and MEM-08 on lower ring; S4 and G on top-right exit. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-004 Ice; OBJ-005 Membrane; OBJ-008 Echo Source E_rotor (Mechanism); OBJ-007 Echo Sources E_moss (Launch 11,6) and E_spark (Launch 5,8); OBJ-009 Echo Cradle C_moss at P_cradle; OBJ-010 Echo Socket K_rotor at P_socket; OBJ-012 Spring Bridge B1; OBJ-006 Pulse Seals S1 (2 hits, membrane), S2 (2 hits, stone), S3 (ice), S4 (rubber); OBJ-014 Memory Mote MEM-08; OBJ-013 Goal Well. |
| Limits and stars | Par **6** shots; shot limit **9**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 8 shots; 3 stars = complete within 6 shots and collect MEM-08. |
| Canonical solution | Shot 1: aim 15 degrees, power 70%, capture E_rotor and hit membrane S1 once, settle at P_socket. Replay E_rotor at K_rotor to extend B1. Shot 2: aim 45 degrees, power 65%, cross B1, capture E_moss and hit S1 again, settle at P_cradle. Shot 3: aim 280 degrees, power 65%, capture E_spark and hit stone S2 once, settle at P_cradle. Shot 4: fuse E_moss + E_spark into compound vector (8,7); hit S2 again and ice S3, settle on P_far. Shot 5: aim 20 degrees, power 60%, collect MEM-08 and hit rubber S4, settle at P_pad. Shot 6: aim 340 degrees, power 55%, enter the Goal Well. |
| Optional echoes | MEM-08 |
| Teaching purpose | Hold two different echo kinds, preserve the right Launch Echo for the compound and restore the governor ring. |
| Expected time (`ASM`) | 8 minutes; first-try target 36% (`ASM`) |
| Psych Rationale | Relatedness (Research) and competence (Research): the long chain is the chapter climax, and the memory mote lets the player reflect on Nim's choice without slowing the puzzle. |
| Data mapping | `data/levels/LVL-03-04.json`; music `MUS-005`; story before `STB-017`; story after `STB-018`; restoration `RESTORE-06` |

**Three-star check:** the canonical replay uses 6 shots, lights all 4 seals and collects MEM-08. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-04-02` — Ring of Comets (Hard Standard)

| Field | Content |
|---|---|
| Goal | Light a two-hit membrane seal and a two-hit ice seal in one compound shot, plus rubber and stone seals, collect MEM-10 and enter the Goal Well. |
| Layout | A circular dawn arc: membrane rail and Launch Echo A above the cradle, Launch Echo B on a high curve, a curved ice wall carrying a two-hit seal, rubber and stone seals on the far path, and the Goal Well under the blooming First Table rings. |
| Layout note | Membrane rail above P_cradle, E_a and E_b on either side, curved ice wall with S2 on far arc, S3 in the middle, S4 and MEM-10 on far lane, G under the rings. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-004 Ice; OBJ-005 Membrane; OBJ-007 Echo Sources E_a (12,5) and E_b (2,11); OBJ-009 Echo Cradle C_a at P_cradle; OBJ-006 Pulse Seals S1 (2 hits, membrane), S2 (2 hits, ice), S3 (rubber), S4 (stone); OBJ-014 Memory Mote MEM-10; OBJ-013 Goal Well. |
| Limits and stars | Par **5** shots; shot limit **8**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 7 shots; 3 stars = complete within 5 shots and collect MEM-10. |
| Canonical solution | Shot 1: aim 15 degrees, power 70%, capture E_a and hit membrane S1 once, settle at P_cradle. Shot 2: aim 285 degrees, power 65%, capture E_b and hit S1 again, settle at P_cradle. Shot 3: fuse E_a + E_b into compound vector (7,8); hit ice S2 once, rubber S3 and ice S2 again, settle on P_far. Shot 4: aim 20 degrees, power 60%, collect MEM-10 and hit stone S4, settle at P_pad. Shot 5: aim 340 degrees, power 55%, enter the Goal Well. |
| Optional echoes | MEM-10 |
| Teaching purpose | Chain two contacts on a curved ice wall inside a single compound launch. |
| Expected time (`ASM`) | 8 minutes; first-try target 34% (`ASM`) |
| Psych Rationale | Competence (Research): the compound shot's three contacts are a visible mastery peak; curiosity (Limited): the Mote rewards inspecting the far path. |
| Data mapping | `data/levels/LVL-04-02.json`; music `MUS-006`; story before `N/A`; story after `STB-021`; restoration `RESTORE-07` |

**Three-star check:** the canonical replay uses 5 shots, lights all 4 seals and collects MEM-10. `tools/verify_level_solutions.py` confirms this on every run.

### `LVL-04-04` — The Last Rebound (Expert Spectacle)

| Field | Content |
|---|---|
| Goal | Light two-hit membrane, stone and ice seals plus a rubber seal, open the bridge with a Mechanism Echo, fuse two Launch Echoes, collect MEM-12 and enter the Goal Well to trigger the final choice. |
| Layout | The First Table: all four materials in one colossal ring, a rotor and bridge at the entry, two Launch Echoes and a cradle on the inner ring, three two-hit seals around the arc, a rubber trigger seal and the Goal Well at the centre. |
| Layout note | Colossal ring: entry rotor and bridge at upper-left, cradle arc upper-centre, S1 membrane left, S2 stone centre, S3 ice right, S4 rubber before centre, MEM-12 beside S3, Goal Well at table centre. |
| Objects | OBJ-001 Bobo; OBJ-002 Rubber; OBJ-003 Stone; OBJ-004 Ice; OBJ-005 Membrane; OBJ-008 E_rotor (Mechanism); OBJ-007 E_moss (11,6) and E_spark (4,9); OBJ-009 C_moss at P_cradle; OBJ-010 K_rotor at P_socket; OBJ-012 B1; OBJ-006 S1 (2 hits, membrane), S2 (2 hits, stone), S3 (2 hits, ice), S4 (rubber); OBJ-014 MEM-12; OBJ-013 Goal Well. |
| Limits and stars | Par **6** shots; shot limit **9**; optional Memory Echoes **1**. 1 star = complete; 2 stars = complete within 8 shots; 3 stars = complete within 6 shots and collect MEM-12. |
| Canonical solution | Shot 1: aim 15 degrees, power 75%, capture E_rotor and hit membrane S1 once, settle at P_socket. Replay E_rotor at K_rotor to extend B1. Shot 2: aim 35 degrees, power 70%, cross B1, capture E_moss and hit S1 again, settle at P_cradle. Shot 3: aim 300 degrees, power 65%, capture E_spark and hit stone S2 once, settle at P_cradle. Shot 4: fuse E_moss + E_spark into compound vector (7.5,7.5); hit S2 again, ice S3 once and rubber S4, settle on P_far. Shot 5: aim 20 degrees, power 60%, collect MEM-12 and hit ice S3 again, settle at P_pad. Shot 6: aim 340 degrees, power 55%, enter the Goal Well; the final choice opens. |
| Optional echoes | MEM-12 |
| Teaching purpose | Use every mastered skill to wake the First Table, then choose how the Pulse will return. |
| Expected time (`ASM`) | 10 minutes; first-try target 28% (`ASM`) |
| Psych Rationale | Competence (Research), autonomy (Research) and relatedness (Research): the finale is a full vocabulary performance followed by a real choice shared with companions. |
| Data mapping | `data/levels/LVL-04-04.json`; music `MUS-010`; story before `STB-024`; story after `N/A`; restoration `RESTORE-08` |

**Three-star check:** the canonical replay uses 6 shots, lights all 4 seals and collects MEM-12. `tools/verify_level_solutions.py` confirms this on every run.

## 5. Content pipeline

1. **Author in Unity:** a Level Definition ScriptableObject holds nodes, surfaces, seals, sources, cradles, sockets, rotors, bridges, motes, goal, music, story references and camera bounds; the editor exports `bounce-level/1` JSON for validation and diffing.
2. **Schema and reference validator:** `tools/validate_package.py` checks IDs, fields, refs, optional echo totals, story/music/restoration references and forbidden placeholders.
3. **Canonical replay check:** `tools/verify_level_solutions.py` checks echo ring state, capture, replay, compound fuse, seal pips, bridges, goal precedence, par and three-star reachability.
4. **Physics replay check (planned at bootstrap):** a Unity PlayMode replay driver runs the canonical aim/power inputs through `SimCore2D` and records final state hash, seals and rest nodes; 100 repeated runs on two device classes must agree (REQ-034, TC-GP-020).
5. **Human play check:** designer plays without hints first, then with hints; QA confirms readability, no soft locks, and that the intended insight appears before frustration; playtest checks first-try success and time against the `ASM` targets.
6. **Rejection criteria:** unsolvable or non-reproducible; ambiguous aim or sealed-in solution; exceeds shot limit; hint mismatch; soft lock; duplicated idea with no new twist; unreadable surface or echo state; exceeding performance budget; first-try success below target for two playtest rounds without a design fix.
7. **Production rate (`ASM`):** 1.5 finished levels per designer-week including validator pass, physics replay and one human play check; one new mechanic prototype per two weeks before content scale.
8. **Versioning and rollback:** level IDs are stable; content schema version bumps require a migration; a bad level is rolled back by restoring its JSON and ScriptableObject from Git; save data stores completion by level ID and star count, never array index.

## 6. Post-launch content

N/A — no live-ops service, seasonal events, daily puzzles or paid content are in launch scope (premium one-time purchase, DEC-011). `release-legal.md` section 2 lists optional update backlogs only as business backlog, not as promised live-service content.

## 7. Acceptance criteria

- [x] Every level has an ID, tier, type, intended solution and star thresholds.
- [x] Every launch level passes the canonical event-level replay (`tools/verify_level_solutions.py`); full Unity physics replay is tracked as `TC-GP-020` and remains `HOLD — verification pending` until a build exists.
- [x] The Standard preset requires 5-10 full samples; 9 full samples are specified in section 4, covering Tutorial, Easy, Medium, Hard and Expert tiers plus Standard, Story, Tutorial and Spectacle types.
- [x] Every hint solution matches the same `canonicalSolution` data used by the replay verifier.
- [x] Difficulty curve shows ramps, relief levels and target first-try values marked `ASM`.
- [x] No level requires a paid hint or purchase; hints are free and unlimited in `mechanics.md`.
- [x] No Relax type exists at launch; if one is added later it must have no fail state before shipping.
- [x] Target durations are marked `ASM`; playtest validation is tracked in `test-notes.md`.
- [x] All 16 data files are checked for solvability, soft-lock rules and broken references by the package validator.
- [x] **Compliance note:** all level-content design requirements are satisfied at design level. Geometry replay and duration validation remain `HOLD — verification pending` until the Unity prototype and playtests exist.
