# Simulation and Systems — Bounce Billiards: The Last Rebound

Owner of the deterministic bounce simulation, entity state, units, update order, resource flows, tuning parameters (`PARAM-*`), validation scenarios (`VAL-SIM-*`) and simulation continuation. Controls and rules are owned by `mechanics.md`; Unity implementation and test hooks by `technical-plan.md`.

## 1. System boundary and intended fidelity

The simulation answers one player-facing question: **"If Bobo launches with this aim and power from this rest node, what exact sequence of collisions, seals, echoes, mechanisms and outcome follows?"**

**In scope:** Bobo as a 0.32 m circle; static straight, curved and bumper surfaces with four material profiles; slight downward Pulse Drift; one/two-hit Pulse Seals; Echo Sources, Echo Cradles, Echo Sockets, Rotor Gates and Spring Bridges; Goal Well; optional Memory Motes; rest-node tracking and recall.

**Out of scope:** continuous walking, direct mid-air steering, object stacking, destructible rigid-body debris, wind, friction-dependent rolling, multiple simultaneous Bobo bodies, networked or AI agents, enemies, combat, economy or procedural generation.

**Fidelity target:** exact, deterministic outcomes for the single-player puzzle. Presentation may smooth or animate between domain states but never feeds back into the domain. The domain uses one 2D plane at Z=0 with continuous swept circle collision so no realistic launch can tunnel through a surface. Realistic rotational spin is not simulated; Bobo's rotation is cosmetic only.

## 2. Entities, state variables and units

| Entity | State variables | Units / ranges | Origin | Invariants |
|---|---|---|---|---|
| Bobo | `position (x,y)`, `velocity (vx,vy)`, `state`, `shotIndex`, `flightTime`, `restTimer`, `touchingSurfaceId`, `lastPerchId` | Position m in level bounds `x[-30,120]`, `y[-25,45]`; velocity m/s, speed cap 16.0; time s; state enum | Level start node | Circle radius 0.32 m; one Bobo; never outside bounds at step end without recall; speed never exceeds 16.0 m/s. |
| Surface collider | `id`, `shape` (`segment` or `arc`), endpoints / centre + radius, `material`, `active` | Endpoints m; radius >= 0.10 m; material enum | Level data | Static during attempt; no overlaps with start/rest nodes; max 16 per level. |
| Pulse Seal | `id`, `hits`, `requiredHits` 1 or 2, `material`, `complete` | Counts 0..2; required true | Level data | Hits never exceed requiredHits; complete is monotonic within an attempt; never resets except Reset. |
| Echo Ring | `tokens[0..1]`, `length` 0..2 | Token: `{sourceId, kind}` where kind is `launch` or `mechanism` | Empty at level start | Length never exceeds 2; no duplicate sourceId; token order stable (capture appends at first free slot). |
| Echo Source | `id`, `kind`, `vector [vx,vy]` for launch, `state` (`dormant`/`drained`), `matchedCradleId` or `matchedSocketId` | Vector magnitude 4.0-16.0 m/s for launch; state enum | Level data | Captured at most once per attempt; once drained, never captures or provides a token again until Reset. |
| Echo Cradle | `id`, `matches` (sourceId or `any`), `nodeId` | Radius 0.65 m; node in level nodes | Level data | Launch Echo replay requires `cradle.matches == echo.sourceId` and `nodeId == currentRestNode`; compound requires any cradle at current node. |
| Echo Socket | `id`, `matches` (mechanism sourceId), `nodeId`, `opens` (bridgeId), `used` | Radius 0.65 m; used boolean | Level data | Mechanism replay requires `socket.matches == echo.sourceId`, Bobo at `socket.nodeId`, and `not used`; opens bridge once. |
| Rotor Gate | `id`, `angleIndex` 0..3, `opens` (bridgeId), `opened` boolean | Angle 90 degrees per step; contact threshold 5.0 m/s | Level data | Opens linked bridge at most once per attempt; angle increments +1 mod 4 per valid hit until bridge opened. |
| Spring Bridge | `id`, `extended` boolean | Initially closed unless `initiallyOpen=true` | Level data | Closed bridge blocks crossing; once extended during an attempt it stays extended until Reset. |
| Goal Well | `id = "G"`, radius 0.55 m, `latched` boolean | Radius m; latched boolean | Level data | Latches completion only when all required seals complete; once latched, never unlatches. |
| Memory Mote | `id` (`MEM-xx`), `collected` boolean | Pickup radius 0.36 m | Level data, at most 1 per level | Collected at most once per attempt; saved to Echo Log only when the level completes. |
| Level attempt | `shotsRemaining`, `shotsUsed`, `parShots`, `shotLimit`, `chainCount`, `status` | Integer shots; status `REST/AIM/FLIGHT/SETTLE/ECHO_OPEN/SOLVED/RETRY` | Start of attempt | Shots never negative; each launch decrements by exactly 1; mechanism replay decrements by 0. |

**Units:** metres (m), seconds (s), metres per second (m/s), acceleration m/s², angles degrees in data (0 degrees = +x right, 90 degrees = +y up), internal cosine/sine converted to radians. Echo vectors are stored as `[vx, vy]` m/s and displayed as angle + magnitude. No currency units exist.

## 3. Inputs, outputs, constraints and invariants

### Inputs

- `AimIntent(angleDeg 0-360, powerPct 20-100)` from `CTRL-01`/`CTRL-02`.
- `LaunchIntent` from `CTRL-03` (only in `AIM` or valid Echo replay action).
- `CancelAimIntent` from `CTRL-04`.
- `EchoIntent(action: open|close|select|drop|replayLaunch|replayMechanism|fuse)` from `CTRL-05`.
- `RecallIntent` from `CTRL-06` (hold 250 ms) and automatic void/timeout.
- `ResetIntent` / `RetryIntent` / `PauseIntent` from `CTRL-07`/`CTRL-08`.
- Level data (`bounce-level/1`): nodes, start node, surfaces, seals, sources, cradles, sockets, rotors, bridges, motes, goal, music, story IDs.

### Outputs (domain events to presentation)

`ShotStarted(shotIndex, angleDeg, powerPct, speed)`, `Contact(surfaceId, material, speed, point, normal)`, `SealLit(sealId, pips)`, `SealCompleted(sealId)`, `EchoCaptured(sourceId, kind, vector)`, `EchoCaptureSkippedFull(sourceId)`, `EchoReplayStarted(kind, vector)`, `CompoundLaunched(fuseIds, vector)`, `BridgeExtended(bridgeId)`, `RotorTurned(rotorId, angleIndex)`, `MoteCollected(moteId)`, `GoalReady()`, `LevelSolved(stars, shotsUsed, optionalCollected)`, `RecallStarted(reason)`, `Settled(nodeId)`, `AttemptFailed()`, `StateChanged(from, to)`.

Presentation consumes events to play `ANM-*`/`SFX-*`/VFX; it cannot mutate domain state.

### Pure physics equations (starting values, `ASM`)

Let `dt = 1/120 s`, `a_y = -2.0 m/s²`, launch speed `s = 4.0 + (powerPct - 20) / 80 * 10.0` m/s for `powerPct` in `[20, 100]`, initial velocity `(s*cos(angle), s*sin(angle))`. During flight:

1. `v_y ← v_y + a_y * dt`.
2. Move Bobo with swept circle collision against active surfaces; find earliest time of impact `t_hit` in `(0, dt]`.
3. At impact, let `n` be the unit surface normal pointing toward Bobo's incoming side, `v_n = dot(v, n)`, `v_t = v - v_n*n`. With `v_n < 0` into the surface:
   - `v_n' = -e * v_n` (normal speed after bounce, outward),
   - `v_t' = r_t * v_t` (tangential retention),
   - `v' = v_n'*n + v_t'`,
   - `speedAfter = min(|v'|, 16.0)`; if capped, scale `v'` to 16.0.
4. Contact effects are applied from pre-bounce speed `|v|` and incoming normal direction. After bounce, continue the remaining step.
5. If no impact, advance position by `v*dt` (with drift applied). After the step, check bounds, pickup radius, rest condition and goal latch.

| Material | `e` (normal restitution) | `r_t` (tangent retention) | Behaviour and contact effect | Source |
|---|---|---|---|---|
| Rubber | 0.95 | 0.98 | Lively predictable bounce; no boost; double-chevron pattern and icon. | `ASM-010`, `DEC-007` |
| Stone | 0.72 | 0.88 | Firmer, loses more energy; hexagon pattern and icon. | `ASM-010`, `DEC-007` |
| Ice | 0.90 | 0.998 | High tangent retention; sliding arcs; diamond-lattice pattern and icon. | `ASM-010`, `DEC-007` |
| Membrane | 1.02 | 0.96 | Small energy boost capped by global 16.0 m/s cap; wave pattern and icon. | `ASM-010`, `DEC-007` |

**Contact thresholds:** Pulse Seal hit requires `preBounceSpeed >= 4.0 m/s` and Bobo center within 0.42 m of the seal center on contact (seal counts one hit per pass); Echo Source capture requires `preBounceSpeed >= 4.0 m/s` and Bobo center within 0.55 m; Rotor hit requires `preBounceSpeed >= 5.0 m/s` and Bobo center within 0.60 m; Goal Well entry requires center within 0.55 m and all required seals complete; Mote pickup requires center within 0.36 m.

**Launch speed bounds:** 4.0 m/s <= normal launch speed <= 14.0 m/s; stored echo vectors 4.0 <= magnitude <= 16.0 m/s; global cap 16.0 m/s; compound `v_c = cap16(0.5*(v1+v2))`, allowed only if `|v_c| >= 4.0` and both tokens are launch echoes.

**Constraints:** no random numbers; no network; no wall-clock time in the domain; angle in `[0,360)`; power in `[20,100]`; `shotsRemaining >= 0`; `shotsUsed = initialShots - shotsRemaining`; each normal/echo/compound launch spends 1 shot only if `shotsRemaining > 0`; `mechanism replay` spends 0 shots; `currentRestNode` always a valid node; `flightTime <= 8.0 s` before recall; max 16 surfaces, 64 contacts per step and 6 contacts resolved within one step.

**Invariants to assert in tests and debug builds:**
- `0 <= echoRing.length <= 2`; no duplicate `sourceId`; every token source is `drained`.
- `0 <= seal.hits <= seal.requiredHits`; `seal.complete` iff hits == requiredHits.
- `goal.latched` implies all required seals complete; `SOLVED` implies `goal.latched`.
- `shotsRemaining + shotsUsed == initialShots` at all times outside Reset.
- `speed <= 16.0 + 1e-9` after every step.
- A closed bridge is never crossed; an open bridge stays open until Reset.
- `state == FLIGHT` implies `flightTime < 8.0 s` at start of step.

## 4. Time model, update order and determinism

**Time model:** real-time fixed-step simulation for flight, event-driven for player actions and overlays. Fixed tick 120 Hz (`dt = 1/120 s`), accumulator driven by `Time.unscaledDeltaTime` capped at 0.25 s per rendered frame; maximum 8 catch-up steps per frame; if the accumulator still exceeds `8*dt`, drop the excess (visual frame skipped, state deterministic with step count). Pause, focus loss, story, Hint, Echo Wheel, Retry card and Solved card freeze stepping.

**Update order per rendered frame:**

1. **Sample inputs** into intent buffer (Input System callbacks → `InputRouter`, no direct domain mutation).
2. **If in an overlay state** (`PAUSED`, `STORY`, `HINT`, `SOLVED`, `RETRY`) handle UI/overlay intents only; if `ECHO_OPEN`, handle Echo Wheel select/drop/replay/fuse/close intents.
3. **If `REST` or `AIM`:** apply aim/power; if Launch is valid, enter `FLIGHT`, set launch velocity, `shotIndex += 1`, `shotsRemaining -= 1`, `flightTime = 0`, `restTimer = 0`, `chainCount = 0`, clear per-shot contact set, emit `ShotStarted`. If Echo replay is requested, validate and apply section 5 first.
4. **Accumulate time** and run up to 8 fixed steps while `state == FLIGHT`:
   a. `flightTime += dt`; if `flightTime >= 8.0` or Bobo center outside bounds, emit `RecallStarted`, restore Bobo to `lastPerch`, enter `SETTLE` and end the shot.
   b. Apply drift to `v_y`.
   c. Resolve contacts in chronological order of time-of-impact, ties broken by ascending collider ID; up to 6 contacts per step. For each contact: compute normal/tangent response; apply material profile and speed cap; increment `chainCount`; apply contact effects (seal, echo source, rotor, goal, Mote); check Goal Well latch after all contacts in the step.
   d. After contacts, test rest: if Bobo is touching a solid surface and `|v| < 0.6 m/s`, increment `restTimer += dt`; else reset `restTimer = 0`. If `restTimer >= 0.30 s`, enter `SETTLE` and end the shot.
5. **After the step loop:** if `goal.latched`, latch `SOLVED`, compute stars and emit `LevelSolved`; else if Bobo is in `SETTLE`, resolve final state: if a valid rest node is within 0.35 m, set `lastPerchId` to it and `currentRestNode` to it; emit `Settled(nodeId)`; if `shotsRemaining == 0` enter `RETRY` and emit `AttemptFailed`, else enter `REST`.
6. **Presentation update** reads only emitted events and current read-only snapshot to drive animations, VFX, audio and HUD.
7. **Increment simulation tick** in domain; no frame-time or wall-clock value enters physics.

**Determinism:** all domain math uses `double` (`Vector2d`), no `UnityEngine.Random`, no dictionary iteration in outcome paths, colliders sorted by stable string ID at load, contacts sorted by `(toi, colliderOrdinal)`, echoes kept in slot order, no threading. The same inputs and level data always produce the same state hash: FNV-1a over tick, state, shots, Bobo position/velocity quantized to 1e-6, ring source IDs, seal hits, Motes, sources, rotors and bridges. Presentation interpolation never writes back.

**Cross-device tolerance:** Unity physics is not used for outcomes, so the only expected variation is floating-point math on different CPUs. Acceptance: 100 repeated runs of each representative canonical level on two hardware classes (low-end integrated and target desktop) must produce identical state hashes, shot counts, seal states and rest nodes, and Bobo/echo final positions within 0.01 m (`TC-GP-020`). Every run logs level ID, input sequence hash, state hash, final node and shot count for evidence.

## 5. Echo and compound rules as state transitions

- **Capture (on contact with Echo Source):** if `source.state == dormant` and `preBounceSpeed >= 4.0` and `ring.length < 2`, append `{sourceId, kind}` to first free slot, set `source.state = drained`, emit `EchoCaptured`; if ring length is 2, leave source dormant and emit `EchoCaptureSkippedFull` (presentation shows "Echo Ring full (2/2) — open Echo Wheel to drop one." once Bobo settles). If impact speed < 4.0, no event; source stays dormant.
- **Drop token (Echo Wheel, only at rest):** remove selected token from ring; source stays `drained`; emit `EchoDropped`. No shot cost.
- **Replay Launch Echo (Echo Wheel at rest):** requires token kind `launch`, a cradle with `matches == sourceId` and `nodeId == currentRestNode`, and `shotsRemaining > 0`. Consume token and 1 shot; set velocity to the source's stored vector (cap to 16.0 if needed), enter `FLIGHT`, emit `EchoReplayStarted` and `ShotStarted`. No normal aim/power used.
- **Replay Mechanism Echo (Echo Wheel at rest):** requires token kind `mechanism`, a socket with `matches == sourceId`, `nodeId == currentRestNode`, and `not socket.used`. Consume token; do not change shots; set `socket.used = true`; set linked bridge `extended = true` and rotor `opened = true`; emit `EchoReplayStarted`, `RotorTurned`, `BridgeExtended`. State stays `REST`.
- **Compound fuse + launch (Echo Wheel at rest):** select two distinct tokens in the ring; both must have kind `launch`; Bobo must be at a rest node that owns at least one cradle (any `matches`); compute `v_c = cap16(0.5*(v1+v2))`; if `|v_c| < 4.0`, action is disabled with reason "Too weak to fuse"; if `shotsRemaining == 0`, disabled with "Out of shots". On confirm, consume both tokens and 1 shot, launch with `v_c`, enter `FLIGHT`, emit `CompoundLaunched` and `ShotStarted`.

**No hidden agent logic:** there are no AI opponents, NPC agents or procedural decision systems in the simulation. Echo source/socket/cradle state is static data plus simple deterministic rules above.

## 6. Resource flows, bottlenecks and feedback loops

- **Shots (Pulse Charge):** finite stock `par + 3` per attempt; sources = initial stock + Reset; sinks = normal launch, Launch Echo replay, Compound Echo launch; mechanism replay and Echo Wheel open/close/drop cost 0. No way to gain extra shots inside a level; no purchase or ad refill exists. Bottleneck: spending shots on exploratory bounces; mitigated by par+3 buffer, free Reset and hints.
- **Echo Ring (two-slot buffer):** sources = capture of dormant Echo Sources; sinks = Launch replay, Compound fuse (2 at once), Mechanism replay, manual drop; Reset restores empty ring and dormant sources. If full, capture is skipped, never auto-replaced.
- **Bridge/rotor state (one-way latch per attempt):** source = Rotor hit >= 5.0 m/s or Mechanism replay at matching socket; sink = Reset. Bottleneck: reaching the rotor/socket with sufficient speed; hints highlight it.
- **Optional Motes:** source = passing through a mote; sink = none until Reset; saved permanently only when the level completes. They never convert to currency, power or extra shots.
- **Kinetic energy feedback loop:** membrane adds 2 percent normal speed per bounce, but global cap 16.0 m/s and max flight 8.0 s bound any loop; a trapped Bobo is recalled after 8.0 s and spends the shot. No runtime growth, inflation or soft lock exists.
- **No economy, ads, timers, daily flows, offline earnings or prestige loops exist.**

## 7. Player controls and observability

The player controls aim, power, launch, cancel, Echo Wheel actions, recall, pause, reset and UI navigation (`mechanics.md` section 2). Observable state includes: Bobo position/velocity visually; dotted aim arc and first impact marker (plus 3 segments when extended preview is held/toggled); shot pips and numeric shots remaining; seal medallions with 0/1/2 pips and check notch; Echo Ring 0/2-2/2 with token kind icons/patterns and compound-ready linked-ring glyph; Echo source spiral states; cradle/socket highlights and reason text; rotor angle and bridge state; Goal Well dormant/active; Mote idle/collected; objective row; post-shot toast and solved/retry cards.

Hidden state is limited to the exact numeric velocity, contact time-of-impact and internal ring order; all are inferable from visible motion and HUD. Debug overlay (`F3`) shows position, velocity, state, ring length, seals, motes, bridges, rotors and tick; it is stripped from release builds (technical-plan.md section 8).

## 8. Balancing parameters and calibration

| Parameter ID | Value (all `ASM` unless confirmed) | Meaning | Calibration method |
|---|---|---|---|
| `PARAM-01` | 0.32 m | Bobo collision radius | Prototype feel and collision readability; adjust only with DEC and re-run canonical replay. |
| `PARAM-02` | -2.0 m/s² | Downward Pulse Drift acceleration | Prototype aim-feel test across LVL-01-01 and LVL-02-01; 0 would be pure billiards, too high makes arcs hard to judge. |
| `PARAM-03` | Power 20-100% linear to 4.0-14.0 m/s; global cap 16.0 m/s | Launch mapping and speed ceiling | Prototype power-step test; validate 20% and 100% targets and fine aim. |
| `PARAM-04` | Rubber e 0.95, tangent 0.98 | Lively surface | `VAL-SIM-01` and material playtest recognition. |
| `PARAM-05` | Stone e 0.72, tangent 0.88 | Firm surface | `VAL-SIM-01` and material playtest recognition. |
| `PARAM-06` | Ice e 0.90, tangent 0.998 | Sliding surface | `VAL-SIM-01` and LVL-01-03 curve test. |
| `PARAM-07` | Membrane e 1.02, tangent 0.96 | Boost surface | `VAL-SIM-01`, LVL-01-04 and speed-cap test. |
| `PARAM-08` | 16.0 m/s | Hard speed cap | `VAL-SIM-05`; prevents runaway membrane loops. |
| `PARAM-09` | 4.0 m/s | Seal hit and Echo capture impact threshold | Boundary tests 3.99/4.00; tutorial clarity. |
| `PARAM-10` | 2 tokens | Echo Ring capacity | Playtest Chapter 2-3; if ring feels too tight, test 3 in a prototype variant and log DEC. |
| `PARAM-11` | Factor 0.5, min 4.0 m/s, cap 16.0 m/s | Compound Echo formula | `VAL-SIM-05` and LVL-03-01/03-02 playtest; formula visible in Echo Wheel. |
| `PARAM-12` | `shotLimit = par + 3` | Attempt buffer | Fail frequency in prototype and Round 2; target 80-90% of first-try players never reach Retry on Easy, under 40% on Expert (`ASM`). |
| `PARAM-13` | Stars: 2 at `<= par+2`, 3 at `<= par` + all optional; seal/rotor thresholds 4.0/5.0 m/s; goal radius 0.55 m | Scoring and contact thresholds | Boundary tests; playtest star-attainment distribution. |
| `PARAM-14` | Rest speed < 0.6 m/s for 0.30 s; max flight 8.0 s; recall radius bounds | Settle and recall | `VAL-SIM-02`; prototype checks for early rest or endless loops. |
| `PARAM-15` | Fixed 120 Hz; max 8 substeps/frame; contact tolerance 0.005 m; max 16 surfaces; max 6 contacts/step; VFX pool 200 | Stepping and performance bounds | Determinism 100-run test and profiling; `VAL-SIM-02`/`TC-GP-020`. |

Calibration sequence: prototype greybox → 5-player Round 1 → adjust only parameters whose failure signal appears in at least two participants or an automated validation → log DEC → rerun canonical replay and affected tests → Round 2 vertical slice. No parameter is silently changed in code only; every value is data-driven or centralized in `SimConstants`.

## 9. Save/load and simulation continuation

- **Saved:** completed levels with best stars, best shots, optional Echo IDs; `endingChosen`; `seenStoryBeats`; `restorationsSeen`; `tutorialFlags`; `assistChoice` QA flags; settings (audio, haptics, reduced motion, high contrast, colourblind mode, text scale, input preset, extended preview default); schema version. Full schema lives in `technical-plan.md` section 4.
- **Not saved:** mid-flight Bobo position/velocity, current ring tokens, current seal/rotor/bridge state, current Mote pickups within an incomplete attempt. Quitting or crashing during an attempt discards that attempt only (DEC-015); re-entering the level starts clean at its start node with full shots and restored sources/rotors/bridges. Completed progress, stars from earlier solves and Echo Log entries are already saved atomically and remain.
- **When saved:** after level completion (before solved card shows "Progress saved"), after settings change, after a story beat is marked seen, after ending confirmation, and on clean Pause/quit. Saves are debounced (at most 1 write per 0.5 s) and atomic (temp file then replace with backup; `technical-plan.md` section 4).
- **Resume:** app launch loads save, validates schema and checksum, recovers backup on corruption, rebuilds Map unlock state from completed levels. No simulation state is restored into an active attempt; nothing can desynchronize.
- **Offline/time:** no network, clock, timer or daily system reads wall-clock time; changing device clock has no effect on progress or simulation.

## 10. Validation scenarios

All scenarios are automated in EditMode tests and repeated in the PlayMode physics driver. Expected ranges are `ASM`; failure signals block the build.

| ID | Scenario | Inputs / setup | Expected range / result | Failure signal |
|---|---|---|---|---|
| `VAL-SIM-01` | Material normal bounce at 10.0 m/s | Fire Bobo normal to each flat material at zero drift during a single contact frame (measure immediate pre/post speed). | Rubber post 9.50±0.01 m/s; stone 7.20±0.01; ice 9.00±0.01; membrane 10.20±0.01; tangential speed unchanged at normal incidence. | Any post speed outside ±0.01, wrong material mapping, or speed cap missed. |
| `VAL-SIM-02` | Rest, flight limit and recall | (a) Touch flat surface at 0.59 m/s for 0.31 s; (b) touch at 0.61 m/s for 1.0 s; (c) float at 0.10 m/s with no contact; (d) fly > 8.0 s; (e) cross bounds. | (a) enters SETTLE at 0.30 s and REST; (b) never rests; (c) never rests, drifts down; (d) recall at 8.0 s; (e) recall immediately at boundary; each recall spends already-launched shot only once. | Early/late rest, no recall, shot consumed twice, or Bobo stuck outside bounds. |
| `VAL-SIM-03` | Echo state boundaries | 3.99 m/s and 4.00 m/s impacts on source; ring 0/1/2; drained source; wrong cradle; mechanism socket; capture while full; drop token. | 3.99 no capture; 4.00 capture; ring never >2; full skips with event and no auto-drop; drained never recaptures; wrong cradle rejected with reason; mechanism replay spends 0 shots and opens bridge once. | Any ring >2, duplicate token, auto-drop, wrong-cradle acceptance, or shot decrement on mechanism replay. |
| `VAL-SIM-04` | Goal precedence and stars | Par 3 (0 optional) and par 4 (1 optional) fixtures; goal with incomplete seals; goal on last shot; simulate shots 1..limit. | Incomplete goal locked; last-shot goal wins; par 3 stars: <=3 → 3, 4-5 → 2, 6 → 1; par 4 with optional: 4 + 1/1 → 3, 4 + 0/1 → 2, 5-6 + 1/1 → 2, 7 + 1/1 → 1. | Goal before seals accepted, Retry shown on last-shot win, star value off by one at any boundary. |
| `VAL-SIM-05` | Compound Echo formula and speed cap | Fixtures: `[12,2]+[2,10]`; `[16,0]+[16,0]`; `[16,0]+[0,16]`; `[-4,0]+[-4,0]`; `[4,0]+[0,4]`; Launch+Mechanism; two `[16,0]` launches. | Results `(7,6)` mag 9.2195; `(16,0)` mag 16.0; `(8,8)` mag 11.3137; `(-4,0)` mag 4.0 allowed; `(2,2)` mag 2.828 disabled as too weak; Launch+Mechanism rejected; no speed ever >16.0 after any bounce. | Formula deviation >0.01, weak pair allowed, non-launch fuse allowed, or speed >16.0+1e-9. |

Additional integration coverage: `TC-GP-001..020`, `TC-LVL-002..004`, and 100-run `TC-GP-020`.

## 11. Acceptance criteria

- [x] System boundary, entities, state and units are defined, with in-scope/out-of-scope lists and invariants.
- [x] Time model (120 Hz fixed step with event-driven actions) and update order are explicit; determinism requirements, contact ordering, state hash and cross-device tolerance are stated, linked to `mechanics.md` section 5.
- [x] Every input, output, constraint and invariant is recorded; presentation consumes events only.
- [x] Failure behaviour (rest, void recall, 8 s recall, out-of-shots, closed bridge, full ring, invalid replay/fuse, overflow cap) is specified; no agent logic exists and that is stated explicitly.
- [x] Tuning parameters `PARAM-01..PARAM-15` have starting values (`ASM`) and calibration plans; every value is centralized.
- [x] Save/load and continuation across interruption is defined: no mid-flight save, atomic progress save, clean attempt restart.
- [x] Validation scenarios `VAL-SIM-01..VAL-SIM-05` have expected ranges and failure signals; simulator counts are N/A because no economy or ads exist.
- [x] **Compliance note:** simulation design is complete and validated at design-event level by `tools/verify_level_solutions.py`. Numeric physics execution and 100-run determinism remain `HOLD — verification pending` until the Unity prototype exists (`TC-GP-020`, `TC-LVL-004`).
