# Game Profile — Bounce Billiards: The Last Rebound

Profile version: 1.0 · Status: in design (Gate 1 pass at design level) · Date: 2026-12-24 · Preset: **Standard** (`ASM-001`, `DEC-001`)

## Identity

- **Working title:** Bounce Billiards — The Last Rebound
- **Slug / repository:** `bounce-billiards` · `https://github.com/WaterWheelSite/bounce-billiards`
- **One-line concept:** A 2.5D story-driven puzzle adventure where Bobo, a small living comet, reconnects a frozen floating world by aiming, bouncing, capturing and replaying the last motions of the things he hits.
- **Source material:** User brief "Bounce Billiards — The Last Rebound" (`FACT-USER`, 2026-12-24). The brief's four chapters, Echo Bounce twist, material list and core identity are preserved; numeric rules are design `ASM` starting values.
- **Output root:** `C:\Work\Game-dev\bounce-billiards\.docs\gameplan\`
- **Package version:** 1.0.0 (Gates 1, 2, 3 and 5 complete at design level; Gate 4 and Gate 6 honestly `HOLD`).

## Experience

- **Player fantasy:** You are Bobo, a small living comet in a world where nothing travels in a straight line — and every collision leaves a memory you can catch, carry and bounce back into the world.
- **Player promise:** "You cannot control where the world takes you, but you can decide what happens when you hit something." Plan a launch, read the surfaces, chain collisions and turn remembered motion into the key that wakes a sleeping world.
- **Core action:** Aim and launch Bobo from rest; bounce off rubber, stone, ice and membrane surfaces; hit Pulse Seals; capture Launch or Mechanism Echoes; replay them at matching cradles and sockets; fuse two Launch Echoes into a new trajectory.
- **Core rule:** A shot is an aimed launch (4.0-14.0 m/s) followed by deterministic bounces under fixed material profiles and a slight downward drift. A level is complete when every required seal is lit and Bobo enters the Goal Well. Echoes are stored in a two-slot ring; a Launch Echo replays from its matching Echo Cradle, a Mechanism Echo replays from its matching Echo Socket, and two Launch Echoes fuse as `cap16(0.5*(v1+v2))`.
- **Core loop:** Read the room → choose launch position, angle and power → launch → watch collisions, seal pips and echo opportunities → capture, replay or fuse an echo → light all seals → enter the Goal Well → see the solved card and, at chapter milestones, watch the world restore → next decision or clean stop.
- **Win condition:** All required seals are complete, then Bobo's center enters the Goal Well radius (0.55 m) on any shot, including the last available shot; completion beats out-of-shots on the same tick.
- **Fail / recovery condition:** No health or death. When `shotsRemaining == 0` and Bobo is at rest (or recalled) without completing the Goal Well, the Retry card opens; Retry/Reset restores the level attempt in under 1 second and never removes completed progress, stars already earned on other levels, Echo Log entries or story flags. Out-of-bounds or an 8.0 s flight triggers a lossless recall to the last perch and spends the shot.
- **Session length (target):** 25-40 minutes per session = 2-4 levels plus story and restoration; level 2-10 minutes; first full playthrough 4-6 hours (`ASM-014`, to validate in playtest).
- **Intended emotional / cognitive experience:** playful curiosity, tactile satisfaction at a clean bounce, the "aha" of turning a remembered motion into a route, gentle relatedness with Nim, Pell and the Warden, and calm pride at restoring a visible place.
- **Natural stopping point:** After every level's solved card and "Progress saved" toast, and after each chapter's closing story beat and restoration. No timers, daily pressure, energy or streak keeps the player in the session.

## Player Needs Profile

- **Primary player types:** mastery seeker (puzzle planner) + explorer (story-rich world).
- **Secondary types:** relaxer (calm, no timer, free hints) + collector (optional Memory Echoes and Echo Log).
- **Top three needs served:** competence (planning a multi-bounce sequence and seeing it work), curiosity (what did this place and these creatures used to do?), autonomy (where, when and how to launch; which echo to spend or fuse; how to answer the final choice).
- **Additional needs served:** relatedness (Bobo, Nim, Pell and the Warden; the world visibly responds), calm (no fail violence, no timer), self-expression (many valid routes; par and optional echoes are voluntary mastery).
- **Needs intentionally not targeted:** competition, social comparison, status spending, FOMO, daily obligation, gambling-style luck, pay-to-progress.
- **Why this player chooses the game:** it turns collision physics into a readable, expressive language for exploration and restoration, with a warm short-story arc and no pressure mechanics.
- **Thank You Test sentence:** "I'm glad I played: I solved a fair bouncing puzzle in my own way, understood why a giant's old leap mattered, and stopped at a warm, clear ending without being sold anything or made to feel behind."

## Classification (independent axes)

| Axis | Value |
|---|---|
| Experience / genre | Puzzle (primary), narrative adventure (secondary), physics/arcade feel influence |
| Session model | Level session (level 2-10 min; session 25-40 min) |
| Content structure | 4 chapters x 4 handcrafted levels = 16 levels, linear chapter unlock, optional collectibles, 2 endings |
| Dimension | 2.5D — 2D gameplay plane with pre-rendered 2.5D-looking sprites and layered environments (DEC-003) |
| Camera | Side view, orthographic, slight aim/intro push, four-layer parallax, no free camera |
| Art style and representation | Stylised storybook toy aesthetic; pre-rendered rendered sprites on layered 2D sets with faux 3D depth |
| Interaction | Aim, drag-back launch, release, bounce; echo selection/replay/fuse via Echo Wheel; keyboard, mouse and gamepad |
| Narrative | Character-led linear story with environmental restoration and one unranked two-way final choice |
| Complexity | Layered — one launch verb grows into four materials, multi-hit seals, two echo kinds, fusion and 8 environmental milestones |
| Platform and input | Windows PC (Steam) 64-bit; keyboard+mouse and gamepad (`ASM-002`, `ASM-006`) |
| Business model | Premium one-time purchase; no ads, IAP, subscriptions, telemetry or live ops (`ASM-003`, `DEC-011`) |
| Production scale | Small team 5-7 people, 9-12 months (`ASM-015`) |
| Preset | **Standard** (`ASM-001`, `DEC-001`) |

## Audience and constraints

- **Intended audience / age band:** 10+ general audience; core 16-35 puzzle and story-adventure players; family-friendly, non-violent, calm stakes (`ASM-005`).
- **Age / safety considerations:** no gore, horror, gambling, suggestive content, social pressure, purchases, accounts, chat, external links or data collection. Age rating pending official review (`OQ-004`, `POL-005`, `POL-006`).
- **Accessibility needs:** colourblind-safe materials and states with patterns/icons, sound-off completion, reduced-motion mode, 150% text, keyboard-only and gamepad parity, labelled controls, high contrast, under 3 flashes per second, haptics toggle default off (`accessibility-localization.md`).
- **Team / skills:** game designer, Unity engineer, 2D/UI artist-animator, audio designer (part-time or contract), QA/playtester, producer/owner; legal/privacy reviewed before submission (`ASM-015`).
- **Time / budget constraints:** 9-12 months to launch is an assumption; budget not yet confirmed (`OQ-006`); cost assumptions are in `release-legal.md`.
- **Technical constraints:** deterministic custom 2D physics at 120 Hz, Unity 6 LTS with URP 2D and Input System pinned at bootstrap (`OQ-005`), 2.5D sprites, Windows 10 22H2 / Windows 11 64-bit, English launch.
- **Reuse opportunities:** no Unity runtime, art, audio or plugin component exists in the workspace (`FACT-PROJECT`). The sibling repositories' Python spec generators and validators are reused via `EXTEND`/`CONFIGURE` for package validation, prompt generation, ID registry and traceability (`DEC-014`, `reuse-register.csv`). All runtime components are `NEW`.

## Experience Hypothesis

> **For players who enjoy tactile puzzle adventures and warm story-rich worlds (mastery seeker + explorer), Bounce Billiards delivers the fantasy of being a living comet whose collisions can catch and return the memories of a sleeping world, through deterministic aim-launch-bounce physics with capture, replay and fusion of Echo Bounce, and succeeds if at least 4 of 5 target playtesters can explain the Echo capture-and-replay rule after playing LVL-01-01, LVL-01-02 and LVL-02-01, complete the Echo leap in LVL-02-01 unaided within 10 minutes, and answer yes to wanting to play the next chapter.**

**Falsifiable thresholds:** prototype Gate 4 pass test (at least 4/5 understand the goal unaided, at least 4/5 want to play more, median enjoyment >= 4/5, median fairness >= 4/5, zero crashes/P0); echo-rule explanation and LVL-02-01 unaided completion are recorded in the same session (`test-notes.md` section 5, `TC-PT-001`).

## Risks and unknowns

- **The one thing that must be fun:** the trajectory "aha" — planning a multi-bounce or echo-powered shot, watching Bobo carry it out with tactile feedback, and seeing several seals or a whole canyon respond.
- **Largest design risk:** Echo Bounce may be hard to understand or feel like inventory admin (RSK-002), and aiming may feel imprecise on gamepad/keyboard (RSK-001). Mitigations: one idea per level, a visible two-slot ring, exact reason text in the Echo Wheel, three input schemes, free hints and extended preview.
- **Largest technical risk:** making deterministic 2D bounce outcomes and all 16 canonical solutions repeatable across devices and frame rates (RSK-003, RSK-004), alongside a large 2.5D art/animation volume (RSK-005).
- **Assumptions (`ASM`):** 24 starting assumptions in `registers/assumptions.md`, led by Standard preset, Windows PC/Steam, premium model, English launch, 10+ audience, 16-level scope, physics constants, scope/team/timeline, art pipeline and policy/rating values.
- **Open questions (`OQ`):** 12 in `registers/open-questions.md`; none blocks design completion, but `OQ-001` (confirm core assumptions) and `OQ-002` (prototype test result) are the first to resolve.

## Smallest prototype

- **Smallest prototype that tests the fun and both risks:** a Unity greybox of 3 levels — `LVL-01-01` First Spark (aim, launch, rubber bounce, seal, goal), `LVL-01-02` Two Beats (multi-collision, two-hit seal, stone versus rubber, optional Mote) and `LVL-02-01` The Leap That Sleeps (capture a Launch Echo from Mossback, replay at matching Echo Cradle, cross canyon) — with `SimCore2D`, Echo Ring HUD, Echo Wheel, pause/reset/retry, one free hint and keyboard+mouse plus gamepad.
- **Success criteria:** Gate 4 pass test with 5 target players: at least 4/5 understand the goal unaided, at least 4/5 want to play more, median enjoyment >= 4/5, median fairness >= 4/5, zero crashes or P0 blockers; plus at least 4/5 explain Echo capture and replay and complete the LVL-02-01 leap unaided within 10 minutes.
- **Test method:** 15-20 minute moderated session per participant with consent, think-aloud notes stored without personal data; tasks, measures and protocol in `test-notes.md` section 5 (`TC-PT-001`). **Current outcome: `HOLD — awaiting prototype test results`** (`OQ-002`); no build or playtest has been run.
