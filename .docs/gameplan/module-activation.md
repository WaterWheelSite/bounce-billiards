# Module Activation Report — Bounce Billiards: The Last Rebound

- **Preset:** Standard (`ASM-001`, `DEC-001`)
- **Classification summary:** puzzle + narrative adventure; level session; 4 chapters / 16 handcrafted levels; 2.5D side-view; pre-rendered sprites on layered 2D sets; Windows PC keyboard+mouse and gamepad; premium one-time purchase; small team.
- **Experience Hypothesis:** "For players who enjoy tactile puzzle adventures and warm story-rich worlds, Bounce Billiards delivers the fantasy of being a living comet whose collisions catch and return the memories of a sleeping world, through deterministic aim-launch-bounce physics with capture, replay and fusion of Echo Bounce, and succeeds if at least 4 of 5 target playtesters can explain Echo capture and replay after the prototype levels, cross the LVL-02-01 canyon unaided within 10 minutes, and answer yes to wanting to play the next chapter."
- **Counts:** **19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED** (plus multiplayer/network: NOT APPLICABLE — not requested; no network module exists and no networking is designed).

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core module; falsifiable Experience Hypothesis and full Game Profile required before design. | User brief, classification routing, player-experience reference | `profile.md` | Gate 1 review; ASM/OQ/RSK visible |
| Mechanics and interaction | ACTIVE | Core action, controls, rules, states, objects, tutorial, hints, recovery and MECH list required. | Brief, game-feel reference, simulation rules | `mechanics.md` | Mechanics acceptance checklist; TC-INP/GP tests |
| UI and screens | ACTIVE | 17 screens/overlays, HUD, settings, Echo Wheel, final choice and full 2.5D UI system required for Standard. | Mechanics, art, accessibility, animation/audio | `screens-and-ui.md` | UI acceptance checklist; TC-UI tests |
| Player experience | ACTIVE | Always-loaded lens; every mechanic needs need, principle and evidence strength. | Player-experience reference | Rationale in `profile.md`, `mechanics.md`, `reward-map.md` | Review in Gate 1 and Gate 3 |
| Prototype and validation | ACTIVE | Gate 4/6 protocol, pass thresholds and honest HOLD outcomes required. | Quality gates reference, QA module | `profile.md` smallest prototype; `test-notes.md` section 5 | Gate 4 outcome recorded `HOLD` until real tests |
| Reuse audit | ACTIVE | Must inspect actual workspace and decide REUSE/CONFIGURE/COMPOSE/EXTEND/NEW/REBUILD per candidate. | Workspace inspection, sibling tools | `reuse-register.csv` | Gate 2 review; package validator |
| Technical architecture | ACTIVE | Unity baseline, deterministic physics, save, budgets, build/CI and implementation plan required. | Unity standards, simulation, mechanics | `technical-plan.md`, `implementation-plan.md` | Technical acceptance checklist; TC-PERF/PLAT/SAVE |
| Art and asset pipeline | ACTIVE | 2.5D look, asset contract, register, budgets and prompt mapping required. | Dimension guide, art module, asset prompts | `art-assets.md`, `data/asset-register.csv`, `asset-engine.md` | Art acceptance checklist; TC-ART/AS tests |
| QA and playtesting | ACTIVE | Test cases, coverage, matrix, playtest protocol, prototype scope and smoke list required for Standard. | Requirements, mechanics, levels, a11y, asset specs | `test-notes.md` | QA acceptance checklist; package validator |
| Accessibility and localization | ACTIVE | Core module; measurable accessibility and key-based English localization required. | UI, animation/audio, ethics | `accessibility-localization.md` | A11y acceptance checklist; TC-A11Y/LOC tests |
| Ethics | ACTIVE | Always-loaded; Standard requires full `EQ-01..EQ-21` audit. | All design sections | `ethics-audit.md` | 60 PASS rows, 0 open FIX at design stage; runtime re-audit pending |
| Game feel and reward | ACTIVE | Feedback ladder, 6-step colour combo and every reward moment required for all presets. | Mechanics, animation/audio, art | `reward-map.md` | Reward-map checklist; TC-ANM/AUD tests |
| Level and content design | ACTIVE | Handcrafted chapters, levels, difficulty curve, data format, samples and pipeline required. | Mechanics, simulation, narrative | `levels.md`, `data/levels/*.json` | Level acceptance checklist; canonical replay verifier |
| Narrative and world | ACTIVE | Story, cast, chapters, restoration and final choice materially serve exploration and the brief. | User brief, levels, art/audio | `narrative.md` | Narrative acceptance checklist; TC-NAR tests |
| Progression and economy | ACTIVE (progression-only) | Meaningful unlocks (chapters/levels), stars and optional Echo Log collection exist; no currency, upgrades, shop or economic decisions, so economy simulation is N/A. | Levels, narrative, UI | `economy.md` (progression and collection; no currency) | Progression acceptance checklist; no simulator required (N/A reason) |
| Simulation and systems | ACTIVE | Physics simulation with materials, echo state, compound vectors and deterministic step is central to play. | Mechanics, Unity standards | `simulation.md` | Simulation acceptance checklist; VAL-SIM-01..05; TC-GP-020 |
| AI and procedural systems | NOT APPLICABLE | All 16 levels are handcrafted; no runtime AI, procedural generation, adaptive difficulty or opponent exists. Canonical solver/replay is an authoring and QA tool in `levels.md`/`technical-plan.md`. | N/A | `ai-procedural.md` N/A in manifest | No runtime AI to validate |
| Animation and audio | ACTIVE | Motion, sound, music, haptics and reduced-motion/sound-off alternatives are core to feel and accessibility. | Mechanics, reward map, art, accessibility | `animation-audio.md`, `asset-engine.md` | Animation/audio acceptance checklist; TC-ANM/AUD tests |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase; no ads, IAP, subscriptions, events or live ops (`DEC-011`). | N/A | `monetization.md` N/A in manifest | No ad/IAP surface exists; TC-ETH-001 |
| Retention | NOT APPLICABLE | Finite single-player premium story adventure; no daily loop, streaks, events or notifications. Clean stopping points live in mechanics/UI. | N/A | `retention.md` N/A in manifest | No retention surface exists; ETH-007/017 |
| Analytics and privacy | NOT APPLICABLE | No telemetry, analytics, accounts or personal data collection at launch (`REQ-023`); privacy notice and data inventory live in `release-legal.md` section 5. | Release/legal | `analytics-privacy.md` N/A in manifest | No network/analytics calls; TC-ETH-002 |
| Release and legal | ACTIVE | Standard requires policy register, store/launch checklist, privacy/data inventory, licence register, IP clearance, production plan and risks. | All modules | `release-legal.md`, `registers/policy-register.md` | Release acceptance checklist; legal/IP items tracked as HOLD |
| Asset prompts | ACTIVE (mandatory) | Every generated asset, animation, SFX variant, music stem and store asset needs one standalone prompt row; mandatory for every preset. | Art, animation, audio, store | `asset-engine.md` | Coverage audit PASS: 507 generated outputs + 2 source-only fonts, missing 0 |
| Multiplayer / networking (not in catalog) | NOT APPLICABLE | Single-player game; no multiplayer or network feature was requested. No network module exists in the skill; no networking is designed here. | N/A | N/A | N/A — no network scope |

## Notes

- Every conditional module has a status and reason; no module is silently omitted.
- The four NOT APPLICABLE modules (`AI/procedural`, `Monetization/live ops`, `Retention`, `Analytics/privacy`) have explicit rationales copied into `deliverable-manifest.md` and `GAME-DESIGN.md`; no empty placeholder files were created for them.
- `Progression and economy` is ACTIVE in progression-only form because chapters, levels, stars and Echo Log are meaningful unlocks; it owns no currency and requires no economy simulator (Standard simulator rule applies only if an economy or ads exist).
- No module is `BLOCKED` at design level. Build, playtest, performance, accessibility, legal, trademark and official rating verification are `HOLD` items tracked in `test-notes.md`, `registers/open-questions.md` and `registers/risk-register.md`.
