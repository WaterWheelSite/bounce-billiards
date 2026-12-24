# Bounce Billiards — The Last Rebound

A 2.5D story-driven puzzle adventure about **Bobo**, a small living comet who reconnects a frozen floating world by aiming, bouncing, capturing and replaying the last motions of the things he hits.

> You cannot control where the world takes you, but you can decide what happens when you hit something.

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/), plus reproducible Python generators and validators under [`tools/`](tools/). It is a design package and implementation plan — **not** a Unity project or playable build.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — master document, register snapshots, traceability summary and self-check.
- **Implementation plan:** [`.docs/gameplan/implementation-plan.md`](.docs/gameplan/implementation-plan.md) — build slices, first two-week sprint, system backlog, content pipeline and stop conditions.
- **Progress and next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — 507 generated-output prompts (215 visual, 169 animation, 89 SFX, 22 music stems, 12 store) plus 2 source-only fonts.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification, needs profile | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, rules, objects, tutorial, hints, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Deterministic 120 Hz bounce physics, Echo rules, `PARAM`/`VAL-SIM` | [`simulation.md`](.docs/gameplan/simulation.md) |
| 16 levels, difficulty curve, `bounce-level/1`, 9 full samples | [`levels.md`](.docs/gameplan/levels.md), [`data/levels/`](.docs/gameplan/data/levels/) |
| Cast, 24 story beats, 8 restorations, 2 endings | [`narrative.md`](.docs/gameplan/narrative.md) |
| Progression, stars, 12 optional Memory Echoes, no-currency model | [`economy.md`](.docs/gameplan/economy.md) |
| 17 screens, UI system, 2.5D components and prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| 6-step reward colour ladder and 18 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| Art direction, 2.5D look, asset inventory, import/atlas rules | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 169 animations, 89 SFX outputs, 22 music stems, haptics, mixing | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, 18 systems, save schema, budgets, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Accessibility, contrast ratios, colourblind backups, localization keys | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| 75 test cases, playtest protocol, prototype placeholders, Gate 4/6 status | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Policy, production plan, store assets/copy, privacy, licences, 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Full ethics audit (`EQ-01..EQ-21`, 60 rows) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Reuse audit | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers (requirements, assumptions, decisions, OQs, risks, policies, IDs, traceability) | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; pre-rendered 2.5D sprites on layered 2D sets with a deterministic 2D gameplay plane.
- **Core verb:** aim and launch Bobo from rest; bounce off rubber, stone, ice and membrane surfaces; light one- and two-hit Pulse Seals; enter the Goal Well.
- **Unique twist:** **Echo Bounce** — capture a Launch or Mechanism Echo from a memory-bearing creature or machine (2-slot Echo Ring), replay it at a matching Echo Cradle or Echo Socket, or fuse two Launch Echoes into a Compound Echo: `cap16(0.5 * (v1 + v2))`.
- **Scope:** 4 chapters × 4 handcrafted levels = 16 levels; 9 fully specified samples; 12 optional Memory Echoes; 24 skippable story beats; 8 restoration milestones; 2 unranked endings.
- **Platform / model (assumption, pending confirmation):** Windows PC (Steam), keyboard+mouse and gamepad, English launch, premium one-time purchase; no ads, IAP, subscriptions, telemetry, notifications or live ops.
- **Physics:** custom deterministic `SimCore2D` at 120 Hz, drift -2.0 m/s², Bobo radius 0.32 m, launch 4.0-14.0 m/s, global speed cap 16.0 m/s, no Unity Rigidbody outcomes.
- **Assets:** 122 base `AST-*` assets → 215 visual outputs; 169 animation sheets; 89 SFX variants; 22 music stems; 12 store assets; 2 open-licence font families; **507 generated prompts + 2 source-only fonts, zero missing**.
- **Quality gates:** 35 requirements, 75 test cases, 104 traceability links, 60 ethics rows PASS at design stage, 12 policy rows, 15 risks, 12 open questions.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3 and 5 pass; canonical solutions for all 16 levels pass event-level replay; package validator passes).
- **Prototype result:** `HOLD — awaiting prototype test results` (no Unity prototype or playtest has been run; `OQ-002`).
- **Release readiness:** `HOLD — verification pending` (no build, automated Unity test run, performance measurement, legal/trademark review or official age rating yet; `release-legal.md` section 6).
- **Next steps:** confirm `ASM-001..ASM-024` and `OQ-001/003/004/006`, pin Unity 6 LTS patch (`OQ-005`), execute Slice 0-2 from `implementation-plan.md`, run the 5-player Gate 4 playtest, then proceed to vertical slice and content production.

## Validate the package

Requires Python 3.10+ (standard library only).

```powershell
cd C:\Work\Game-dev\bounce-billiards
python tools/verify_level_solutions.py
python tools/validate_package.py
```

- `verify_level_solutions.py` checks all 16 canonical solutions at event level: echo ring capacity, capture/drain, replay, compound vector, seal pips, bridges, motes, goal precedence and par.
- `validate_package.py` checks required deliverables, registers, 17 screens, 16 levels, 9 samples, 12 optional echoes, 24 story beats, 2 endings, 507 prompt rows + 2 fonts, asset register, JSON levels, forbidden placeholders, reference resolution, traceability and ID registry.
- GitHub Actions runs both on every push and pull request (`.github/workflows/validate-package.yml`).

Regenerate docs after changing structured specs:

```powershell
python tools/build_artifacts.py
python tools/build_levels.py
python tools/build_narrative.py
python tools/build_registers.py
python tools/build_qa.py
python tools/build_reuse.py
python tools/build_id_registry.py
```

## Working assumptions

All values marked `ASM` in [`.docs/gameplan/registers/assumptions.md`](.docs/gameplan/registers/assumptions.md) are starting assumptions pending user confirmation or measured evidence — notably the Standard preset, Windows PC/Steam launch, premium model, English-only launch, 10+ audience, keyboard+mouse plus gamepad, 16-level scope, physics constants, team/timeline and art pipeline. See [`.docs/gameplan/registers/decision-log.md`](.docs/gameplan/registers/decision-log.md) for recorded decisions and [`.docs/gameplan/registers/open-questions.md`](.docs/gameplan/registers/open-questions.md) for items awaiting owners.
