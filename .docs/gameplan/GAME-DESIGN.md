# GAME-DESIGN — Bounce Billiards: The Last Rebound

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Bounce Billiards — The Last Rebound** |
| Slug | `bounce-billiards` |
| Repository | `https://github.com/WaterWheelSite/bounce-billiards` (private, branch `main`) |
| Output root | `C:\Work\Game-dev\bounce-billiards\.docs\gameplan\` |
| Preset | **Standard** (`ASM-001`, `DEC-001`) |
| Package version | 1.0.0 (Gates 1, 2, 3 and 5 complete at design level; Gates 4 and 6 honestly `HOLD`) |
| Date | 2026-12-24 |
| Mode | One-go — Checkpoints 1-3 completed without waiting for `"continue"` as explicitly authorized by the user |
| Source material | User brief "Bounce Billiards — The Last Rebound" (`FACT-USER`, 2026-12-24) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` (+ psychology strength Research / Limited / Heuristic) |
| Owning files | Each section file owns its rules and numbers; this document is the complete master snapshot rebuilt at handoff. If this snapshot and an owning file disagree, the owning file wins and the snapshot must be rebuilt. |
| Status line | **Design complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`.** |

**Build state:** No Unity project, build, automated Unity test run, moderated playtest, legal/trademark sign-off or official age rating exists in this session. Gates 1, 2, 3 and 5 pass at design level; Gates 4 and 6 are recorded with honest `HOLD` evidence status. The package is delivered under `bounce-billiards/.docs/gameplan/` and published to the private repository `WaterWheelSite/bounce-billiards`.

---

## 1. Executive summary

**Bounce Billiards — The Last Rebound** is a **2.5D story-driven puzzle adventure** (puzzle primary, narrative adventure influence). In the universe of Rebound, floating islands, gentle creatures and ancient machines move through a shared kinetic current called the Pulse. When the Pulse vanishes, Bobo — a small living comet — wakes in an abandoned Kinetic Station and discovers **Echo Bounce**: he can capture the last motion of a memory-bearing creature or machine, carry it in a two-slot Echo Ring, replay it at a matching cradle or socket, or fuse two Launch Echoes into a new trajectory. Across four chapters he reconnects the world, learns that Nim deliberately switched the network off to stop an infinite chain reaction, and helps decide how the Pulse should return.

- **Core action:** Aim and launch Bobo from rest; bounce off rubber, stone, ice and membrane surfaces; light one- and two-hit Pulse Seals; enter the Goal Well.
- **Core rule:** A shot is an aimed launch (power 20-100% mapped linearly to 4.0-14.0 m/s) followed by deterministic 120 Hz bounces under fixed material profiles and a slight downward Pulse Drift (-2.0 m/s²); Echo sources capture at impact >= 4.0 m/s into a two-slot ring; Launch Echoes replay at matching Echo Cradles for 1 shot + token, Mechanism Echoes replay at matching Echo Sockets for 0 shots + token, and two Launch Echoes fuse as `cap16(0.5*(v1+v2))` with minimum magnitude 4.0 m/s.
- **The one thing that must be fun:** the trajectory "aha" — planning a multi-bounce or echo-powered shot, watching Bobo carry it out with tactile feedback, and seeing multiple seals or a canyon respond.
- **Largest design risk:** Echo Bounce comprehension and inventory feel (RSK-002) plus aiming precision on gamepad/keyboard (RSK-001); mitigated by one idea per level, visible two-slot ring, explicit reasons in the Echo Wheel, three input schemes, free hints and extended preview.
- **Largest technical risk:** deterministic 2D physics and canonical-solution repeatability across devices/frame rates (RSK-003, RSK-004), alongside large 2.5D art volume (RSK-005); mitigated by custom `SimCore2D`, no Unity physics outcomes, 100-run replay proof and prompt-driven modular art batches.
- **Smallest prototype:** 3-level Unity greybox (`LVL-01-01`, `LVL-01-02`, `LVL-02-01`) with `SimCore2D`, three input schemes, Echo Ring/Echo Wheel, pause/reset/retry, one hint and debug readout; 5-player Gate 4 pass test (`test-notes.md` section 5).
- **Business model / platform (`ASM`):** premium one-time purchase, Windows PC (Steam) launch, keyboard+mouse and gamepad, English only, offline single-player; no ads, IAP, subscriptions, telemetry, notifications or live ops (`DEC-011`).
- **Scope:** 4 chapters x 4 handcrafted levels = **16 levels**, 9 fully specified samples, **12 optional Memory Echoes**, 2 unranked endings, 24 story beats + 2 epilogues, 17 screens, 122 base art assets (215 visual outputs), 169 animation sheets, 89 SFX outputs, 22 music stems, 12 store assets and 2 open-licence fonts.

---

## 2. Game Profile (owner: `profile.md`)

| Field | Value |
|---|---|
| Player fantasy | You are Bobo, a small living comet in a world where nothing travels in a straight line — and every collision leaves a memory you can catch, carry and bounce back into the world. |
| Player promise | "You cannot control where the world takes you, but you can decide what happens when you hit something." |
| Core action | Aim/launch Bobo, bounce off four materials, light seals, capture/replay/fuse echoes, reach Goal Well. |
| Core rule | Deterministic launch + material bounce + two-slot Echo Ring rules (full rules in `mechanics.md` and `simulation.md`). |
| Core loop | Read room → aim/power → launch → bounces/seals/echo capture → capture/replay/fuse → all seals lit → enter Goal Well → solved card + save → restoration/story or clean stop. |
| Win condition | All required seals complete, then Bobo center enters Goal Well radius 0.55 m; completion beats out-of-shots on the same tick. |
| Fail / recovery | At 0 shots and not complete, Retry card opens; free Retry/Reset restores attempt in under 1 s; no health, currency or permanent loss. |
| Session target | 25-40 min (2-4 levels plus story); level 2-10 min; first full pass 4-6 h (`ASM-014`). |
| Natural stopping point | After every solved card + "Progress saved" and after each chapter closing beat. |
| Audience | 10+ general/family; core 16-35 puzzle and story-adventure players; non-violent, calm stakes (`ASM-005`). |
| Needs served | Competence, curiosity, autonomy; also relatedness, calm, self-expression. Not targeted: competition, social comparison, status spending, FOMO, daily obligation (`profile.md`). |
| Experience Hypothesis | "For players who enjoy tactile puzzle adventures and warm story-rich worlds, Bounce Billiards delivers the fantasy of being a living comet whose collisions catch and return the memories of a sleeping world, through deterministic aim-launch-bounce physics with capture, replay and fusion of Echo Bounce, and succeeds if at least 4 of 5 target playtesters can explain Echo capture and replay after the prototype levels, cross the LVL-02-01 canyon unaided within 10 minutes, and answer yes to wanting to play the next chapter." |

**Classification axes:** puzzle primary + narrative adventure influence; level-session model; 4 chapters / 16 handcrafted levels; 2.5D side-view; pre-rendered 2.5D sprites on layered 2D sets; aim/launch/echo interaction; character-led linear narrative with one unranked two-way final choice; layered complexity; Windows PC keyboard+mouse and gamepad; premium one-time purchase; small team 5-7 people, 9-12 months (`ASM-015`).

---

## 3. Module Activation Report (owner: `module-activation.md`)

**Counts: 19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED.** Multiplayer/network is NOT APPLICABLE — single-player, no network module exists and no networking is designed.

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding & profile | ACTIVE | Core; falsifiable hypothesis and Game Profile. |
| Mechanics & interaction | ACTIVE | Controls, rules, state, objects, tutorial, hints, recovery, 10 mechanics. |
| UI & screens | ACTIVE | 17 screens/overlays, HUD, Echo Wheel, settings, choice, accessibility. |
| Player experience | ACTIVE | Always-loaded need/psychology lens. |
| Prototype & validation | ACTIVE | Gate 4/6 protocol and honest `HOLD` outcomes. |
| Reuse audit | ACTIVE | Workspace inspection; 19 candidates; sibling tooling reused by CONFIGURE/EXTEND. |
| Technical architecture | ACTIVE | Unity baseline, `SimCore2D`, save, budgets, CI, debug strip, implementation plan. |
| Art & asset pipeline | ACTIVE | 2.5D look, asset contract, register, prompt mapping. |
| QA & playtesting | ACTIVE | 75 test cases, coverage, matrix, two playtest rounds, smoke list. |
| Accessibility & localization | ACTIVE | Contrast, colourblind patterns, sound-off, reduced motion, text scale, keyboard, English keys. |
| Ethics | ACTIVE | Full `EQ-01..EQ-21` audit, 60 rows, 0 open FIX at design stage. |
| Game feel & reward | ACTIVE | 6-step colour combo and 18 reward rows. |
| Level & content design | ACTIVE | 16 levels, 9 samples, `bounce-level/1`, pipeline, canonical replay. |
| Narrative & world | ACTIVE | 4 cast, 24 beats, 8 restorations, 2 endings. |
| Progression & economy | ACTIVE (progression-only) | Chapter/level unlocks, 48 stars, 12 Echoes; no currency, shop or upgrades (DEC-016); simulator N/A. |
| Simulation & systems | ACTIVE | Deterministic 120 Hz bounce physics, echo/compound rules, `PARAM`/`VAL-SIM`. |
| AI & procedural systems | NOT APPLICABLE | All 16 levels handcrafted; no runtime AI, procedural generation, adaptive difficulty or opponent. |
| Animation & audio | ACTIVE | 169 ANMs, 71 SFX bases / 89 outputs, 13 music cues / 22 stems, 3 haptics. |
| Monetization & live ops | NOT APPLICABLE | Premium one-time purchase; no ads, IAP, subscriptions, events or live ops (DEC-011). |
| Retention | NOT APPLICABLE | Finite premium story adventure; no daily loop, streaks, events or notifications. |
| Analytics & privacy | NOT APPLICABLE | No telemetry, accounts or personal data at launch; privacy notice/data inventory live in `release-legal.md` section 5. |
| Release & legal | ACTIVE | Standard checklist, policy register, store plan, privacy, licences, production, 90-day plan. |
| Asset prompts | ACTIVE (mandatory) | 507 generated-output prompts + 2 source-only fonts; coverage PASS, zero missing. |

---

## 4. Narrative and world (owner: `narrative.md`)

- **Setting:** Rebound; four floating regions: `CHAP-01` Kinetic Station, `CHAP-02` Driftfall Canyon, `CHAP-03` The Switchyard, `CHAP-04` The First Table.
- **World rules:** the Pulse is shared kinetic current set by the First Table; objects and creatures remember their last motion; strong collisions capture Launch or Mechanism Echoes; Echo Ring holds two tokens; two Launch Echoes fuse as `cap16(0.5*(v1+v2))`; an ungoverned full flow creates the Endless Rebound, so Nim switched the network off; restoration is visible in eight milestones.
- **Cast (4):** `CH-01` **Bobo** — living comet; wants to set Rebound bouncing again, flaw: rushes to fix everything alone, change: learns to pause, listen and share the load. `CH-02` **Nim** — tinkerer and guide; wants everyone safe, flaw: confuses caution with control and switched off the Pulse alone, change: admits it and designs a bounded rhythm with Bobo. `CH-03` **Pell** — Springling child; wants to leap the canyon again, flaw: thinks one miss means forever, change: learns a missed bounce is information and leaps when the canyon wakes. `CH-04` **The Pulse Warden** — ancient guardian; wants safety, flaw: treats the old rule as sacred and keeps the key from everyone, change: asks Bobo and Nim what they choose and stays awake as living governor.
- **Structure:** 24 numbered skippable beats `STB-001..STB-024` (two short lines each, <=72 English characters per line) and two epilogues `EPI-001`, `EPI-002`.
- **Chapter arc:** Chapter 1 first bounce and mystery plant; Chapter 2 lost trajectories, Pell and Mossback; Chapter 3 midpoint reveal `STB-012` (Nim switched off the Pulse) and bounded-governor goal; Chapter 4 the First Table, Warden's question, final choice `STB-024`.
- **Mystery boxes:** every chapter question is planted, recalled and answered (`narrative.md` section 5).
- **Endings (`DEC-012`):** `ENDING-01` **The Open Pulse** (full flow; Warden stays awake as living governor) and `ENDING-02` **The Bounded Pulse** (shared sustainable rhythm; Last Rebound becomes a governor). Both available on first completion, unranked, replayable after confirm; optional echoes and stars never gate them.
- **Restoration milestones:** `RESTORE-01..08` visibly change station lamps, heart lamp, canyon bridge, sleeping grove, switchyard rails, governor ring, First Table rings and full dawn; chapter maps restore after `RESTORE-02/04/06/08`.
- **Tone guardrails:** warm, family-friendly, gentle stakes, no guilt/shame, Nim never villainised.

---

## 5. Core mechanics and interaction (owner: `mechanics.md`)

**Controls (`CTRL-01..13`):** aim direction (mouse pointer, keyboard arrows 1° / Shift fine, gamepad right stick / LB fine); power (mouse drag-back 96-480 px = 20-100%, keyboard Up/Down 5%, gamepad D-pad 5%); launch (LMB release / Space / A); cancel aim (RMB / Esc / B); Echo Wheel (Q or Tab or Y; select/drop/replay/fuse/close); recall hold C / View 250 ms; Pause Esc / Start; Reset hold R 400 ms; UI navigation; story advance/skip; hint H / hold LB; extended preview hold Alt / RT; settings controls. Keyboard/mouse and gamepad have parity; prompts switch to active device; feedback starts within 100 ms.

**State model:** `REST -> AIM -> FLIGHT -> SETTLE -> (SOLVED | RETRY | REST)`, plus `ECHO_OPEN` overlay and `PAUSED`/story overlays that freeze state. Goal completion always beats out-of-shots on the same tick. Exact transition table and edge cases are in `mechanics.md` section 3.

**Objects (`OBJ-001..016`):** Bobo; Rubber surface; Stone surface; Ice surface; Membrane surface; Pulse Seal (1/2 hits); Echo Source — Launch; Echo Source — Mechanism; Echo Cradle; Echo Socket; Rotor Gate; Spring Bridge; Goal Well; Memory Mote; Void boundary; Perch/launch pad. Physics profiles, counter-play, states, limits, psych rationale and ANM/SFX IDs are in `mechanics.md` section 4.

**Mechanics list (`MECH-001..010`):** Aimed Launch; Surface Bounce; Material Behaviour; Multi-Collision and Multi-Hit Seals; Echo Capture; Echo Replay; Compound Echo; Environmental Reactions; Optional Memory Echoes; Par, Stars and Mastery. Each has rules, introduced level, mastery arc, psych rationale (need, principle, evidence strength) and UX risk mitigation in `mechanics.md` section 9.

**Tutorial, hints and recovery:**
- Tutorial: 10 prompts across `LVL-01-01` to `LVL-03-01` (aim/launch, seal then Goal, multi-collision, rubber vs stone, ice, membrane+rotor, echo capture, echo replay, mechanism echo, compound echo); skippable and replayable from Settings; no timer, no ads, gentle wrong-input nudge.
- Hints: free unlimited 3 tiers from `canonicalSolution` — goal nudge, next action, exact ghost aim/power; never auto-applies; no purchase path. Undo is N/A (shots are committed); Reset/Retry are free. Auto-assist appears quietly once after 3 fails per level per session: first-shot guide or extended preview, plus No thanks; never nags or sells help.
- Failure: Retry card `SCR-RETRY-01` title "Out of Pulse", copy "No harm done — the station remembers your route.", exact stats, Retry primary, Hint and Map secondary; restart under 1 s; mid-flight quit discards only the attempt; completed progress and Echo Log stay.

---

## 6. Simulation and systems (owner: `simulation.md`)

- **Model:** custom deterministic 2D simulation (`SimCore2D`), double precision, fixed 120 Hz (`dt = 1/120 s`); max 8 catch-up steps/frame; no Unity Rigidbody/Physics2D outcomes; no randomness; contact order sorted by `(timeOfImpact, colliderId)`.
- **Units and core values:** metres, seconds, m/s, m/s²; Bobo radius 0.32 m; downward drift -2.0 m/s²; launch power 20-100% linear to 4.0-14.0 m/s; global speed cap 16.0 m/s; rest at <0.6 m/s for 0.30 s while touching; max flight 8.0 s then recall; bounds `x[-30,120]`, `y[-25,45]`.
- **Material profiles (`PARAM-04..07`):** rubber e 0.95 / tangent 0.98; stone 0.72 / 0.88; ice 0.90 / 0.998; membrane 1.02 / 0.96 with speed cap. Normal impact: `v_n' = -e*v_n`; tangent: `v_t' = r_t*v_t`; cap speed to 16.0.
- **Echo rules:** capture at impact >=4.0 m/s with ring length <2; source drains until Reset; Launch Echo replay requires matching cradle at current rest node, consumes token + 1 shot; Mechanism Echo replay requires matching socket at current node, consumes token + 0 shots and opens linked bridge once; Compound = `cap16(0.5*(v1+v2))` with min 4.0, consumes two launch tokens + 1 shot, available at any Echo Cradle. Full ring skips capture with message, never auto-drops.
- **Contact thresholds:** seal hit >=4.0 m/s within 0.42 m; source >=4.0 within 0.55 m; rotor >=5.0 within 0.60 m; Goal Well radius 0.55 m; Mote pickup radius 0.36 m; rest node radius 0.60 m.
- **Win/fail order:** integrate → resolve contacts in order → apply seal/mote/source/rotor/bridge → check Goal if all required seals complete → latch SOLVED (win beats fail) → after settle, if not complete and shots == 0 open Retry; else REST and update last perch.
- **Update order, invariants, flows:** full detail in `simulation.md` sections 2-6; finite shot stock (par+3) and 2-slot ring bound all loops; membrane boost is bounded by 16.0 m/s cap and 8.0 s flight limit; no economy/ads/timers/daily flows.
- **Tuning (`PARAM-01..15`):** all `ASM` until prototype/playtest; centralized in `SimConstants`/data; calibration plan in `simulation.md` section 8.
- **Validation (`VAL-SIM-01..05`):** material normal bounce speeds (9.50/7.20/9.00/10.20 at 10 m/s pre-drift), rest/flight/recall boundaries, echo ring/state boundaries, goal precedence & star boundaries, compound formula/cap/weak-pair fixtures; expected ranges and failure signals in `simulation.md` section 10.
- **Save continuation:** mid-flight state is not saved; completed progress, stars, Echo Log, story/restoration flags, endings and settings are saved atomically; re-entering restarts the attempt cleanly (DEC-015).

---

## 7. Progression and collection (owner: `economy.md`)

- **No currency, upgrades, shop, resource economy, prices or grind walls exist (`DEC-016`)**; progression/economy module is active in progression-only form and the economy simulator is N/A.
- **Progression:** 4 chapters x 4 levels unlocked linearly by completing predecessor levels; each level awards 1-3 stars; best stars saved with max; 48 possible stars; 12 optional Memory Echoes unlock 12 Echo Log vignettes; 2 endings available after `LVL-04-04`.
- **Player choices without currency:** which two echoes to hold; replay vs fuse vs drop; optional Mote detour vs par route; whether to chase 3 stars; final unranked ending; all attempt choices reset freely with no permanent penalty.
- **Unlock schedule (`UNLOCK-01..12`):** levels/chapters, final choice and endings, Echo Log Story/Endings tabs, Replay Tutorial, Extended Preview default, level replay, restorations, Echo Log vignettes — all zero-cost and included in the base purchase. Day 1 / Day 7 / Day 30 progression is described as calendar elapsed at an assumed pace, with no streak or obligation.
- **Completion and fairness:** all 16 levels, both endings, all 12 optional echoes and free hints are available without any further purchase within the purchased game; no IAP, DLC or paid gate exists (`ETH-005`).
- **Integrity:** idempotent set-based Echo unlocks, `max` star writes, no clock reads, no timers, atomic save with backup; no simulation is required or claimed.

---

## 8. Levels and content (owner: `levels.md`, data: `data/levels/*.json`)

- **Chapters and counts:** `CHAP-01` The First Bounce (Kinetic Station), `CHAP-02` The Lost Trajectories (Driftfall Canyon), `CHAP-03` The Endless Rebound (The Switchyard), `CHAP-04` The Final Shot (The First Table); 4 levels each = 16.
- **Types/tiers:** 2 Tutorial, 9 Standard, 4 Story, 1 Spectacle; tiers Tutorial 2, Easy 3, Medium 4, Hard 5, Expert 2. No Relax/Bonus/Daily/Endless types at launch. Relief levels (lower load, no new mechanic): `LVL-01-03`, `LVL-02-01`, `LVL-03-01`, `LVL-04-01`.
- **Idea cadence:** aim/rubber/flip → stone/multi-hit → ice → membrane/rotor → Echo capture/replay → two echoes → mechanism echo → mixed echoes → compound echo → compound pressure → mechanism+compound → full chain → mastery remix → three-contact compound → expert synthesis → finale + final choice.
- **Optional Memory Echoes:** exactly 12 `MEM-01..MEM-12` (one in `LVL-01-02`, `01-04`, `02-02`, `02-03`, `02-04`, `03-02`, `03-03`, `03-04`, `04-01`, `04-02`, `04-03`, `04-04`), each mapped to `AST-ECHO-001..012`; all reachable in one save.
- **Samples:** 9 full samples — `LVL-01-01`, `LVL-01-02`, `LVL-01-04`, `LVL-02-01`, `LVL-02-04`, `LVL-03-02`, `LVL-03-04`, `LVL-04-02`, `LVL-04-04` — covering Tutorial/Easy/Medium/Hard/Expert tiers and Tutorial/Standard/Story/Spectacle types.
- **Data format `bounce-level/1`:** 16 JSON files each carry schema, ID, chapter/index, title key/title, tier/type, par/shot limit, star rules, optional counts, music/story/restoration refs, nodes, seals, sources, cradles, sockets, rotors, bridges, motes, goal and `canonicalSolution`. Full field rules and validation in `levels.md` section 3.
- **Canonical replay:** `tools/verify_level_solutions.py` passes all 16 solutions at design-event level (par shots, every seal complete, every optional echo collected, ring capacity never exceeded, no shot after goal). Unity physics replay and geometry validation are planned (`TC-LVL-004`) and remain `HOLD`.
- **Pipeline:** Unity ScriptableObject authoring → JSON export → schema validator → canonical replay → Unity physics replay 100 runs → human play check → playtest → freeze; production rate 1.5 levels/designer-week (`ASM`); versioned by stable level IDs.

---

## 9. Reward map and game feel (owner: `reward-map.md`)

- **6-step colour combo:** step 1 spark `#FFD27A`/`#FFF0B8` (120 ms, C5, `AST-VFX-001`/`ANM-VFX-001-step1`) → step 2 skip `#FFB85C`/`#FFE0A0` (180 ms, D5) → step 3 chain `#FF9A55`/`#FFD08A` (240 ms, E5, `AST-VFX-003`) → step 4 echo bloom `#F27863`/`#FFC2A0` (320 ms, G5, `AST-VFX-004`) → step 5 payoff `#E85575`/`#FFF0C2` (900 ms burst, A5 + D major chord after 200 ms quiet dip, `AST-VFX-005`) → step 6 dawn/restoration `#FFD36A`/`#FFF8DC` (1400 ms halo, C6 + chord, `AST-VFX-006`).
- **18 reward rows `DM-001..DM-018`:** aim tick, first contact, seal pip, clean material bounce, two-hit complete, multi-seal chain, rotor/bridge, echo capture, echo replay, compound fuse/launch, level solved payoff (intensity 4), restoration milestone (5), optional Mote, Echo Log entry, ending epilogue (5), retry comfort, hint/tutorial, session closure. Exact triggers, expectations, timing, sound/haptic IDs, needs + evidence strength, reduced-motion versions and colour steps are in `reward-map.md` section 3.
- **Rules:** rewards come only from skill, discovery and completion; never from payment or chance. Intensity 4-6 never stacked back to back; `DM-011` finishes before `DM-012`, separated by story/card dismissal; no level-6 legacy weekly goal exists because the game is finite. No full-screen white flash; <=2 pulses per event; under 3 flashes/s; every step has a shape/icon/text backup; reduced motion replaces motion with static state and same audio.

---

## 10. Screens and UI (owner: `screens-and-ui.md`)

- **17 screens/overlays:** `SCR-SPLASH-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-LEVEL-INTRO-01`, `SCR-GAME-01`, `SCR-ECHO-01` (Echo Wheel), `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-SOLVED-01`, `SCR-RETRY-01`, `SCR-STORY-01`, `SCR-ECHO-LOG-01`, `SCR-SETTINGS-01`, `SCR-CREDITS-01`, `SCR-CHOICE-01`, `SCR-EPILOGUE-01`, `SCR-SYSTEM-01`.
- **N/A screens:** shop, purchase/restore, ad offer, daily reward/puzzle, rate prompt, parent gate, notification settings, language selector, consent screen — none exist because the game has no monetization, retention loop, notifications, data collection or purchases.
- **Flow/back:** top overlay closes first; gameplay Back opens Pause; modal focus trap with return focus; 300 ms navigation/confirm debounce; focus loss auto-pauses and mutes; quit confirmation explains attempt vs saved progress.
- **Design system:** reference 1920x1080 landscape; 16:9, 16:10 and 21:9; 64 px safe margin; 8 px spacing scale; 48x48 px targets (HUD icons 56x56); 2.5D elevations `ELEV-0..3` (bevel 0/6/8/12 px, border 3/4/5 px, shadow +4/+6 to +10/+14 at 30-40%); calm teal/cream/navy palette; verified contrast ratios (cream on navy 12.50:1, ink on cream 13.12:1, cream on primary teal 5.18:1, cream on secondary coral 4.97:1, ink on gold 10.90:1; full table in `screens-and-ui.md` section 5 and `accessibility-localization.md` section 2).
- **Typography:** Fredoka (display, SIL OFL 1.1 pending proof) + Atkinson Hyperlegible (body, SIL OFL 1.1 pending proof), fallbacks Trebuchet MS / Segoe UI / Arial; body 24/34 px, 150% → 36/51 px; minimum body 24 px at 1080p; no text baked into images except logo wordmark and input glyph sheet.
- **Core HUD:** shot pips + numeric shots/par, objective seals with pips/check, Echo Ring 0/2-2/2 with token icons/patterns, optional echo counter, aim/power readout, hint/pause icons, trajectory reticle with first impact marker (extended preview optional), toast/tooltips.
- **Components:** primary/secondary/icon buttons with full state sets (travel 8/6 px, <=2 px overshoot), toggle, slider, tab, card, modal/panel, toast, progress/star bar, Echo Ring HUD, token chip, node medallion, hint panel, Echo Wheel, story banner, solved card, retry card, reticle/aim arc, tutorial hand/highlight, tooltip, scroll list; exact sizes, states, ANM/SFX IDs and 2.5D build notes in `screens-and-ui.md` section 8.

---

## 11. Art direction and asset pipeline (owner: `art-assets.md`, data: `data/asset-register.csv`)

- **Dimensions/representation:** 2.5D = pre-rendered 2.5D-looking sprites on layered 2D sets; gameplay on one Z=0 2D plane; four background/foreground layers per chapter (far 0.15, mid 0.35, near 0.70, foreground 1.15); no runtime 3D meshes, rigs or LODs (`DEC-003`).
- **Adjectives / pillars:** buoyant, toy-like, sun-warmed, elastic, storybook; rounded toy shapes, motion leaves warm golden colour, cozy props inside cosmic scale, visible restoration, readability first. No gore, horror, gambling, casino imagery, suggestive content, real-world symbols or existing IP.
- **2.5D look system:** fixed top-left 45° key light; 4 px `#162538` ink outline (3 px on 64 px icons); 2-4 layers; 2-3 stop gradients; soft shadow +6/+8 px blur 14 at 38% `#0B1522` on panels and +4/+6 blur 8 at 30% on controls; bevel 8/6/12 px; 3/4 tilt on cards and characters; pressed buttons travel by bevel height; four elevation tokens `ELEV-0..3`; every prompt repeats the style anchor.
- **Chapters' visual progression:** Kinetic Station (teal/cream/amber) → Driftfall Canyon (turquoise/coral/moss) → The Switchyard (indigo/copper/mint) → The First Table (rose/gold/dawn); 8 restoration overlays wake lamps, heart lamp, bridge, grove, rails, governor ring, outer rings and full dawn.
- **Assets:** 122 base `AST-*` assets → 215 visual outputs; 12 store assets; 2 source-only fonts; 507 total generated prompts with zero missing; asset register has full contract fields for every asset and font; no `TEMP-ASSET` in final register or prompt pack; 8 prototype placeholders are tracked only in `test-notes.md` section 5.
- **Budgets and import:** UI atlas 4096x4096 8 px padding BC7 no mipmaps; gameplay/VFX atlases 2048; backgrounds 2560x1440 mipmaps on; texture memory <=420 MB; build <=1.8 GB (`ASM-018`); no prompt-less asset may ship; every font/package/asset in licence register.

---

## 12. Animation and audio (owner: `animation-audio.md`)

- **Animation totals:** 169 ANMs — characters 29 (Bobo 11, Nim 6, Pell 6, Warden 6), camera 3, background/foreground ambient loops 16 (4 chapters x 4 layers), world restorations 8, gameplay objects and mechanisms 22, VFX 14 (colour steps 1-6 + echo/mote/void/material), UI 72 (buttons, cards, modals, map, Echo Ring, Echo Wheel, HUD, hints, story, solved, retry, tutorial, transitions, choice, pause, settings). Every row has trigger, duration, easing, loop flag, interrupt, reduced-motion alternative, sound/haptic IDs, priority and sheet layout; every button has idle/hover/focus/pressed/released/disabled/success where applicable; keys travel 8 px primary / 6 px secondary.
- **2.5D animation rules:** light never flips; Bobo squash/stretch <=12%, UI <=4%, character bob/hop 2-6 px, cloth/limb stretch <=8%; shadows follow height; ambient loops under 12 px/s and pause behind overlays; foreground covers under 10% of edges.
- **Reduced motion and photosensitivity:** toggle removes shake, zoom, parallax, ambient particles, slow motion, card rise, button translate/bounce, confetti and restoration sweeps; replacements are instant/80-120 ms cross-fades with static outline/icon/text and same audio; no full-screen white flash; <=2 luminance pulses per event; under 3 flashes/s; colour steps 5 and 6 never overlap.
- **Audio direction:** warm toy-chamber storybook; marimba, celesta, harp, felt piano, soft strings, wooden flute-like reed, muted brass, small bells, gentle hand percussion; 66-88 BPM; no vocals with lyrics, no harsh alarms, no gambling sounds; character motifs `MOTIF-BOBO/NIM/PELL/WARDEN`.
- **SFX:** 71 bases / **89 output variants** (`SFX-UI-001..014`, `SFX-GP-001..024`, `SFX-CHAR-*` 22, `SFX-WORLD-001..008`, `SFX-WIN-001..003`); repeated pools use 2-3 variants with 2-4% pitch variation; every row has a sound-off visual/text substitute; no SFX is sole feedback.
- **Music:** 13 cues / **22 layer stems** (`MUS-001..013`); adaptive layers for chapters, tension (`MUS-008`), Nim confession (`MUS-009`), finale choice (`MUS-010`), epilogue and credits; transitions and ducking specified; 200 ms quiet dip before payoff; stems bar-aligned; loop metadata and crossfades listed.
- **Mix/loudness:** master -16 LUFS integrated, true peaks below -1 dBTP (`ASM`, verify on build); mixer groups Master/Music/SFX/UI/Characters; max 24 one-shot voices with priority stealing; audio focus loss pauses/mutes; haptics `HAP-001..003` optional, default OFF, never sole feedback.

---

## 13. Technical plan (owner: `technical-plan.md`, sequence: `implementation-plan.md`)

- **Baseline:** Unity 6 LTS (pin latest verified patch at bootstrap, OQ-005), URP 2D Renderer, IL2CPP x64, Windows 10 22H2 / Windows 11 64-bit, Input System, TextMeshPro, Addressables, Unity Test Framework, keyed JSON localization with custom `LocalizationService`, Git + Git LFS, GitHub Actions. Exact package versions recorded in `BUILD.md` and `packages-lock.json`.
- **Architecture:** `Game.Domain` → `Game.Application` → `Game.Infrastructure`/`Game.Content`/`Game.Presentation`; `Game.DebugTools` development-only; `Game.Tests` EditMode/PlayMode. Domain has no UnityEngine UI/scene/platform dependency and is fully unit-testable.
- **Scenes:** Boot, Menu, Map, Gameplay (additive chapter content via Addressables), Ending; `AppRoot` persists services and `UIManager`; chapter assets unloaded on Map return.
- **Systems (`SYS-001..018`):** Input Adapter, Game Flow, SimCore2D, Collision/Material Rules, Level Rules, Level Loader/Validator, Hint/Assist, Save, UI Manager, Camera/2.5D Layers, Audio/Haptics, Story/Restoration, Echo Ring, Settings/Accessibility, Localization, Performance/Diagnostics, Build/CI, Debug/QA Tools. Each has responsibilities, interface/events, failure/offline behaviour and test hooks (`technical-plan.md` section 3).
- **Save (`save_v1`):** LocalLow path; JSON with `schemaVersion`, checksum, completedLevels (bestStars/bestShots/optionalEchoes), optionalEchoes set, endingChosen, seenStoryBeats, restorationsSeen, tutorialFlags, assistChoice, settings, lastPlayedLevel; atomic temp → backup → replace; corruption recovery from backup; future-version read-only notice; migration chain with fixture tests; no clock reads, no network/cloud at launch.
- **Determinism:** custom fixed 120 Hz double-precision domain; no Unity physics outcomes; sorted contacts; state hash; 100-run two-device proof (`TC-GP-020`, REQ-034); replay logs hold no PII.
- **Performance budgets (`ASM-018`):** 60 FPS target, never below 30 on low-end integrated (Iris Xe 8 GB), target (GTX 1650/1660 16 GB) and high (RTX 3060 16 GB); draw calls <=120/150/180; working memory <=900 MB / 1.2 GB / 1.5 GB; texture memory <=380/420/420 MB; audio <=96/128/128 MB; build <=1.8 GB; cold start <=8/6/5 s; level load <=1.5/1.0/0.8 s; restart <=0.8/0.6/0.5 s; gameplay GC <=1 KB/frame average; 30-minute soak leak-free.
- **Build/CI/debug strip:** GitHub Actions package validation already present; planned Unity workflow compiles, runs EditMode/PlayMode, content validation, IL2CPP build, size scan, debug strip scan and artifact archive. `Game.DebugTools` cheats F1-F9 are development-only, excluded from release, release build scan fails on debug symbols, `CheatMenu`, `TEMP-ASSET` or secrets. Rollback is a Steam depot branch swap; no remote services or kill switches needed.
- **Implementation plan:** slices 0-9 from Unity bootstrap to post-launch 90 days, with first two-week daily sprint tasks, 18-system backlog, content pipeline and stop conditions in `implementation-plan.md`.

---

## 14. Accessibility and localization (owner: `accessibility-localization.md`)

- **Contrast:** normal text >=4.5:1, large/essential >=3:1; verified pairs include cream `#FFF8EC` on navy `#102033` 15.58:1, cream on `#17324A` 12.50:1, ink `#162538` on cream `#F6EBD8` 13.12:1, cream on primary teal `#0F766E` 5.18:1, cream on secondary coral `#B9472F` 4.97:1, ink on gold `#FFD36A` 10.90:1, focus ring `#7FD3FF` on card 7.96:1. `COL-ACCENT #D65A3A` is restricted to non-text accents/patterns (3.70:1 with cream).
- **Colourblind modes:** Off / Protanopia / Deuteranopia / Tritanopia plus always-on non-colour backups: rubber double chevrons, stone hexagon, ice diamond lattice, membrane wave + rivets; seal pips + check; Echo Ring filled/dashed slots + count; token icons/patterns/labels; map node lock/arc/beacon/check/star; check/cross/lock icons with text.
- **Sound-off and reduced motion:** whole game completable sound-off; every SFX has a visual/text substitute; Reduced Motion removes all shake/zoom/parallax/particles/slow motion/card rise/button travel/confetti/sweeps and uses static/outline/icon/text + same audio; every ANM row lists its exact replacement.
- **Text, keyboard, semantics:** 100/125/150% text without clipping or hidden actions; full keyboard-only flow including one complete level; gamepad parity; labelled controls and state announcements (Windows Narrator pass planned); 48x48 px targets at 1080p; high contrast mode thickens outlines to 6 px; no purchase/consent touch paths exist.
- **Photosensitivity:** under 3 flashes/s, at most two pulses per element event, no full-screen white flash, never strobes; frame-by-frame review planned (`TC-A11Y-006`).
- **Tutorial/pause/exit:** accessible tutorial variants, skip/replay, no timer; Pause/exit safe, focus loss auto-pauses, quit confirms what is discarded and keeps major progress.
- **Localization:** launch language **English (`en`)** only; string keys for all visible text (`ui.*`, `level.*.title`, `story.stb_*.l1/l2`, `char.*.name`, `choice.*`, `system.*`); no baked text except logo wordmark and input glyph sheet; Fredoka + Atkinson Hyperlegible with Latin Extended coverage and fallbacks, OFL proof pending; 30-40% expansion allowance tested with fake-long 140% locale; RTL not launched, containers direction-agnostic; number/plural formats keyed.

---

## 15. QA, playtesting and gate status (owner: `test-notes.md`)

- **75 test cases** covering UI/navigation, input parity, core launch/materials/multi-collision/echo capture-replay-fuse, goal/fail/star boundaries, tutorial/hints, story/endings/restorations, save integrity/migration/fault injection, accessibility (contrast, keyboard-only, sound-off, reduced motion, text/Narrator, photosensitivity, haptics), localization, audio/transitions/loudness, animation triggers/buttons/ambient, art review, performance/soak, platform/lifecycle, ethics/privacy, asset prompt coverage, release/CI and two playtest rounds.
- **Execution status:** design-package automated checks (canonical event replay, package validator, prompt coverage, ID/traceability checks) run in this repo and CI. All Unity, Windows, audio, animation, accessibility, performance and playtest tests are **`HOLD — verification pending`** because no build exists.
- **Prototype (Gate 4):** 3-level greybox described in `profile.md` and `test-notes.md` section 5; 5 target players; pass thresholds >=4/5 understand goal, >=4/5 want more, median enjoyment >=4/5, median fairness >=4/5, zero crashes/P0; plus >=4/5 explain echo rule and complete `LVL-02-01` unaided within 10 min. **Outcome: `HOLD — awaiting prototype test results`** (OQ-002, `TC-PT-001`); 8 `TEMP-ASSET-*` placeholders tracked in `test-notes.md` section 5 and not part of `asset-engine.md`.
- **Playtest protocol:** Round 1 prototype 5 players; Round 2 vertical slice 5-8 players including at least 2 accessibility or low-skill testers; consent, no personal data, 4 exploratory charters, device matrix (low-end integrated Windows 10, target GTX, high RTX; 6 resolutions/aspects), 12-case P0 smoke list.
- **Gate statuses:** Gate 1 PASS design; Gate 2 PASS; Gate 3 PASS design; Gate 4 **HOLD**; Gate 5 PASS design (traces + production plan); Gate 6 **HOLD — verification pending**.

---

## 16. Ethics audit (owner: `ethics-audit.md`)

- **Audit:** Standard full audit, 60 rows `ETH-001..ETH-060`, every `EQ-01..EQ-21` covered, all **PASS** at design stage, **0 open FIX**; runtime/build evidence and release-candidate re-audit remain `HOLD` (`TC-ETH-001`).
- **Product model:** premium one-time purchase; no ads, IAP, loot boxes, paid randomness, gambling imagery, timers, energy, streaks, notifications, accounts, external links, chat or data collection; all 16 levels, both endings, 12 optional echoes and free unlimited hints are included (`ETH-005`, `ETH-010..ETH-017`, `ETH-060`).
- **Needs and reward:** every mechanic has a need + principle + evidence strength; rewards come from skill/discovery/completion only; no intensity 4-6 stacking; near-miss/stat feedback is exact and skill-based; no guilt, shame or scolding in copy; Nim is humanised; both endings are dignified and unranked (`ETH-021..ETH-055`).
- **Accessibility and children:** colourblind patterns, sound-off, reduced motion, 150% text, keyboard-only, flash limits, haptics default OFF, high contrast; non-violent family-friendly 10+ art/copy; no personal data, no child-directed ads/purchases (`ETH-018`, `ETH-019`, `ETH-052`, `ETH-056..ETH-059`).
- **Thank You Test:** answered yes by design — fair personal "aha", warm story, voluntary mastery, clean stop, nothing sold; final confirmation pending real playtest evidence (`TC-PT-001`, OQ-002).

---

## 17. Release, legal and production (owner: `release-legal.md`, policy: `registers/policy-register.md`)

- **Policy register:** 12 rows `POL-001..POL-012` (Steam store assets, screenshots/trailer, builds/depots, pricing/refunds, ESRB/IARC, PEGI, Steam privacy, Windows lifecycle, Steam Input, GDPR/CCPA notice, OFL fonts, content survey/AI disclosure), each with source URL, date checked 2026-12-24, conservative value, owner and next review 2027-03-24; re-verify in Steamworks before submission.
- **Production plan:** MVP = 16 levels, 2 endings, 12 echoes, full art/audio/accessibility/save systems, Windows Steam build, store/legal assets; cut list defers localization beyond English, achievements/cards/cloud, Steam Deck verification, voice acting, bonus modes, DLC and physical goods. 15 risks `RSK-001..015`, 12 OQs `OQ-001..012`, 18 decisions `DEC-001..018`, 24 assumptions `ASM-001..024`.
- **Milestones (`ASM`):** M0 design baseline 1 week; M1 prototype 3 weeks; M2 vertical slice 6 weeks; M3 content production 16 weeks; M4 beta/playtest 4 weeks; M5 closed beta 3 weeks; M5b contingency/rating/store buffer up to 6 weeks; M6 launch 2 weeks; M7 post-launch 90 days. Nominal launch about 35 weeks plus buffer (~41 weeks, ~9.5 months); full window about 12 months including 90-day plan (`ASM-015`).
- **Roles/budget:** product owner, producer, game designer, Unity engineer, art/UI lead, audio lead, QA lead, legal/privacy reviewer; about 260 person-weeks `ASM`; art/audio/legal quotes pending; Steam fee and Unity seat terms to verify; no paid acquisition committed.
- **Store/launch assets:** `AST-ICON-001` + `STORE-001..012` audited in section 3 of release-legal; Steam checklist, short/long copy, feature bullets, What's New template, tags, differentiation, 5-screenshot plan and 20-25 s trailer storyboard (hook first 3 s; real gameplay only; honest "Wishlist" / "Out now" wording).
- **Soft launch:** 3-week Steam beta branch for 20-50 players, opt-in survey (no in-game telemetry), crash-free >=99%, tutorial completion >=85%, enjoyment/fairness >=4/5; Proceed/Tune/Fix/Stop gates; launch checklist; 90-day plan with hotfixes, evidence-based tuning, optional Updates 1-3 and rollback via previous Steam build.
- **Legal/privacy:** no personal data collected; data inventory covers local save, dev logs and Steam client processing only; privacy notice outline, children's rules (no data/ads/purchases), no ads/IAP disclosures, licence register `LIC-001..LIC-012` with proofs pending where applicable, IP/trademark/similarity search pending `OQ-003`, EULA/FAQ/support/incident process outlined. **Legal, trademark, rating, policy re-verify and store submission are `HOLD — verification pending`; no legal sign-off is claimed.**

---

## 18. Implementation plan summary (owner: `implementation-plan.md`)

- **Approach:** domain-first proof → 3-level greybox Gate 4 → shell/save/accessibility → final-look vertical slice → remaining 10 levels and full art/audio → beta/hardening → closed beta → launch (+buffer) → 90-day post-launch.
- **Slices 0-9:** S0 Unity baseline/bootstrap; S1 `Game.Domain` + `VAL-SIM-01..05` + 100-run hash + replay harness; S2 greybox `LVL-01-01`, `01-02`, `02-01` + Gate 4; S3 save, settings/accessibility, all 17 screen shells; S4 final-look Chapter 1 + `LVL-02-02/03` + Round 2 playtest; S5 remaining 10 levels, all assets/audio/story/endings/store art; S6 full QA/accessibility/performance/soak/ethics/strip; S7 closed beta; S8 launch prep and launch; S9 90-day post-launch.
- **First two-week sprint:** M0 confirmations → Unity project/pins → asmdef/Boot scene/key scaffold → material profiles + swept collision + EchoRing/LevelRules → canonical replay harness → greybox scene → three input schemes + HUD/Echo Wheel/hint → QA smoke → recruit/run 5-player Gate 4 → PASS/REVISE decision.
- **Engineering backlog:** all 18 systems with first slice, key components, required tests and notes; content loop with asset batch order (dry-run Bobo/rubber/button/seal, then token batches), `LVL-01-04` as first full production level, chapter audio batches, story only at level boundaries, weekly content review, zero `TEMP-ASSET` by content freeze.
- **Stop conditions:** domain proof fails → fix domain before UI; Gate 4 fails → fix/retest, no content scale; vertical slice fails → fix onboarding/geometry/perf; content freeze misses → cut optional backlog only, never accessibility/save/core tutorial; any open P0/P1 at RC → hold release.

---

## 19. Reuse audit summary (owner: `reuse-register.csv`)

- **Inspected:** workspace root (Laser Escape package preserved) and sibling folders (balance-beam, conveyor-jam, crate-master, domino-jam, domino-jam-tools, ice-slide-challenge, newtons-cradle, number-shift, number-shift-tools, pipe-rescue): only Python spec/build/validate scripts and docs exist; **no Unity project, C# source, prefab, image, audio or font file was found**.
- **19 candidates:** `CMP-001..018` plus `ART-001` visual/audio asset library. Decisions: 3 `EXTEND` (`CMP-005` CanonicalSolutionPlayer/HintProvider, `CMP-015` PackageValidator, `CMP-016` LevelReplayVerifier), 1 `CONFIGURE` (`CMP-014` AssetPipeline/PromptPack), and 15 `NEW` (`CMP-001..004`, `CMP-006..013`, `CMP-017`, `CMP-018`, `ART-001`). Every NEW/REBUILD row states why reuse failed; no component or asset is claimed to exist without evidence.

---

## 20. Registers snapshot

| Register | Count | Notes |
|---|---|---|
| Requirements (`REQ-001..REQ-035`) | 35 | 17 P0, 18 P1; all traced; `Specified — verification pending`. |
| Assumptions (`ASM-001..ASM-024`) | 24 | Standard preset, platform, premium model, English, audience, inputs, scope, physics constants, physics profiles, Echo rules, scope/team, art pipeline, budgets, fonts, rating, repo. All open until confirmed/measured. |
| Decisions (`DEC-001..DEC-018`) | 18 | Preset, separate repo, 2.5D sprites, custom simulation, inputs, Echo rules, materials, compound formula, scoring, scope, premium model, endings, physics constants, reuse, save, no currency, 9 samples, reproducible tooling. |
| Open questions (`OQ-001..OQ-012`) | 12 | Core assumptions, prototype result, trademark, age rating, Unity pin, team/budget, font proof, haptics backend, Steam Deck, localization, Steam Cloud/achievements, screen-reader/legal scope. |
| Risks (`RSK-001..RSK-015`) | 15 | Aim feel, echo comprehension, canonical-vs-physics mismatch, determinism, art volume, asset consistency/licence, save corruption, accessibility, scope, Unity baseline, policy/rating/IP, low-end performance, audio scope, QA harness, premium discoverability. |
| Policy (`POL-001..POL-012`) | 12 | All with source URL, date checked 2026-12-24, conservative value, owner and review 2027-03-24. |
| Ethics (`ETH-001..ETH-060`) | 60 | All PASS at design stage, 0 open FIX; all EQ-01..EQ-21 covered; runtime re-audit HOLD. |
| Test cases (`TC-*`) | 75 | 30 P0, 41 P1, 4 P2; 32 automated, 36 manual, 7 both; all mapped; execution HOLD for build-dependent tests. |
| Traceability | 35 requirements, 104 links | Every requirement and every test linked; verified by package validator. |
| Rewards (`DM-001..DM-018`) | 18 | Complete with timing, need/evidence, reduced motion, colour step. |
| Screens (`SCR-*`) | 17 | Complete specs; N/A screens listed. |
| Levels (`LVL-01-01..LVL-04-04`) | 16 | 9 samples, 12 optional Memory Echoes, 8 restorations; 16 JSON files pass event replay. |
| Story (`STB-001..STB-024`, `EPI-001..EPI-002`) | 24 + 2 | All skippable, two lines <=72 chars, two unranked endings. |
| Assets and prompts | 122 base AST, 215 visual, 169 ANM, 89 SFX, 22 music stems, 12 store, 2 fonts | 507 generated prompts + 2 source-only fonts; coverage PASS, missing 0. |
| Reuse candidates | 19 | 18 CMP + ART-001; evidence-backed decisions. |

---

## 21. Traceability summary

- `registers/traceability.csv` links **35/35 requirements** to design IDs, systems (`SYS-*`), components (`CMP-*`), assets/data and **75/75 test IDs**, with 104 links. Standard preset requires core requirements traced; every requirement is traced and every test is referenced.
- Automated verification (`tools/validate_package.py`) checks that every requirement has a trace row, every test ID exists in `test-notes.md`, every requirement is in `registers/requirements.md`, every asset/animation/audio/store/prompt ID resolves, and every ID used in package docs resolves in `registers/id-registry.md`.
- `tools/verify_level_solutions.py` independently validates all 16 canonical level plans (echo ring, capture, replay, compound vector, seals, bridges, motes, goal, par).

---

## 22. Final self-check

- [x] Output root defaulted to `bounce-billiards/.docs/gameplan/` (new repository; existing Laser Escape package in workspace root was not overwritten) and recorded in `PROGRESS.md`; no save-location question was asked because the skill forbids overwriting another game's package and the user authorized proceeding in one go.
- [x] Gates completed in at most three checkpoints for one-go mode: Checkpoint 1 Profile, Checkpoint 2 Design, Checkpoint 3 Prototype result/HOLD and handoff; Gate 4 and Gate 6 are honestly `HOLD` with no `"continue"` waits.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; no blank or planned item remains.
- [x] Every active module has its owning file; inactive modules (`AI/procedural`, `Monetization/live ops`, `Retention`, `Analytics/privacy`) have `N/A — reason` and no empty placeholder file exists.
- [x] All registers are current; traceability covers 35/35 requirements and 75/75 tests; Ethics Audit has 60 PASS rows and 0 open FIX at design stage.
- [x] `asset-engine.md` exists with 507 generated prompts + 2 source-only fonts, zero missing; `data/asset-register.csv` has 124 rows; no `TEMP-ASSET` remains in final assets.
- [x] 16 canonical level solutions pass event-level replay; 16 JSON files validate; 9 samples, 12 Echoes, 24 beats, 2 endings, 17 screens and 18 rewards exist.
- [x] Technical, accessibility, release/legal and implementation plans are present with explicit `HOLD` items for build, playtest, performance, accessibility, legal/trademark, rating, policy re-verification and production approvals.
- [x] Reuse audit inspected real workspace evidence; no runtime component or asset is claimed to exist without evidence; sibling tooling reuse is CONFIGURE/EXTEND only.
- [x] No guaranteed retention, revenue, addiction or playtest PASS is claimed; no fabricated test result, legal sign-off, rating or performance measurement is presented as evidence.

**Final status:** Design package complete at Standard-preset design level. **Prototype result: `HOLD — awaiting prototype test results` (OQ-002). Release readiness: `HOLD — verification pending`.** Next actions are listed in `PROGRESS.md`.
