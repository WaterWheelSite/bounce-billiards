# Screens and UI — Bounce Billiards: The Last Rebound

Owner of screen map and navigation, per-screen specifications, system UI rules, design tokens, typography, layout, components, icon inventory, Unity scene/prefab plan and UI acceptance criteria. Art depth rules live in `art-assets.md`; motion states in `animation-audio.md`; measurable accessibility rules in `accessibility-localization.md`.

## 1. Screen map and flow

### Screens included (17)

`SCR-SPLASH-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-LEVEL-INTRO-01`, `SCR-GAME-01`, `SCR-ECHO-01` (Echo Wheel overlay), `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-SOLVED-01`, `SCR-RETRY-01`, `SCR-STORY-01`, `SCR-ECHO-LOG-01`, `SCR-SETTINGS-01`, `SCR-CREDITS-01`, `SCR-CHOICE-01`, `SCR-EPILOGUE-01`, `SCR-SYSTEM-01` (generic confirm, error, recovery and input-disconnect dialog).

### Screens not applicable

| Template screen | Status | Reason |
|---|---|---|
| Shop, Purchase/Restore, Ad offer popups | N/A — no monetization | Premium one-time purchase; no shop, IAP, DLC or ads exist (DEC-011). |
| Daily Reward, Daily Puzzle, Notification Settings, Rate prompt | N/A — no retention loop | No daily loop, notifications or store-rating prompt exists. |
| Consent Management / Privacy/Consent | N/A — no data collection | No analytics, ads, accounts or personal data collection at launch; privacy notice appears in Credits/Settings as plain text, not as a consent gate. |
| Parent Gate | N/A — no purchase or social path | No purchases, external links, chat or data sharing exist; age-appropriate content for 10+. |
| Language selector | N/A — single launch language | English only at launch; localization string tables are key-based for later languages. |
| Offline/Error popup | Covered by `SCR-SYSTEM-01` | One generic friendly dialog covers save recovery, storage error, input disconnect and confirmations. |

### Flow diagram

```mermaid
flowchart TD
  A[SCR-SPLASH-01] --> B[SCR-MENU-01]
  B -->|Continue / New Game| C[SCR-MAP-01]
  B -->|Echo Log| L[SCR-ECHO-LOG-01]
  B -->|Settings| S[SCR-SETTINGS-01]
  B -->|Credits| R[SCR-CREDITS-01]
  C -->|Select available node| D[SCR-LEVEL-INTRO-01]
  C -->|Story / Restore presentation| T[SCR-STORY-01]
  D -->|Begin| E[SCR-GAME-01]
  E -->|Q / Tab / Y| W[SCR-ECHO-01]
  E -->|H / LB| H[SCR-HINT-01]
  E -->|Esc / Start / focus loss| P[SCR-PAUSE-01]
  E -->|Goal complete| V[SCR-SOLVED-01]
  E -->|Out of shots| X[SCR-RETRY-01]
  V -->|Continue / Next| T
  V -->|Final level| K[SCR-CHOICE-01]
  X -->|Retry| E
  X -->|Hint| H
  T -->|After level with restoration| C
  K -->|Confirm ending| Z[SCR-SYSTEM-01]
  Z -->|Confirm| Q[SCR-EPILOGUE-01]
  Q -->|Credits| R
  Q -->|Return to Map| C
  W --> E
  H --> E
  P -->|Resume| E
  P -->|Settings| S
  P -->|Quit to Map| C
  L -->|Back| B
  S -->|Back| B
  R -->|Back| B
```

### Navigation rules

- **Back / Escape / gamepad B:** closes the top popup or overlay first, then returns to the parent screen. In `SCR-GAME-01`, Back opens `SCR-PAUSE-01` and never instantly discards progress. In `SCR-ECHO-01`, `SCR-HINT-01` and `SCR-STORY-01`, Back closes the overlay; on `SCR-STORY-01` Back skips the current beat (labeled "Skip (Esc / B)") and marks it seen. On `SCR-RETRY-01`, Back acts as Retry. On `SCR-SOLVED-01`, Back returns to Map after saving.
- **Focus loss / background:** any focus loss during gameplay, story or a timed visual automatically opens Pause (or freezes the current overlay), mutes/dips audio and resumes cleanly on focus gain. No timers exist, so no timer exploits are possible.
- **Quit confirmation:** `Quit to Map` or `Quit to Desktop` while a level attempt has started opens `SCR-SYSTEM-01` with copy "Leave this attempt? Your completed levels and Echo Log stay safe."; confirm discards only the attempt; cancel returns to the same state.
- **Rapid taps:** navigation, confirm, replay, fuse and ending-confirm buttons debounce for 300 ms; launch debounces 100 ms; story advance 350 ms; idempotent actions cannot double-consume tokens or stars.
- **Deep links / notifications:** N/A — no notifications or deep links exist.

## 2. Screen specifications

### `SCR-SPLASH-01` — Splash and boot

| Field | Content |
|---|---|
| Screen ID | `SCR-SPLASH-01` |
| Purpose | Show brand and load initial save/settings; skip after minimum display. |
| Requirement IDs | `REQ-019`, `REQ-020` |
| Preconditions | Application launch. |
| Layout | Full-bleed `AST-SPLASH-001`; centered `AST-LOGO-001` at 46% width; bottom-centre version text 20 px; skip hint bottom-right after 0.8 s. |
| Elements | `AST-SPLASH-001`, `AST-LOGO-001`, loading orbit icon (part of `ANM-UI-019-spinner`), caption text. |
| States | Loading; ready; save-recovered notice (if recovery happened, queued for `SCR-SYSTEM-01` on Menu). |
| Actions | Any confirm key/click after 0.8 s → `SCR-MENU-01`; automatic → Menu when load completes. |
| Animations in / out | `ANM-UI-019-logo-in`, `ANM-UI-019-breathe`, `ANM-UI-019-spinner`; out `ANM-UI-019-fade-out`. |
| Sounds | `MUS-013-main` one-shot; `SFX-UI-009` on transition. |
| Back behaviour | None; window close exits app. |
| Edge cases | Load error → friendly recovery on `SCR-SYSTEM-01` after Menu; corrupted save loads backup or fresh save without blocking; rapid input ignored until 0.8 s. |
| Accessibility | Reduced motion: static logo and spinner icon plus Loading text. Sound-off: all text visible. 150% text: version wraps in bottom band. No flash. |
| Analytics | N/A — no telemetry (REQ-023). |

### `SCR-MENU-01` — Main menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Primary entry: continue/play, map, Echo Log, settings, credits, quit. |
| Requirement IDs | `REQ-005`, `REQ-019`, `REQ-020`, `REQ-022` |
| Preconditions | Splash complete. |
| Layout | Background `AST-SPLASH-001` with dim 35%; top-left `AST-LOGO-001` at 360 px; right-side vertical stack of 5 primary/secondary buttons; lower-left save summary "Chapter X · Stars n/48 · Echoes n/12"; bottom bar version and privacy notice link (plain text, no external auto-open). |
| Elements | `AST-UI-001`, `AST-UI-002`, `AST-UI-003`, `AST-UI-024` Echo Log icon, `AST-UI-023` Settings icon, `AST-UI-026` lock, `AST-UI-027` check. Buttons: Continue (largest, primary), New Game, Echo Log, Settings, Credits, Quit. |
| States | Continue disabled when no save; Echo Log available with undiscovered entries hidden; New Game shows confirm if a save exists; save summary updates from save. |
| Actions | Continue → `SCR-MAP-01` focused on next level; New Game → confirm on `SCR-SYSTEM-01` → new save → `SCR-STORY-01` intro or `SCR-MAP-01` (tutorial starts via LVL-01-01 intro); Echo Log → `SCR-ECHO-LOG-01`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Quit → confirm `SCR-SYSTEM-01` → close app. |
| Animations in / out | In `ANM-UI-019-fade-in`; buttons `ANM-UI-001/002` states; out `ANM-UI-019-fade-out`. |
| Sounds | `MUS-001` loop; `SFX-UI-001` confirm; `SFX-UI-002` back; `SFX-UI-010` locked. |
| Back behaviour | Esc/B opens Quit confirmation. |
| Edge cases | No save → Continue disabled with lock icon and label "No journey yet"; rapid Confirm debounced; save recovery notice appears once via `SCR-SYSTEM-01`. |
| Accessibility | Focus starts on Continue (or New Game if no save); 4 primary actions max in stack plus Credits/Quit in secondary row; all labels via keys; 48x48 targets; reduced motion disables button idle drift; sound-off path works. |
| Analytics | N/A — no telemetry. |

### `SCR-MAP-01` — World and chapter map

| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Choose an unlocked chapter level, see stars and optional Memory Echoes, and launch next level. |
| Requirement IDs | `REQ-009`, `REQ-013`, `REQ-019`, `REQ-020` |
| Preconditions | Save loaded; at least splash/menu visited. |
| Layout | Full-bleed `AST-MAP-000` world map; chapter tab strip top-centre (`AST-UI-006`); chapter backdrop `AST-MAP-001..004` in centre panel; 4 level-node medallions per chapter on the gold path (96 px display); selected-node detail card right (`AST-UI-004`); buttons bottom-right: Play Level (primary), Echo Log (secondary), Back. Top-left shows save summary. |
| Elements | `AST-MAP-000..004`, `AST-UI-012` node medallions, `AST-UI-006` tabs, `AST-UI-004` detail card, `AST-UI-001/002`, `AST-UI-009` star bar, `AST-UI-031` star icon, `AST-UI-024` Echo Log, `AST-UI-011` optional chip, restoration overlays `AST-WORLD-001..008` when earned. |
| States | Node `locked`, `available`, `current`, `completed`, `gold-star`; chapter locked/available/completed; chapter map restored or unrestored; no selection vs selected. |
| Actions | Click/confirm unlocked node → `SCR-LEVEL-INTRO-01`; Play Level with selection → Level Intro; locked node → locked nudge + reason "Finish [previous level]"; chapter tab click/Q/E/LB/RB → switch chapter; Echo Log → `SCR-ECHO-LOG-01`; Back → `SCR-MENU-01`. |
| Animations in / out | `ANM-UI-009-node-idle`, `-node-locked`, `-node-unlock`, `-path-draw`, `-avatar-move`; `ANM-UI-006-tab-select`; in `ANM-UI-019-fade-in`; out fade. |
| Sounds | `MUS-002`; `SFX-UI-001`, `SFX-UI-008`, `SFX-UI-010`, `SFX-UI-004`. |
| Back behaviour | Esc/B → `SCR-MENU-01`. |
| Edge cases | No completed levels → only LVL-01-01 available, others locked with reason; chapter tab for locked chapter shows lock and requirement; restored map reloads correctly; long localized titles wrap in detail card; selecting with keyboard keeps focus synced. |
| Accessibility | Node state conveyed by icon (lock/arc/beacon/check/star) and label, not colour alone; chapter tabs focusable; star count shown numerically; reduced motion disables path draw and avatar hop; high contrast outlines nodes. |
| Analytics | N/A — no telemetry. |

### `SCR-LEVEL-INTRO-01` — Pre-level goal preview

| Field | Content |
|---|---|
| Screen ID | `SCR-LEVEL-INTRO-01` |
| Purpose | Preview exact goal, seals, par, optional echoes and restoration before play; start level. |
| Requirement IDs | `REQ-007`, `REQ-010`, `REQ-019`, `REQ-020` |
| Preconditions | Level selected and unlocked. |
| Layout | Background = chapter plate with gentle push-in; centered modal `AST-UI-005` (modal variant) 1024x760; header level title + chapter label; middle: goal line, seal count with pip icon, par shots, optional echo count with icon, restoration preview label if any; bottom: controls hint glyphs, Begin (primary), Back (secondary). |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-009` star/pip, `AST-UI-031` star, `AST-UI-011` optional chip, `AST-UI-038` prompt glyph sheet. |
| States | First visit; replay (shows best stars/shots); fresh; restored overlay preview if milestone already done. |
| Actions | Begin/Enter/A → `SCR-GAME-01` with fade; Back/Esc/B → `SCR-MAP-01`; click outside modal does nothing. |
| Animations in / out | `ANM-CAM-002-intro-push`, `ANM-UI-005-modal-in`, `ANM-UI-004-card-in`; out `ANM-UI-005-modal-out`. |
| Sounds | `MUS-003..006` low/start fade; `SFX-UI-004` card; `SFX-UI-001` Begin; `SFX-UI-002` Back. |
| Back behaviour | Returns to `SCR-MAP-01` with same node focused. |
| Edge cases | Final level button label "Begin Finale"; level with 0 optional echoes hides optional row or shows "None"; long titles wrap; skipping story before intro returns here. |
| Accessibility | Goal text plain language; numeric par and optional count; modal focus trapped with Begin/Back; reduced motion uses static background; sound-off all text; 150% text scrolls within modal if needed. |
| Analytics | N/A — no telemetry. |

### `SCR-GAME-01` — Gameplay HUD

| Field | Content |
|---|---|
| Screen ID | `SCR-GAME-01` |
| Purpose | Core playfield and HUD: aim, launch, bounce, seals, Echo Ring, objective, shots. |
| Requirement IDs | `REQ-001`..`REQ-009`, `REQ-019`, `REQ-020`, `REQ-033` |
| Preconditions | Level started from intro. |
| Layout | Playfield fills 1920x1080 with 64 px HUD safe margin. Top-left: shot pips + "Shots 4 / 6" + par label. Top-centre: objective strip with seal medallions and pips, optional echo chip. Top-right: Echo Ring HUD 2 slots, optional count `n/1`, Hint icon button, Pause icon button. Bottom-left: aim/power readout ("Aim 32° · Power 60%") and control hint line. Foreground overlays never cover Bobo, aim arc, first impact point or HUD. |
| Elements | `AST-UI-009` progress/stars, `AST-UI-010` Echo Ring, `AST-UI-011` token chips, `AST-UI-019` trajectory reticle, `AST-UI-020` hint icon, `AST-UI-022` pause icon, `AST-UI-042` perch marker, `AST-GP-001..015` world objects, `AST-CHAR-001`, `AST-VFX-*`, `AST-UI-038` prompt glyphs. |
| States | `REST`, `AIM`, `FLIGHT`, `SETTLE`, `ECHO_OPEN` (dimmed behind overlay), plus paused/story overlays. Echo Ring states empty/one/full/compound-ready; Goal Well dormant/active. |
| Actions | All gameplay controls (`CTRL-01..12`): aim/power/launch/cancel, Echo Wheel, recall, hint, extended preview, pause, reset (hold). HUD Hint → `SCR-HINT-01`; Pause → `SCR-PAUSE-01`; Goal → `SCR-SOLVED-01`; out-of-shots → `SCR-RETRY-01`. |
| Animations in / out | `ANM-CAM-001-aim-focus`, `ANM-CH-001-*`, `ANM-GP-*`, `ANM-VFX-*`, `ANM-UI-010-*`, `ANM-UI-012-*`, `ANM-UI-017-*`; out `ANM-UI-019-fade-out` on exit. |
| Sounds | Level `MUS-003..006`, `MUS-008` adaptive; `SFX-GP-*`, `SFX-CHAR-001-*`, material SFX, `SFX-UI-001/002/003`. |
| Back behaviour | Esc/Start opens `SCR-PAUSE-01`; Back with Echo Wheel/Hint open closes that overlay first. |
| Edge cases | Rapid launch presses ignored after first; input during flight cannot launch; Echo Wheel cannot open in flight; focus loss pauses; gamepad disconnect pauses and shows reconnect via `SCR-SYSTEM-01`; window resize reflows HUD; out-of-bounds recall shows toast; closed bridge blocks passage; ring full shows toast after settle, not mid-flight. |
| Accessibility | First impact marker always visible; extended preview hold Alt/RT; materials have pattern + icon; seal state by pips + check; Echo Ring by slot fill + count; keyboard-only and gamepad-only playable; sound-off substitutes in SFX table; reduced motion removes shake/zoom/parallax/particles but keeps static reticles and outlines; high contrast mode outlines Bobo, seals, surfaces and reticle; haptics off by default. |
| Analytics | N/A — no telemetry. |

### `SCR-ECHO-01` — Echo Wheel overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-ECHO-01` |
| Purpose | Inspect stored echoes, drop a token, replay a Launch/Mechanism echo, or fuse two Launch echoes. |
| Requirement IDs | `REQ-004`..`REQ-006`, `REQ-033` |
| Preconditions | Bobo is at rest in `SCR-GAME-01`; Q/Tab or gamepad Y opens. |
| Layout | Centered modal frame `AST-UI-014` 960x720 over world dimmed 65%; two token bays left/right with `AST-UI-011` chips; centre fuse recess; detail panel below with kind, vector/matching target and reason text; bottom action row: Replay / Launch (primary), Fuse & Launch (primary when valid pair), Drop Token (secondary), Close (secondary). Prompt glyphs bottom-left. |
| Elements | `AST-UI-014`, `AST-UI-011`, `AST-UI-010`, `AST-UI-028` capture icon, `AST-UI-029` replay icon, `AST-UI-030` compound icon, `AST-UI-001/002`, `AST-UI-038`. |
| States | Empty (no tokens, all actions disabled with "No echoes stored"); one token; two tokens; selecting; fuse-valid; fuse-invalid; wrong cradle/out of shots; mechanism socket valid. |
| Actions | Select bay 1/2; `Replay`/`Launch` → validated Launch Echo replay or Mechanism Echo replay → close to gameplay; `Fuse & Launch` → `ANM-GP-021-compound-fuse` → close; `Drop Token` → removes selected token, stays open; Close/B/Esc → gameplay; disabled tap → reason text + `SFX-GP-022`. |
| Animations in / out | `ANM-UI-011-wheel-open`, `-wheel-select`, `-fuse-valid`, `-fuse-invalid`, `-wheel-close`; `ANM-GP-021-compound-fuse`; `ANM-UI-005-modal-in`. |
| Sounds | `SFX-GP-012` open, `SFX-GP-013` select, `SFX-GP-014/016` replay, `SFX-GP-015` fuse, `SFX-GP-022` invalid, `SFX-UI-002` close. |
| Back behaviour | Closes overlay and restores focus to HUD/gameplay; no token or shot spent. |
| Edge cases | Opening away from cradle/socket still allows inspect/drop; all replay/fuse actions disabled with explicit reason; two Mechanism echoes cannot fuse; two Launch echoes at a node with no cradle cannot fuse with reason "Needs an Echo Cradle"; ring never auto-drops; rapid confirm debounced 300 ms. |
| Accessibility | Each token has icon + pattern + text kind; valid/invalid shown by check/cross and text; focus trapped inside modal until close; keyboard/gamepad/mouse parity; 150% text wraps in detail area; reduced motion uses static fuse result; sound-off shows all reasons as text. |
| Analytics | N/A — no telemetry. |

### `SCR-PAUSE-01` — Pause menu

| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Safe stop during play: resume, restart, hint, story log, settings, quit to map/desktop. |
| Requirement IDs | `REQ-012`, `REQ-019`, `REQ-020` |
| Preconditions | Paused from gameplay, story or focus loss. |
| Layout | Left-side panel `AST-UI-005` (panel variant) 520x760 over dimmed 55% world; title "Paused"; level name and "Attempt in progress" note; buttons stacked: Resume (primary), Restart Level, Hint, Story Log, Settings, Quit to Map, Quit to Desktop. |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-021` reset icon, `AST-UI-020` hint icon, `AST-UI-024` Echo Log, `AST-UI-023` Settings. |
| States | In-flight vs at-rest; mid-attempt (shots spent) vs clean start; focus-loss auto-pause. |
| Actions | Resume → previous state; Restart Level → confirm if shots spent (or immediate when none) → clean reset `REST`; Hint → `SCR-HINT-01`; Story Log → `SCR-ECHO-LOG-01` Story tab; Settings → `SCR-SETTINGS-01`; Quit to Map → `SCR-SYSTEM-01` confirm if attempt started; Quit to Desktop → confirm; Back → Resume. |
| Animations in / out | `ANM-UI-021-pause-in`, `ANM-UI-021-pause-out`; background dim 180 ms. |
| Sounds | `SFX-UI-013` open/close; music ducks -8 dB; `SFX-UI-001/002`. |
| Back behaviour | Esc/B/Start resumes to previous state. |
| Edge cases | Pausing in flight freezes simulation exactly; restarting in flight confirms; focus loss opens same panel once; rapid toggle debounced; story overlay pause resumes same line. |
| Accessibility | Resume gets initial focus; full keyboard/gamepad navigation; reduced motion uses fade instead of slide; labels clear without colour; 150% text fits in two-column if needed. |
| Analytics | N/A — no telemetry. |

### `SCR-HINT-01` — Hint panel

| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Give a free, three-tier hint derived from the canonical solution without auto-applying it. |
| Requirement IDs | `REQ-011`, `REQ-019`, `REQ-020` |
| Preconditions | Bobo at rest; opened from HUD/H key/hold LB or Retry card or Pause. |
| Layout | Right-side panel `AST-UI-013` 560x600; header "Hint" with `AST-UI-020`; tier pills 1-3 top-right; body text (2-4 short lines); target highlight in world behind; bottom buttons: Next Tier (primary until tier 3), Close (secondary); footer "Free · unlimited". |
| Elements | `AST-UI-013`, `AST-UI-020`, `AST-UI-040` highlight ring, `AST-UI-039` hand, `AST-UI-001/002`. |
| States | Tier 1, tier 2, tier 3 (exact ghost aim/power preview), unavailable during flight, auto-assist offer state. |
| Actions | Next Tier → next canonical hint; Close/Back → gameplay; drag/click outside does nothing; tier 3 shows ghost reticle and arc from canonical solution, not applied automatically. |
| Animations in / out | `ANM-UI-013-hint-in`, `ANM-UI-013-hint-out`, `ANM-UI-013-target-ring`, `ANM-UI-017-arrow-bounce`; ghost reticle static line. |
| Sounds | `SFX-UI-003`; `SFX-UI-002` close. |
| Back behaviour | Closes panel and target ring; no state change. |
| Edge cases | Hint unavailable in flight → disabled with reason; if the level is already solved, show "Level complete"; auto-assist offer appears after 3 fails via Retry card, not mid-play; hint text always matches canonical next action. |
| Accessibility | Hint text plain language and mirrored by target ring + text label; no colour-only target; reduced motion uses static ring; sound-off text only; tier ghost can be read as numeric angle/power. |
| Analytics | N/A — no telemetry. |

### `SCR-SOLVED-01` — Level solved card

| Field | Content |
|---|---|
| Screen ID | `SCR-SOLVED-01` |
| Purpose | Close a level with warm payoff, exact stars/stats, save confirmation and next step. |
| Requirement IDs | `REQ-007`, `REQ-008`, `REQ-019`, `REQ-020` |
| Preconditions | Goal Well completion latched. |
| Layout | Centered `AST-UI-017` solved card 860x760 over world; top medallion check; title "Level Solved"; three large stars; stat rows: "Shots used N (par P)", "Optional echoes K of L"; "Progress saved" toast top-right; buttons: Continue (primary; label "Continue to Choice" on LVL-04-04, otherwise "Continue"), Replay (secondary), Back to Map. Story teaser line "Next: [level title]" when not final. |
| Elements | `AST-UI-017`, `AST-UI-009` star bar, `AST-UI-031` star, `AST-UI-016` toast, `AST-UI-027` check, `AST-UI-001/002`, `AST-VFX-005`, `AST-CHAR-001`. |
| States | Stars 1/2/3; optional unlocked row; final level variant; save failed variant (shows `SCR-SYSTEM-01` after card closes, never claims saved if write failed). |
| Actions | Continue/Enter/A → if `storyAfter` exists `SCR-STORY-01`; else if restoration `RESTORE` presentation on Map; else if final level `SCR-CHOICE-01`; else `SCR-MAP-01` next node; Replay → clean restart `REST`; Back to Map → Map. |
| Animations in / out | `ANM-UI-015-solved-in`, `ANM-UI-015-stars-count`, `ANM-UI-015-count-up`, `ANM-VFX-005-step5`, `ANM-CH-001-celebrate`; `ANM-UI-005-toast-in`. |
| Sounds | 200 ms quiet dip then `SFX-WIN-001`; `SFX-UI-011` counts; `SFX-UI-004` save tick; `SFX-UI-001`. |
| Back behaviour | Back/Esc/B → Map (after save; if story is pending, mark story as skippable and queue restoration state before Map). |
| Edge cases | Goal on last shot still shows Solved, not Retry; save failure shows recovery dialog and does not display "Progress saved"; rapid Continue debounced; story after level plays only once per solve unless replayed from Echo Log. |
| Accessibility | Star count also written as text "3 of 3 stars"; stats numeric; static reduced-motion card with final numbers; sound-off works; 150% text wraps; focus on Continue. |
| Analytics | N/A — no telemetry. |

### `SCR-RETRY-01` — Out of shots / retry card

| Field | Content |
|---|---|
| Screen ID | `SCR-RETRY-01` |
| Purpose | Kind recovery when shots run out: exact stats, free Retry, free Hint, Map. |
| Requirement IDs | `REQ-007`, `REQ-012`, `REQ-019`, `REQ-020` |
| Preconditions | `shotsRemaining == 0`, level incomplete, Bobo settled or recalled. |
| Layout | Centered `AST-UI-018` retry card 640x512 over dimmed world; comet icon; title "Out of Pulse"; copy "No harm done — the station remembers your route."; exact stats "Shots used N of M", "Seals lit X of Y", "Optional echoes K of L"; optional auto-assist offer block after 3 fails; buttons: Retry (primary), Show Hint, Back to Map. |
| Elements | `AST-UI-018`, `AST-UI-021` reset icon, `AST-UI-020` hint icon, `AST-UI-001/002`. |
| States | Default; auto-assist offer visible with choices "Show first-shot guide", "Turn on extended preview for this level", "No thanks"; final state with offer dismissed. |
| Actions | Retry/Enter/A → clean `REST` (under 0.8 s); Show Hint → `SCR-HINT-01` over frozen card; Back to Map → Map; auto-assist accept sets ghost or preview for this level only, decline closes offer without nag. |
| Animations in / out | `ANM-UI-016-retry-in`, `ANM-UI-016-retry-out`, `ANM-CH-001-softsad`. |
| Sounds | `SFX-WIN-002` gentle two-note comfort; `SFX-UI-001/002/003`. |
| Back behaviour | Acts as Retry (primary). |
| Edge cases | Out of shots on a level with 0 optional echoes hides optional row; Retry clears assist ghost; Map discard does not lose Echo Log; no ad, purchase or interstitial path exists. |
| Accessibility | Plain language, no red flash or harsh sound; focus on Retry; stats numeric; reduced motion static card; keyboard/gamepad/mouse; sound-off all text. |
| Analytics | N/A — no telemetry. |

### `SCR-STORY-01` — Story beat overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Deliver a skippable two-line story beat with portrait, caption text and clear advance/skip. |
| Requirement IDs | `REQ-015`, `REQ-018`, `REQ-019`, `REQ-020` |
| Preconditions | Called before/after mapped level, chapter entry or ending. |
| Layout | Letterbox bars top/bottom; `AST-UI-015` banner bottom-centre 1180x300; portrait `AST-PORTRAIT-001..004` left 300x360; speaker name label; two text lines with 34 px body at 1080p; two progress dots; buttons/controls: Advance (Enter/Space/A/click), Skip (Esc/B/Skip button) bottom-right; no timer. |
| Elements | `AST-UI-015`, `AST-PORTRAIT-001..004`, `AST-UI-001/002` small buttons, `AST-UI-025` close/skip icon, `AST-UI-038` prompt glyphs. |
| States | Line 1 of 2; line 2 of 2; beat done; skipped; replay from Echo Log (same layout, no auto-advance). |
| Actions | Advance/click → next line or end; Skip → end beat immediately, mark seen; End → callback (level intro, solved handoff, restoration or choice). |
| Animations in / out | `ANM-UI-014-story-in`, `ANM-UI-014-story-advance`, `ANM-UI-014-story-skip`, `ANM-UI-014-story-out`; portrait fade. |
| Sounds | `SFX-UI-005` advance, `SFX-UI-014` skip; `MUS-009` for Nim confession beats, `MUS-007` for optional vignettes, chapter track otherwise; music ducks -6 dB. |
| Back behaviour | Esc/B skips this beat and marks it seen; never blocks gameplay. |
| Edge cases | Rapid click debounced 350 ms; skip during line 1 ends whole beat; missing portrait (Warden echo) shows a `AST-GP-007`? No — use `AST-PORTRAIT-004` for Warden echo with speaker "Warden's echo"; long lines wrap up to two lines checked by validator; pause not available inside story (it is a modal with Skip). |
| Accessibility | Text is the caption; portrait has alternative speaker name; reduced motion instant banner; sound-off complete; 150% text uses taller banner with scroll-free wrap; advance/skip keyboard and gamepad accessible. |
| Analytics | N/A — no telemetry. |

### `SCR-ECHO-LOG-01` — Echo Log (Collection / Story / Endings)

| Field | Content |
|---|---|
| Screen ID | `SCR-ECHO-LOG-01` |
| Purpose | Review discovered Memory Echoes, replay story beats and revisit endings after completion. |
| Requirement IDs | `REQ-009`, `REQ-015`, `REQ-016`, `REQ-019`, `REQ-020` |
| Preconditions | Accessible from Menu, Map, Pause; collection populated from save. |
| Layout | Header "Echo Log" + counter `n/12`; tab strip `Collection`, `Story`, `Endings`; left 4x3 grid of 12 cards (discovered show `AST-ECHO-001..012`, undiscovered show lock silhouette); right detail panel with title, level source, vignette text, optional "Replay story beat" or "Revisit choice"; Back button. |
| Elements | `AST-UI-006` tabs, `AST-UI-004` cards, `AST-UI-026` lock, `AST-ECHO-001..012`, `AST-UI-001/002/003`, `AST-PORTRAIT-001..004` in Story tab. |
| States | Empty (0/12; cards locked, no spoilers); partial; complete 12/12; Story tab skipped/seen beats; Endings tab no ending yet / chosen ending / both seen. |
| Actions | Select card → detail updates; Story tab → list of 24 beats, select → `SCR-STORY-01` replay; Endings tab → show chosen ending, button Revisit Choice (after completion) → `SCR-CHOICE-01`; Back → caller (Menu/Map/Pause). |
| Animations in / out | `ANM-UI-004-card-in`, `ANM-UI-004-card-select`, `ANM-UI-006-tab-select`, `ANM-UI-019-fade-in`; out `ANM-UI-019-fade-out`. |
| Sounds | `MUS-002`; `MUS-007` when viewing a vignette; `SFX-UI-008`, `SFX-UI-001/002`, `SFX-UI-010`. |
| Back behaviour | Returns to caller screen with focus restored. |
| Edge cases | 0 echoes → no spoilers, `0/12`; selecting locked card → lock nudge + "Find this Memory Echo in LVL-02-02"; Story tab includes skipped beats; quick tab switching debounced; revisit choice only after endingChosen not null. |
| Accessibility | Selected card has border + check + text; no colour-only discovered state; grid is keyboard/gamepad navigable with 48x48 cards; text wraps at 150%; reduced motion static vignettes; sound-off reading works. |
| Analytics | N/A — no telemetry. |

### `SCR-SETTINGS-01` — Settings and accessibility

| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | Adjust audio, display, accessibility, controls and save data; replay tutorial; view privacy summary. |
| Requirement IDs | `REQ-018`, `REQ-019`, `REQ-020`, `REQ-021` |
| Preconditions | Opened from Menu or Pause. |
| Layout | Centered modal `AST-UI-005` 1200x820; tab strip top-left (`Audio`, `Display`, `Accessibility`, `Controls`, `Data`); scrollable content column with rows; right summary column explaining current tab; bottom buttons Close (primary) and Reset to Defaults (secondary, confirm). |
| Elements | `AST-UI-005`, `AST-UI-006` tabs, `AST-UI-007` toggles, `AST-UI-008` sliders, `AST-UI-004` row background, `AST-UI-033..037` icons, `AST-UI-001/002`. |
| States | Default values; changed values (apply immediately); unsaved vs saved (autosave); disabled control (not applicable); confirm reset; focus ring. |
| Actions | Audio tab: Master/Music/SFX sliders, Haptics toggle (default Off). Display tab: Fullscreen/Windowed, VSync toggle, resolution preset. Accessibility tab: Reduced Motion, High Contrast, Colourblind palette (Off / Protanopia / Deuteranopia / Tritanopia), Text Scale 100/125/150%, Extended Preview default (Off/On), Captions (always on, toggle locked On). Controls tab: Input prompts Auto/Keyboard/Gamepad, Aim sensitivity slider 0.5-2.0, Replay Tutorial, Story Log. Data tab: Reset Save (confirm), privacy summary and support contact (plain text, no auto-open). Close/Back. |
| Animations in / out | `ANM-UI-005-modal-in`, `ANM-UI-007-toggle-on/off`, `ANM-UI-008-slider-step`, `ANM-UI-006-tab-select`, `ANM-UI-022-setting-apply`, `ANM-UI-005-modal-out`. |
| Sounds | `SFX-UI-006` toggle, `SFX-UI-007` slider, `SFX-UI-008` tab, `SFX-UI-006` setting apply, `SFX-UI-002` close, `SFX-UI-001` confirm. |
| Back behaviour | Closes Settings; returns to Menu or Pause with focus restored to the Settings entry. |
| Edge cases | Reset Save asks confirmation and keeps settings; Replay Tutorial resets tutorial flags only; colourblind palette applies instantly to gameplay tokens without restarting; rapid slider drags debounce saves to 0.5 s; long translated labels wrap; no network needed. |
| Accessibility | Every row has keyboard/gamepad focus, label, current value and On/Off text plus icon; sliders adjustable in 5% steps; toggles show check/cross; 150% text reflows; screen reader labels and state announcements. |
| Analytics | N/A — no telemetry. |

### `SCR-CREDITS-01` — Credits and licences

| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Credit the team, fonts, tools and licences; link back to Menu. |
| Requirement IDs | `REQ-019`, `REQ-020`, `REQ-032` |
| Preconditions | Opened from Menu or Epilogue; no purchase or external-link requirement. |
| Layout | Deep navy background with soft gold halo (`AST-VFX-006` static); centered credits column 900 px wide with manual scroll (mouse wheel/arrow/gamepad); licence section listing fonts and audio sources; bottom buttons Back to Menu (primary) and Close (secondary). |
| Elements | Full-bleed screen using `AST-VFX-006` static halo, `AST-UI-001/002` buttons; all copy via localization keys; `AST-FONT-001/002` attribution text. |
| States | Scroll top; scrolled; end; from Menu vs from Epilogue (Back label "Return to Map" in latter). |
| Actions | Scroll; Back → caller; no auto-scrolling forever; no automatic external browser opening. |
| Animations in / out | `ANM-UI-019-fade-in`, `ANM-UI-019-fade-out`; credits scroll optional under manual control, reduced motion disables auto-scroll. |
| Sounds | `MUS-012`; `SFX-UI-002`. |
| Back behaviour | Returns to caller (Menu or Epilogue). |
| Edge cases | Long licence list scrolls; no external links required; reduced motion manual-only; no trackers or analytics. |
| Accessibility | Scrollable with keyboard/gamepad/mouse; readable body size and contrast; no flashing; reduced motion static. |
| Analytics | N/A — no telemetry. |

### `SCR-CHOICE-01` — Final choice

| Field | Content |
|---|---|
| Screen ID | `SCR-CHOICE-01` |
| Purpose | Choose between two equally available, unranked ways to restore the Pulse. |
| Requirement IDs | `REQ-016`, `REQ-019`, `REQ-020` |
| Preconditions | `LVL-04-04` completed and `STB-024` seen; or revisit from Echo Log → Endings after completion. |
| Layout | Dawn chamber background `AST-BG-C4-FAR`, `AST-BG-C4-MID`, `AST-BG-C4-NEAR`, `AST-BG-C4-FG`; title "Set the Last Rebound"; two choice cards built from `AST-UI-004` card plates enlarged to 520x640: card A "Open the Pulse" with `AST-UI-028` spiral icon, card B "Set the Bounded Pulse" with `AST-UI-030` linked-ring icon; each shows preview text and risk note; no ranking, stars or locks; bottom buttons: Confirm Choice (primary, enabled after selection), Back (secondary). |
| Elements | `AST-UI-004` card plates, `AST-UI-028` and `AST-UI-030` card icons, `AST-UI-027` check, `AST-UI-001/002`, portraits `AST-PORTRAIT-001..004`. |
| States | No selection; card A selected; card B selected; confirm dialog; revisiting with previous ending marked "Current ending" (not "best"). |
| Actions | Select card → preview + check; Confirm → `SCR-SYSTEM-01` confirm dialog ("Set the Open Pulse? You can revisit this choice later.") → `SCR-EPILOGUE-01`; Back → Echo Log Endings or caller (if first time, returns to Map with choice pending; can resume from Echo Log > Endings). |
| Animations in / out | `ANM-UI-020-choice-in`, `-choice-select`, `-choice-confirm`, `ANM-UI-005-modal-in/out` for confirm. |
| Sounds | `MUS-010` `choice_pad` layer; `SFX-UI-012` select/confirm; `SFX-UI-001/002`. |
| Back behaviour | Back cancels selection; if confirmed, ending is saved and `SCR-EPILOGUE-01` opens. |
| Edge cases | Both cards enabled on first completion; no optional-echo gate; previous ending shown as "Current" only; confirm required twice (select then confirm dialog); double click debounced. |
| Accessibility | Cards equal size and contrast; selected state by border + check + text; keyboard/gamepad focus; reduced motion fade only; captions are the card text; 150% wraps; sound-off complete. |
| Analytics | N/A — no telemetry. |

### `SCR-EPILOGUE-01` — Epilogue and ending

| Field | Content |
|---|---|
| Screen ID | `SCR-EPILOGUE-01` |
| Purpose | Show the chosen ending warmly and close the story with dignity. |
| Requirement IDs | `REQ-016`, `REQ-019`, `REQ-020` |
| Preconditions | Ending confirmed on `SCR-CHOICE-01`. |
| Layout | Full-bleed `AST-EPI-001` or `AST-EPI-002`; title and two lines lower-left on `AST-UI-015` ending banner; buttons bottom-right: View Credits (primary), Return to Map (secondary), Revisit Choice (secondary after first view). |
| Elements | `AST-EPI-001/002`, `AST-UI-015`, `AST-UI-001/002`, `AST-VFX-006`. |
| States | Ending 01; Ending 02; revisited ending (no first-time burst after 3 s). |
| Actions | View Credits → `SCR-CREDITS-01` (Back returns here); Return to Map → `SCR-MAP-01` with all chapters restored; Revisit Choice → `SCR-CHOICE-01`. |
| Animations in / out | `ANM-UI-014-story-in`, `ANM-VFX-006-step6`, `ANM-UI-019-fade-in`; out fade. |
| Sounds | 200 ms quiet dip; `SFX-WIN-003`; `MUS-011`; `SFX-UI-001/002`. |
| Back behaviour | Back returns to Map; does not undo the chosen ending. |
| Edge cases | Both endings accessible; changing ending updates `endingChosen` only after confirm; no ending rank; quick Revisit double click debounced. |
| Accessibility | Text is captioned in large readable body; static illustration in reduced motion; sound-off complete; keyboard/gamepad navigation; 150% text wraps in lower band. |
| Analytics | N/A — no telemetry. |

### `SCR-SYSTEM-01` — Generic confirm / error / recovery dialog

| Field | Content |
|---|---|
| Screen ID | `SCR-SYSTEM-01` |
| Purpose | One friendly modal for confirmations, save recovery, storage error, input disconnect and ending confirm. |
| Requirement IDs | `REQ-012`, `REQ-018`, `REQ-019`, `REQ-020` |
| Preconditions | Any caller needing a confirmation or recovery notice. |
| Layout | Centered `AST-UI-005` modal 640x420; icon area left 64 px; title; one to three lines of plain-language copy; two buttons: safe/default action (primary) and cancel/alternate (secondary). No raw error codes. |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-025` close icon where cancel applies, `AST-UI-032` void warning for storage/input recovery, `AST-UI-027` check. |
| States | Confirm New Game (overwrite save); Confirm Quit Attempt; Confirm Reset Save; Confirm Ending; Save Recovered; Storage Error; Gamepad Disconnected. |
| Actions | Primary confirm → callback; secondary cancel → caller state; gamepad disconnect primary "Reconnect" retries; storage error primary "Continue without saving" (only when technically safe) or "Retry". |
| Animations in / out | `ANM-UI-005-modal-in`, `ANM-UI-005-modal-out`. |
| Sounds | `SFX-UI-001` confirm, `SFX-UI-002` cancel; no harsh error buzzer. |
| Back behaviour | Back selects cancel / safe default. |
| Edge cases | Rapid Enter cannot trigger twice; Save Recovered never appears during gameplay (queued to next menu); Gamepad Disconnected pauses first; copy never exposes stack traces. |
| Accessibility | Initial focus on safe default (Cancel/Stay/Retry); message plain language; title + body via screen reader; reduced motion fade; 150% wraps. |
| Analytics | N/A — no telemetry. |

## 3. System UI rules

- **Main menu:** Continue is the largest button and gets initial focus; 4 primary actions in the main stack plus Credits and Quit in a secondary row; Settings/Echo Log reachable in one place; save summary shows next level/stars/echoes with no daily nag; no store, ad, consent or purchase surface exists.
- **Back/navigation:** top popup closes first; gameplay Back opens Pause; modal focus trapped until closed; focus returns to the invoking control.
- **Rapid taps:** 300 ms debounce on navigation/confirm/replay/fuse/ending; 100 ms on launch; 350 ms on story advance; idempotent actions never double-spend tokens or stars.
- **Lifecycle:** Pause on focus loss, call or alt-tab; duck/mute audio; freeze simulation and overlays; resume cleanly. Save progress after solved card, settings change, story seen and ending.
- **Popup/system rules:**

| Popup / system | Rule |
|---|---|
| Rate prompt | N/A — no rate prompt exists. |
| Consent / privacy | N/A — no analytics, ads or personal data collection; privacy summary is plain text in Settings/Data and Credits. |
| Parent gate | N/A — no purchases, external links, chat or data sharing. |
| Ad offers | N/A — no ads. |
| Offline/error | One generic `SCR-SYSTEM-01`; friendly plain language; Retry or Continue offline where possible; raw error codes never shown. |
| Rapid taps | Debounced as above; idempotent claims. |
| Toast/tooltip | Never blocks input; accessible announcement; auto-dismiss with reduced-motion respect (no slide). |

## 4. Visual identity and 2.5D look

The full art direction, five adjectives, six reference images, palette mood and 2.5D look rules live in `art-assets.md` sections 1-3. UI applies that system consistently:

- **Shape language:** rounded capsules and cards; 16 px button radius, 20 px card radius, 24-32 px modal radius; soft arcs and circular medallions for map nodes and Echo Ring.
- **Light and shadow:** top-left 45-degree key light on every plate, icon and card; soft drop shadow offset +6/+8 px, blur 14 px, 38% `#0B1522` on panels, lighter +4/+6 px at 30% on controls.
- **Depth stack tokens:** `ELEV-0` world plate (bevel 0, border 3 px, no shadow); `ELEV-1` controls/cards (bevel 6 px, border 4 px, shadow +4/+6 blur 8 at 30%); `ELEV-2` buttons/panels (bevel 8 px, border 4 px, shadow +6/+8 blur 12 at 35%); `ELEV-3` modals/solved/retry/toasts (bevel 12 px, border 5 px, shadow +10/+14 blur 20 at 40%). Values are owned by `art-assets.md` section 3 and not redefined per screen.
- **No flat final rectangles:** every panel, button, card, icon frame and popup uses gradient, highlight, lip and shadow; flat fills only in tiny glyphs and particles.
- **World progression:** each chapter has its own background palette and motifs (`CHAP-01` teal/cream station, `CHAP-02` turquoise/coral canyon, `CHAP-03` indigo/copper switchyard, `CHAP-04` rose/gold First Table); restoration overlays visibly change the map and chapter plates.

## 5. Colour tokens

| Token | Hex | Use | Verified contrast / non-colour rule |
|---|---|---|---|
| `COL-BG0` | `#102033` | Void, deepest panels | Cream text `#FFF8EC` 15.58:1; secondary text `#C9D6E2` 11.12:1 |
| `COL-BG1` | `#17324A` | Card and modal interiors | Cream text 12.50:1; secondary text 8.92:1 |
| `COL-SURFACE` | `#F6EBD8` | Light cards and story plates | Ink text `#162538` 13.12:1 |
| `COL-SURFACE2` | `#E7D6B8` | Secondary light surface | Ink text 10.85:1 |
| `COL-PRIMARY` | `#0F766E` | Primary buttons and map accents | Cream text `#FFF8EC` 5.18:1 |
| `COL-PRIMARY-HOVER` | `#155E5A` | Hover/darker primary | Cream text 7.15:1 |
| `COL-ACCENT` | `#D65A3A` | Rubber pattern, icon accents, non-text highlights | Icon only or with ink shape; never cream body text (3.70:1 with cream) |
| `COL-SECONDARY` | `#B9472F` | Secondary button face | Cream text `#FFF8EC` 4.97:1 |
| `COL-GOLD` | `#FFD36A` | Echoes, trajectories, reward light | Ink text `#162538` 10.90:1 |
| `COL-MINT` | `#5FD1B4` | Membrane, check states, mechanism echo | Ink text 8.31:1 |
| `COL-SKY` | `#8ED8F8` | Ice material, focus support | Ink text 9.83:1 |
| `COL-SLATE` | `#7C8794` | Stone material fills | Essential graphics with cream pattern 3.09:1; large/essential only |
| `COL-TEXT-LIGHT` | `#FFF8EC` | Text on dark/teal/secondary | Verified pairs above |
| `COL-TEXT-SOFT` | `#C9D6E2` | Secondary text on dark | 11.12:1 on `COL-BG0`, 8.92:1 on `COL-BG1` |
| `COL-TEXT-DARK` | `#162538` | Text on light/gold/mint/sky | 13.12:1 on cream, 10.90:1 on gold, 8.31:1 on mint, 9.83:1 on sky |
| `COL-SUCCESS` | `#3C9D6B` | Success icon/check accent | Paired with check icon and label; never sole signal |
| `COL-WARNING` | `#F4B942` | Warning icon fill | Ink text/icon 8.75:1; paired with triangle icon and text |
| `COL-ERROR` | `#B9472F` | Error icon/rim | Cream text 4.97:1; paired with cross/! icon and text |
| `COL-DISABLED` | `#6F7F8E` | Disabled fills | 50% desaturated; paired with lock glyph and "Disabled" text |
| `COL-FOCUS` | `#7FD3FF` | Focus ring | 7.96:1 on `COL-BG1`, 9.92:1 on `COL-BG0`; double cream inner ring |
| `COL-SELECTED` | `#FFD36A` | Selected border/underline | With check badge and raised face |
| `COL-PRESSED` | `#0B5C56` | Pressed primary face | Static down offset plus dimmed highlight |
| `COL-RUBBER` | `#D65A3A` | Rubber surface base | Double-chevron pattern in `AST-GP-001` plus material impact puff `AST-VFX-011-rubber` |
| `COL-STONE` | `#7C8794` | Stone surface base | Cream hexagon inlay + `AST-GP-002` |
| `COL-ICE` | `#8ED8F8` | Ice surface base | Diamond lattice + `AST-GP-003` |
| `COL-MEMBRANE` | `#5FD1B4` | Membrane surface base | Cream wave + brass rivets + `AST-GP-004` |
| `COL-ECHO` | `#FFD36A` | Echo capture/replay/fuse | Spiral/ring icons + token chips `AST-UI-011` |

**Colourblind variants:** Settings offers `Off`, `Protanopia`, `Deuteranopia`, `Tritanopia`; every variant preserves the pattern/icon backups above and is verified in simulation (TC-A11Y-001). High Contrast mode thickens outlines to 6 px, raises panel opacity and keeps the same icons. Reward-hit colours are owned by `reward-map.md` section 2 and are not redefined here.

## 6. Typography

| Role | Family | Licence | Fallback |
|---|---|---|---|
| Display | **Fredoka** (weights 600/700) | SIL OFL 1.1, proof pending in licence register (`LIC-001`) | Trebuchet MS, Arial, sans-serif |
| Body | **Atkinson Hyperlegible** (weights 400/700) | SIL OFL 1.1, proof pending in licence register (`LIC-002`) | Segoe UI, Arial, sans-serif |

**Type scale at 1920x1080 reference:**

| Style | Size / line height (px) | Weight | Use |
|---|---|---|---|
| Title | 64 / 72 | Fredoka 700 | Screen titles, ending title |
| Heading | 44 / 52 | Fredoka 600 | Card headings, chapter titles |
| Subheading | 32 / 40 | Fredoka 600 | Section labels, level title |
| Body | 24 / 34 | Atkinson 400 | Story lines, hint text, descriptions |
| Button | 28 / 36 | Fredoka 600 | Primary/secondary button labels |
| Caption | 20 / 28 | Atkinson 400 | Stat labels, version, control hints |
| Number / score | 40 / 48 | Fredoka 700 | Stars, shots, Echo count, par |

Minimum body text is 24 px at 1080p; Settings text scale options are 100%, 125% and 150% (body 36/51 px at 150%). Text expansion allowance is 30-40% for Latin-script translations; test with a fake-long German-style locale at 140%. Numbers use keyed formatting; no currency formatting exists. No text is baked into images except the logo wordmark in `AST-LOGO-001` and allowed keycap/gamepad symbols in `AST-UI-038`; all other strings use localization keys. English-only launch needs Latin Extended glyph coverage; RTL is not a launch requirement but containers are direction-agnostic.

## 7. Layout and resolution

- **Reference resolution:** 1920x1080 landscape; Canvas Scaler `Scale With Screen Size`, reference 1920x1080, match 0.5; safe-area root 64 px on 16:9, 48 px minimum on 21:9; no notch exists on PC but the safe root keeps overlays away from window chrome.
- **Supported aspect ratios:** 16:9 (1280x720, 1600x900, 1920x1080, 2560x1440), 16:10 (1920x1200), 21:9 (2560x1080); ultrawide widens background plates and keeps HUD pinned to safe corners; playfield camera widens horizontally up to 21:9 without changing physics scale.
- **Grid:** 8 px base spacing scale `4, 8, 12, 16, 24, 32, 48, 64`; panel padding 32 px, button horizontal padding 32 px, vertical 16 px; 48x48 px minimum interactive target at 1080p (56x56 for icon buttons in HUD); 8 px minimum spacing between adjacent targets.
- **Layout test matrix:** 1280x720, 1600x900, 1920x1080, 2560x1440, 2560x1080 ultrawide, 1920x1200 16:10; each at 100% and 150% text; fake-long strings at 140% (TC-UI-006, TC-LOC-001).

## 8. Components

All state animations are owned by `animation-audio.md`; sizes are logical pixels at 1080p. `N/A — no payment/consent system` applies to currency chip, purchase and parent-gate components (not included).

| Component | Size / depth | States required | Animation IDs | Sound IDs | Notes |
|---|---|---|---|---|---|
| Primary button | 420x96, `ELEV-2`, bevel 8 px | default, hover, focus, pressed, released, disabled, success | `ANM-UI-001-idle/hover/focus/pressed/released/disabled/success` | `SFX-UI-001`, `SFX-UI-010` | Travel 8 px, max 2 px overshoot; focus double ring. |
| Secondary button | 420x88, `ELEV-1`, bevel 6 px | default, hover, focus, pressed, released, disabled | `ANM-UI-002-*` | `SFX-UI-002`, `SFX-UI-010` | Travel 6 px; coral face `#B9472F`. |
| Icon button | 64x64, `ELEV-1`, bevel 6 px | default, hover, focus, pressed, disabled | `ANM-UI-003-*` | `SFX-UI-001`, `SFX-UI-010` | 64 px display; tooltip on hover/focus. |
| Toggle switch | 88x48, `ELEV-1`, bevel 4 px | off, on, focus, disabled | `ANM-UI-007-toggle-on/off` | `SFX-UI-006` | Knob + check/cross + On/Off label; never colour only. |
| Slider | 360x48 track, 40 px thumb | default, focus, dragging, disabled | `ANM-UI-008-slider-step` | `SFX-UI-007` | 5% steps; numeric value label. |
| Tab | 180x56, `ELEV-1`, bevel 6 px | default, focus, selected, disabled | `ANM-UI-006-tab-select` | `SFX-UI-008` | Selected raised 4 px with gold underline. |
| Card / list row | 768x120 (grid card 220x160), `ELEV-1`, bevel 6 px | default, focus, selected, disabled, completed | `ANM-UI-004-card-in/out/select` | `SFX-UI-001`, `SFX-UI-004` | Used for Echo Log cards, map detail, choice cards. |
| Modal / panel | 1024x760 modal, 640x600 panel, `ELEV-3` / `ELEV-2`, bevel 12 / 8 px | hidden, opening, open, closing | `ANM-UI-005-modal-in/out`, `-panel-in/out` | `SFX-UI-002` | Focus trap; dim 60%; Back closes. |
| Toast | 384x72, `ELEV-3`, bevel 8 px | default, error, hidden | `ANM-UI-005-toast-in/out` | `SFX-UI-004` | Top-right; non-blocking; auto-dismiss 4 s; reduced motion no slide. |
| Progress / star bar | 360x20 bar, 64 px stars | empty, partial, full; star-empty, star-filled | `ANM-UI-015-stars-count`, `ANM-UI-012-star-fill` | `SFX-UI-011` | Numeric labels accompany bar/stars. |
| Echo Ring HUD | 240x120 | empty, one, full, compound-ready | `ANM-UI-010-token-in/token-spend/full-pulse/compound-ready` | `SFX-GP-011`, `SFX-GP-014`, `SFX-GP-015` | Two slots with token kind icons and `n/2` count. |
| Echo token chip | 180x56, `ELEV-1`, bevel 4 px | launch, mechanism, compound, empty-slot, selected | `ANM-UI-011-wheel-select` | `SFX-GP-013` | Icon + pattern + text kind; never colour only. |
| Level node medallion | 96x96 display from 192 px source | locked, available, current, completed, gold-star | `ANM-UI-009-node-*` | `SFX-UI-001`, `SFX-UI-010`, `SFX-UI-004` | Icon states lock/arc/beacon/check/star. |
| Hint panel | 560x600, `ELEV-2`, bevel 8 px | tier1, tier2, tier3, unavailable | `ANM-UI-013-hint-in/out`, `-target-ring` | `SFX-UI-003` | Free label; tier pills; no purchase path. |
| Echo Wheel | 960x720, `ELEV-3`, bevel 12 px | idle, selecting, fuse-valid, fuse-invalid | `ANM-UI-011-wheel-open/close`, `-fuse-valid/invalid`, `ANM-GP-021-compound-fuse` | `SFX-GP-012..016`, `SFX-GP-022` | Two token bays, detail, reason text, actions. |
| Story banner | 1180x300, `ELEV-2`, bevel 8 px | story, chapter, ending; line 1/2; skipped | `ANM-UI-014-story-in/out/advance/skip` | `SFX-UI-005`, `SFX-UI-014` | Portrait recess left; two-line text area; Skip visible. |
| Solved card | 860x760, `ELEV-3`, bevel 12 px | solved, stars 1-3, count-up, saved, save-failed | `ANM-UI-015-*` | `SFX-WIN-001`, `SFX-UI-011`, `SFX-UI-004` | Exact stats; no fake claim. |
| Retry card | 640x512, `ELEV-3`, bevel 12 px | default, assist-offer, dismissed | `ANM-UI-016-retry-in/out` | `SFX-WIN-002` | Retry primary; kind copy; no purchase/ad. |
| Trajectory reticle / aim arc | 64 px reticle; 384 px dotted arc; 64 px impact marker | aim, valid, blocked, extended | `ANM-CAM-001-aim-focus`, `ANM-UI-019` static sheet, `ANM-UI-013-target-ring` | `SFX-GP-001` | First impact always; extended 3 segments optional. |
| Tutorial hand / highlight | 192x192 hand; 192x192 ring | hand idle/tap/drag; ring/cross | `ANM-UI-017-hand-point/arrow-bounce/wrong-nudge/focus-ring` | `SFX-UI-003`, `SFX-UI-005` | Text always accompanies; skippable. |
| Tooltip | 320x64, `ELEV-3`, bevel 6 px | hidden, shown | `ANM-UI-005-toast-in/out` | None | Appears after 500 ms hover/focus; non-blocking; accessible name. |
| Scrollable list | Viewport 900x560 | top, scrolling, end, empty | Manual scroll with smooth 160 ms; no bounce | `SFX-UI-007` per notch optional | Credits, Story list, Settings content; keyboard/gamepad/wheel. |
| Currency chip | N/A | N/A | N/A | N/A | No currency exists (DEC-016). |
| Consent toggle / parent gate input | N/A | N/A | N/A | N/A | No consent gate, purchase or external link exists. |

## 9. Icon and asset inventory

Complete asset rows and contract fields are in `art-assets.md` section 5 and [`data/asset-register.csv`](data/asset-register.csv); prompts are in `asset-engine.md`. Summary of what the UI uses:

- **Brand:** `AST-LOGO-001`, `AST-ICON-001`, `AST-SPLASH-001`.
- **Screens/backgrounds:** 16 chapter plates (from `AST-BG-C1-FAR` to `AST-BG-C4-FG`), 5 maps (`AST-MAP-000..004`), 8 restoration overlays (`AST-WORLD-001..008`), 2 endings (`AST-EPI-001/002`), 12 Echo Log vignettes (`AST-ECHO-001..012`).
- **Characters:** `AST-CHAR-001..004` render sheets and `AST-PORTRAIT-001..004` portraits.
- **Gameplay objects:** `AST-GP-001..015` with all state variants (surface straight/curve/bumper, pad idle/active, seal dormant/lit1/lit2, sources dormant/captured/drained, cradle/socket idle/active/replay, rotor 4 angles, bridge retracted/extended, well dormant/active, mote idle/collected).
- **UI components:** `AST-UI-001..019` (buttons, cards, modals, toggle, slider, progress, Echo Ring, token chip, node, hint panel, Echo Wheel, story banner, toast, solved, retry, reticle).
- **Icons:** `AST-UI-020..037` (hint, reset, pause, settings, Echo Log, close, lock, check, capture, replay, compound, star, void warning, audio, music, reduced motion, text scale, high contrast).
- **Tutorial/input:** `AST-UI-038` prompt glyph sheet, `AST-UI-039` tutorial hand, `AST-UI-040` highlight ring, `AST-UI-041` focus reticle/cursor, `AST-UI-042` perch/return marker.
- **VFX:** `AST-VFX-001..011` (colour steps 1-6, echo ribbon, echo replay, void recall, mote sparkle, material impact puff variants).
- **Fonts:** `AST-FONT-001` Fredoka, `AST-FONT-002` Atkinson Hyperlegible (source-only; no prompt).

### Naming, atlas, import and placeholder policy (UI-specific)

- **Naming:** `ast_ui_<nnn>_<state>.png`, `ast_gp_<nnn>_<variant>.png`; atlas groups `ATL_UI_01` 4096x4096 (8 px padding, BC7, mipmaps off, Bilinear, sRGB) and `ATL_UI_ICONS` 2048x2048; standalone backgrounds 2560x1440 with mipmaps on; textures kept within the `art-assets.md` section 6 budgets.
- **9-slice borders:** 48 px for buttons/cards, 64 px for modals/solved/retry, 24 px for chips/toasts; pivots center unless bottom-centre for world props.
- **Source:** layered PSD/Affinity files kept in `ArtSource/`; live text is never baked into UI plates; icons use `AST-UI-020..037`; fonts loaded as TextMeshPro font assets.
- **Placeholders:** prototype uses `TEMP-ASSET-002/007/008` for surface blocks, seal/well circles and text/button rectangles, tracked in `test-notes.md` section 5; no `TEMP-ASSET` may ship and no release asset is prompt-less.

## 10. Unity scene, prefab and layer plan

- **Scenes:** `Boot` (bootstrap, services, splash), `Menu` (main menu, settings, Echo Log, credits), `Map` (world/chapter map, level intro overlay), `Gameplay` (additive per-level content, HUD, Echo Wheel, Hint, Story, Pause, Solved, Retry, Choice, Epilogue overlays, System modal). One persistent `AppRoot` holds services and screen stack; level scenes are loaded additively through Addressables by chapter and unloaded on return to Map.
- **Prefabs:** `PF_UI_PrimaryButton`, `PF_UI_SecondaryButton`, `PF_UI_IconButton`, `PF_UI_Toggle`, `PF_UI_Slider`, `PF_UI_Tab`, `PF_UI_Card`, `PF_UI_Modal`, `PF_UI_Toast`, `PF_UI_Node`, `PF_UI_EchoRing`, `PF_UI_TokenChip`, `PF_UI_HintPanel`, `PF_UI_EchoWheel`, `PF_UI_StoryBanner`, `PF_UI_SolvedCard`, `PF_UI_RetryCard`, `PF_UI_SystemDialog`, `PF_Gameplay_Bobo`, `PF_Gameplay_Surface`, `PF_Gameplay_Seal`, `PF_Gameplay_EchoSource`, `PF_Gameplay_Cradle`, `PF_Gameplay_Socket`, `PF_Gameplay_Rotor`, `PF_Gameplay_Bridge`, `PF_Gameplay_GoalWell`, `PF_Gameplay_Mote`.
- **Canvas structure:** `AppRoot` Canvas (Screen Space Overlay, sort order 100, Canvas Scaler 1920x1080 match 0.5, SafeAreaRoot); `WorldCanvas` for world-space markers? No — gameplay HUD markers use screen-space overlay anchored to camera; sorting layers in world use `BG_FAR` 0, `BG_MID` 10, `BG_NEAR` 20, `WORLD_BACK` 30, `GAMEPLAY` 40, `WORLD_FRONT` 50, `FX` 60, `FOREGROUND` 70; UI canvas sort order 100, popup sub-canvas 110, toast 120. Raycast blocking follows modal stack: only the top modal accepts input.
- **Layer hierarchy:** background far/mid/near/foreground sprites per chapter background plate (from `AST-BG-C1-FAR` to `AST-BG-C4-FG`) with parallax factors 0.15/0.35/0.70/1.15 and ambient loops `ANM-BG-*`; gameplay sprites on Z=0 plane with sorting order by Y (stable tie-break by ID); FX pool 200; HUD canvas; popup canvas; toast canvas.
- **Button and panel prefab components:** `Image` (sprite + `Animator` + `Button` + `EventSystem` focus handler + `Shadow` via prebaked sprite layers, no per-state UI material swaps); primary/secondary/icon prefabs use exact 9-slice borders, press travel 8/6 px, hover/focus/pressed/released/disabled/success animations and SFX from the table above.
- **Folder structure:** `Assets/Scripts/Domain`, `Application`, `Infrastructure`, `Presentation`, `Content`, `Tests`, `Art/Sprites/UI`, `Art/Sprites/Gameplay`, `Art/Backgrounds`, `Art/VFX`, `Art/Fonts`, `Audio/SFX`, `Audio/Music`, `Data/Levels`, `Data/Localization`, `Prefabs/UI`, `Prefabs/Gameplay`, `Scenes`, `Settings`; Addressables groups: `UI_Core`, `Chapter_C1`, `Chapter_C2`, `Chapter_C3`, `Chapter_C4`, `Audio_Music`; unload chapter group on Map return, keep `UI_Core` and fonts loaded.

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states, actions, animations, sounds, back behaviour, edge cases, accessibility and analytics note; 17 screens/overlays are specified and N/A screens have reasons.
- [x] Every interactive element maps to an asset ID or typography token; every icon is in `AST-UI-020..037` or `AST-UI-038..042`.
- [x] Every component has required states and a visible focus state; keyboard/gamepad navigation is defined.
- [x] 2.5D look is applied consistently through `art-assets.md` section 3; no final flat unshaded rectangles are allowed; elevation tokens `ELEV-0..3` are defined once and referenced.
- [x] Every background, foreground, character, button, gameplay object and VFX state has a real `ANM` ID in `animation-audio.md`; every row has a reduced-motion alternative.
- [x] Dopamine colour combo steps 1-6 from `reward-map.md` are wired to combo, Echo, solved and restoration UI elements, with non-colour backups.
- [x] Layout test matrix covers 1280x720, 1600x900, 1920x1080, 2560x1440, 2560x1080 and 1920x1200 at 100% and 150% text; contrast ratios are verified in section 5 and `accessibility-localization.md` section 2.
- [x] No colour-only information and no unsafe flashing; under 3 flashes/s and no full-screen white flash.
- [x] All sounds, animations and UI asset IDs use real IDs; no `ANL` event exists because telemetry is N/A and `REQ-023` prohibits it.
- [x] First-launch overlays contain no ads, purchases, consent dark patterns or prompts; menu has no shop entry.
- [x] Back, debounce, focus loss and pause rules are specified and tested by `TC-UI-001`/`TC-UI-002`.
- [x] **Compliance note:** UI and screens are complete at design level. In-engine layout, focus, contrast, screen-reader and 150% layout verification remain `HOLD — verification pending` until the Unity build exists.
