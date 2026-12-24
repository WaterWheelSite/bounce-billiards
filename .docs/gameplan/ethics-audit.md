# Ethics Audit — Bounce Billiards: The Last Rebound

Owner of the `ETH-<NNN>` audit. Hard rules, `EQ-01..EQ-21`, the Thank You Test and audit rules are owned by `references/ethics.md`; this file records results and concrete evidence, not a second copy of the rules.

Audit date: 2026-12-24 · Preset: **Standard** (full audit) · Auditor: design/QA review · Sign-off owner: Product owner.

**Scope:** every active mechanic (`MECH-001..MECH-010`), every screen and overlay (`SCR-*`), narrative and endings (`STB-*`, `CH-*`, `EPI-*`), accessibility, audio/animation/art, rewards and overall product promise. No ad placement, IAP item, notification or retention feature exists, so those categories are audited as verified-absent product rows (`ETH-005`, `ETH-007`, `ETH-010`..`ETH-015`, `ETH-017`, `ETH-060`).

At this design stage all rows are **PASS (design)** with **0 open FIX**. Build-dependent evidence and final release-candidate re-audit are tracked in `test-notes.md` (TC-ETH-001, TC-PT-001) and remain `HOLD — verification pending`.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Overall reward model | `EQ-01` | PASS | `reward-map.md` rows DM-002..DM-018 reward aim skill, bounces, echo capture, echo replay, fusion, discovery and completion only; no payment, chance, loot or paid random outcome exists (DEC-011). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-002` | Visual and audio language | `EQ-02` | PASS | `art-assets.md` section 1 avoid-list bans gambling, slot, bet and coin-spend imagery; `animation-audio.md` section 5 forbids casino or slot sounds; no multipliers, spins or purchase surfaces exist. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-003` | Timers, countdowns and offers | `EQ-03` | PASS | No store, offers, countdowns or daily rewards exist (`screens-and-ui.md` section 1 N/A list). `MUS-008` tension layer is a non-timed focus cue, not scarcity. `SCR-LEVEL-INTRO-01` previews exact seals and optional count from level data. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-004` | Difficulty and help | `EQ-04` | PASS | No purchases exist. Hints are free and unlimited (`mechanics.md` section 7); auto-assist is free after 3 fails; shot limit is par+3; levels have relief levels and playtest-calibrated targets. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-005` | Completion access | `EQ-05` | PASS | Premium one-time purchase (ASM-003, DEC-011); all 16 levels, both endings, all 12 optional echoes and Echo Log are included; no DLC, IAP or paid hint gate exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-006` | Copy and tone | `EQ-06` | PASS | `narrative.md` section 1 and 4 are warm and free of guilt or scolding; retry copy is 'No harm done — the station remembers your route.'; no notifications or begging characters exist. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-007` | Streaks and time away | `EQ-07` | PASS | No daily loop, streak, event, timer or offline earnings exists (`module-activation.md` Retention N/A); missing a day costs nothing. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-008` | Session stopping points | `EQ-08` | PASS | `mechanics.md` section 1 sets a natural stop after each level afterglow; `SCR-SOLVED-01` shows 'Progress saved'; Pause and Quit confirm safely; chapters close with warm beats. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-009` | Near-miss feedback | `EQ-09` | PASS | No percentage or chance-based near-miss exists; `SCR-SOLVED-01` reports exact shots used, stars and optional echoes from saved state; `SCR-RETRY-01` states only true facts about spent shots. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-010` | Purchase prompts in play, tutorial and failure | `EQ-10` | PASS | No shop, IAP or purchase UI exists; the 17-screen inventory has no store or purchase screen; tutorial, gameplay, story and retry contain no purchase path. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-011` | Ads | `EQ-11` | PASS | `module-activation.md` marks monetization NOT APPLICABLE — premium offline product, no ads of any kind (DEC-011); no ad UI or ad SDK interface is included. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-012` | Tutorial ad-free | `EQ-12` | PASS | No ads exist anywhere; `LVL-01-01..LVL-01-03` tutorial prompts contain only guidance, free hints and Skip. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-013` | Failure and retry screen | `EQ-13` | PASS | `SCR-RETRY-01` primary action is Retry; copy is kind; secondary actions are Hint and Map; no ad, interstitial or purchase prompt exists; `DM-016` uses a gentle descending comfort cue. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-014` | Continue-after-fail purchase or ad | `EQ-14` | PASS | No rewarded ad or paid continue exists; `SCR-RETRY-01` offers free Retry, Hint and Map only; confirmed absent in `module-activation.md`. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-015` | Paid hints | `EQ-15` | PASS | `mechanics.md` section 7 and `SCR-HINT-01` make hints free and unlimited; no hint SKU, no purchase prompt in play or failure; auto-assist is free. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-016` | Core mechanics satisfy needs | `EQ-16` | PASS | Every `MECH-001..MECH-010` carries need, principle and evidence strength in `mechanics.md` section 9: competence, autonomy, curiosity, relatedness and calm; needs not targeted are listed in `profile.md`. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-017` | Notifications | `EQ-17` | PASS | No notification system, permission or scheduling exists (`module-activation.md` Retention N/A; `screens-and-ui.md` section 1). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-018` | Children and pressure | `EQ-18` | PASS | No ads, IAP, accounts, social features, chat, leaderboards, purchases or external links; no personal data collected; art and copy are non-violent and age-appropriate for 10+; no parent gate is needed because no purchase or social path exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-019` | Accessibility completeness | `EQ-19` | PASS | `accessibility-localization.md` defines contrast, colourblind patterns, sound-off, reduced motion, 150% text, keyboard-only, labelled controls, high contrast, flash limits and haptics toggle; tests TC-A11Y-001..007 cover them. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-020` | Consent gating | `EQ-20` | PASS | No analytics, ads, accounts or data sharing exist, so no consent gate is required; `release-legal.md` section 5 specifies a truthful local-only privacy notice and no network calls in TC-ETH-002. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-021` | Thank You Test | `EQ-21` | PASS | Players leave with a fair personal 'aha', a warm story about sharing the load, optional mastery they chose, and a clean stop with no ads or pressure; final confirmation requires playtest evidence in TC-PT-001 (not yet run). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-022` | Aim and launch (`MECH-001`) | `EQ-16` | PASS | `mechanics.md` section 9: direct aim/power gives competence and autonomy; cancel costs nothing; three input schemes and extended preview support access; no timer. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-023` | Surface bounce (`MECH-002`) | `EQ-16` | PASS | `mechanics.md` section 9 and `simulation.md` section 3: readable material identities make physics predictable, supporting competence and curiosity; no hidden random bounce. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-024` | Material behaviour (`MECH-003`) | `EQ-19` | PASS | Every material has a non-colour pattern and icon (chevrons, hexagon, diamond lattice, wave) in `art-assets.md` and `accessibility-localization.md`; pattern survives colourblind simulation. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-025` | Multi-collision and multi-hit seals (`MECH-004`) | `EQ-16` | PASS | `mechanics.md` section 9: chaining contacts in one shot supports mastery and creative planning; failure never punishes the player beyond spending the launched shot. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-026` | Echo capture (`MECH-005`) | `EQ-16` | PASS | `mechanics.md` section 5, 9: capturing a creature's or machine's memory is a curiosity and relatedness beat; full ring never auto-discards a token and the reason is shown in text. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-027` | Echo replay (`MECH-006`) | `EQ-16` | PASS | Launch and Mechanism echoes give autonomy and a tangible link to the world's past; invalid replay gives a clear reason and never consumes a resource. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-028` | Compound Echo (`MECH-007`) | `EQ-16` | PASS | Fusion is deterministic and visible, rewarding planning and insight; no chance or paid shortcut; weak or invalid fusions are disabled with text. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-029` | Environmental reactions (`MECH-008`) | `EQ-16` | PASS | Rotors, bridges and waking sources make the world responsive and understandable; Reset is free and restores the mechanism without loss. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-030` | Optional Memory Echoes and Echo Log (`MECH-009`) | `EQ-16` | PASS | Optional collectibles serve curiosity, ownership and reflection; they never gate completion, endings or difficulty; Echo Log shows truthful n/12 without spoilers. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-031` | Stars and par (`MECH-010`) | `EQ-09` | PASS | Star rules are exact and deterministic (complete, <=par+2, <=par plus optional echoes); solved stats are read from saved state; no fake near-miss or chance element exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-032` | Pause, Reset, Retry and Recall comfort | `EQ-06` | PASS | `mechanics.md` section 8 and `SCR-RETRY-01`: no health, currency or permanent loss; retry copy is kind; recall is a calm swirl, not a buzzer or shaming screen. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-033` | Story beats and retry copy | `EQ-06` | PASS | `narrative.md` section 4 lines are warm and non-judgmental; Nim is never villainised; no line begs, scolds or pressures the player; every beat is skippable. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-034` | `SCR-SPLASH-01` | `EQ-10` | PASS | Boot splash shows logo and loading only; skip after 0.8 s; no purchase prompt, ad or consent dark pattern; reduced-motion fade is available. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-035` | `SCR-MENU-01` | `EQ-05` | PASS | Menu actions are Continue, New Game, Map, Echo Log, Settings, Credits, Quit; no store, IAP or paid-content entry; full game is reachable without purchase beyond the game price. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-036` | `SCR-MAP-01` | `EQ-08` | PASS | Map shows current chapter, next level, stars, optional echoes and locked conditions; no timers, FOMO banners or purchase entry; chapter arcs end with closure. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-037` | `SCR-LEVEL-INTRO-01` | `EQ-03` | PASS | Goal card lists exact seals, par, optional count and previewed restoration; no countdown or exaggerated reward claim; preview matches actual level data. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-038` | `SCR-GAME-01` | `EQ-19` | PASS | HUD uses numeric shots, seal pips, icons and text alongside colour; aim arc has valid/blocked icons; sound-off substitutes and reduced-motion replacements are specified; focus loss pauses. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-039` | `SCR-ECHO-01` (Echo Wheel) | `EQ-16` | PASS | Wheel shows token kinds with icon and pattern, valid/invalid fuse states with check/cross and exact reason text; no timer; closing restores focus; never auto-spends a token. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-040` | `SCR-PAUSE-01` | `EQ-08` | PASS | Pause offers Resume, Restart, Hint, Settings, Story Log, Quit to Map, Quit to Desktop; missing attempt progress is confirmed; completed progress is kept; clean stopping point. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-041` | `SCR-HINT-01` | `EQ-15` | PASS | Free unlimited three-tier hints derived from canonical solution; no cost, ad or purchase prompt; target described in words and highlighted; can close at any time. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-042` | `SCR-SOLVED-01` | `EQ-09` | PASS | Shots used, stars and optional echoes are exact from saved state; 'Progress saved' appears only after a successful write; no inflated reward claim or fake near-miss. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-043` | `SCR-RETRY-01` | `EQ-13` | PASS | Retry is primary and focused; copy 'No harm done — the station remembers your route.'; secondary Hint and Map; no ad, interstitial or purchase prompt; no red flash or harsh sound. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-044` | `SCR-STORY-01` | `EQ-06` | PASS | At most two short lines, skippable and advanceable at the player's pace, warm tone, no guilt or shame; purchase-free; captions are the story text; replay from Echo Log. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-045` | `SCR-ECHO-LOG-01` | `EQ-16` | PASS | Shows discovered vs undiscovered Memory Echoes without spoilers, truthful n/12, story replay and endings revisit; no currency, leaderboard or score pressure. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-046` | `SCR-SETTINGS-01` | `EQ-19` | PASS | Independent Master/Music/SFX sliders, haptics toggle default off, reduced motion, high contrast, colourblind mode, 100/125/150% text, input presets, tutorial replay, story log, reset save, credits; all states labelled. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-047` | `SCR-CREDITS-01` | `EQ-06` | PASS | Credits and licence list only; no auto-launched external links, trackers, guilt or upsell; music can be lowered or muted. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-048` | `SCR-CHOICE-01` | `EQ-16` | PASS | Two equally sized, unranked cards; both available on first completion; previews honest about full flow versus bounded rhythm; confirm required; cancel allowed; no best or true label. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-049` | `SCR-EPILOGUE-01` | `EQ-06` | PASS | Both epilogues are warm, hopeful and respectful; neither shames the other choice; N/A screens such as shop or purchase do not exist. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-050` | `SCR-SYSTEM-01` | `EQ-06` | PASS | Friendly plain-language confirm, recovery and error dialogs; raw error codes never shown; safe default focus on Stay/Cancel; no purchase prompts; privacy notice linked only from Settings/Credits as plain text. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-051` | Story beats `STB-001..STB-024` | `EQ-06` | PASS | Validator confirms two lines at most 72 characters each; all beats skippable and replayable; tone review has no guilt, scolding, urgency or doom. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-052` | Cast `CH-01..CH-04` | `EQ-18` | PASS | Bobo, Nim, Pell and the Warden are gentle, non-violent and age-appropriate; Pell is a child with agency, never endangered or pressured; Nim's choice is treated with compassion; no scary imagery. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-053` | Endings `EPI-001`, `EPI-002` | `EQ-21` | PASS | Both endings are dignified, unranked and hopeful; ending choice is not tied to payment, chance or collectible count; players can revisit after completion. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-054` | Restoration milestones `RESTORE-01..RESTORE-08` | `EQ-16` | PASS | World visibly improves after the player's skill and discovery; restoration is a warm ownership and relatedness reward; skips never lose progress; no paid or timed variant. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-055` | Optional Memory Echoes `MEM-01..MEM-12` | `EQ-16` | PASS | Optional curiosity and collection only; no currency, leaderboard or ending gate; Echo Log reveals no spoilers; each vignette is a brief warm story. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-056` | Animation and audio accessibility (`ANM-*`, `SFX-*`, `MUS-*`, `HAP-*`) | `EQ-19` | PASS | Every ANM row has a reduced-motion alternative; every SFX has a sound-off substitute; haptics default off and are never sole feedback; flash limits and flash review are specified. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-057` | Reward VFX colour steps (`AST-VFX-001..006`, `ANM-VFX-001..006`) | `EQ-19` | PASS | No full-screen white flash; at most two luminance pulses per event; under 3 flashes/s; non-colour shape and text backups; reduced-motion static replacements; no paid or chance tie. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-058` | Art content and age-appropriateness (`AST-*`) | `EQ-18` | PASS | Art avoid-lists ban gore, horror, gambling, suggestive or religious imagery and existing IP; characters, creatures and environments are gentle, toy-like and non-threatening for 10+. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-059` | Settings toggles and sound-off/reduced-motion paths | `EQ-19` | PASS | Independent music/SFX/haptics toggles, reduced motion, high contrast, colourblind mode, text scale and input presets exist; TC-A11Y-003/004/007 verify sound-off, reduced-motion and haptics-off play. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-060` | Product model: no ads, IAP, notifications, retention, loot boxes or paid randomness | `EQ-21` | PASS | Premium one-time purchase with zero monetization or return-pressure systems; no notifications, streaks, events or external links; all 16 levels and both endings included; Thank You Test passes by design and awaits playtest confirmation. | — | — (design-stage PASS; release-candidate re-audit pending) |

## Thank You Test statement

> **Would the player be glad tomorrow that they played and that they spent what they spent?** Yes, by design: they leave with a fair personal 'aha' about how a world remembers motion, a warm story about sharing the load, optional mastery they chose rather than were pushed into, and a clean stopping point with no ad, purchase prompt, loot box or guilt. Final confirmation requires real playtest evidence (`TC-PT-001`, OQ-002); no runtime result is claimed here.

## Audit summary

| Metric | Value |
|---|---|
| Audit rows | 60 (`ETH-001..ETH-060`) |
| Questions covered | 21 of 21 (`EQ-01..EQ-21`) |
| PASS rows | 60 |
| FIX rows / open FIX | 0 / 0 at design stage |
| Ads / IAP / notifications / retention | None exist; verified absent |
| Runtime re-audit | HOLD until release candidate build exists |

### Coverage by question

| Question ID | Rows | Audit IDs |
|---|---|---|
| `EQ-01` | 1 | `ETH-001` |
| `EQ-02` | 1 | `ETH-002` |
| `EQ-03` | 2 | `ETH-003`, `ETH-037` |
| `EQ-04` | 1 | `ETH-004` |
| `EQ-05` | 2 | `ETH-005`, `ETH-035` |
| `EQ-06` | 8 | `ETH-006`, `ETH-032`, `ETH-033`, `ETH-044`, `ETH-047`, `ETH-049`, `ETH-050`, `ETH-051` |
| `EQ-07` | 1 | `ETH-007` |
| `EQ-08` | 3 | `ETH-008`, `ETH-036`, `ETH-040` |
| `EQ-09` | 3 | `ETH-009`, `ETH-031`, `ETH-042` |
| `EQ-10` | 2 | `ETH-010`, `ETH-034` |
| `EQ-11` | 1 | `ETH-011` |
| `EQ-12` | 1 | `ETH-012` |
| `EQ-13` | 2 | `ETH-013`, `ETH-043` |
| `EQ-14` | 1 | `ETH-014` |
| `EQ-15` | 2 | `ETH-015`, `ETH-041` |
| `EQ-16` | 14 | `ETH-016`, `ETH-022`, `ETH-023`, `ETH-025`, `ETH-026`, `ETH-027`, `ETH-028`, `ETH-029`, `ETH-030`, `ETH-039`, `ETH-045`, `ETH-048`, `ETH-054`, `ETH-055` |
| `EQ-17` | 1 | `ETH-017` |
| `EQ-18` | 3 | `ETH-018`, `ETH-052`, `ETH-058` |
| `EQ-19` | 7 | `ETH-019`, `ETH-024`, `ETH-038`, `ETH-046`, `ETH-056`, `ETH-057`, `ETH-059` |
| `EQ-20` | 1 | `ETH-020` |
| `EQ-21` | 3 | `ETH-021`, `ETH-053`, `ETH-060` |

## Sign-off

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | To be named (OQ-001) | Design-stage ethics review PASS; release candidate sign-off pending | 2026-12-24 (design review) | None at design stage; runtime evidence pending (QA lead) |
| Design lead | Design lead (role) | Audit complete, 0 open FIX | 2026-12-24 | Runtime re-audit required at Gate 6 |
| QA lead | QA lead (role) | Test coverage and playtest protocol accept | 2026-12-24 | TC-ETH-001, TC-PT-001 execution pending |

## Acceptance criteria

- [x] Every active mechanic, screen, reward, narrative piece and product-model feature is audited; absent monetization/retention features are verified absent.
- [x] All `EQ-01..EQ-21` are covered; every row is PASS with concrete evidence; zero open FIX at design stage.
- [x] The Thank You Test is answered honestly, with runtime confirmation still pending playtest.
- [x] No mechanic, reward or copy ties value to payment or chance; no ads, purchases, notifications or guilt copy exist.
- [x] **Compliance note:** ethics requirements are satisfied at design level. Re-run this audit on the release candidate with build evidence and record sign-off; release readiness remains `HOLD — verification pending`.
