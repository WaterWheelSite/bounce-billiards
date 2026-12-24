# Accessibility and Localization — Bounce Billiards: The Last Rebound

Owner of measurable accessibility rules and localization requirements. Contrast, colourblind, sound-off, reduced-motion, text, keyboard, high-contrast, photosensitivity, caption, tutorial, pause and haptics rules are recorded here with acceptance measurements; UI tokens live in `screens-and-ui.md`, motion/audio alternatives in `animation-audio.md`, and test cases in `test-notes.md`. Target WCAG 2.2 AA for UI where applicable plus Windows desktop accessibility practice.

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance | Tests |
|---|---|---|---|
| Colour and contrast | Normal text at least **4.5:1**; large text (24 px regular / 18.66 px bold and up) and essential UI/gameplay symbols at least **3:1**; colour is never the only signal. | Measure every token pair in section 2; audit all UI states; all required pairs pass. | `TC-A11Y-001`, `TC-UI-006` |
| Colourblind modes | Palette variant plus shape, icon or pattern backup for every colour-coded gameplay element. | Test materials, seals, Echo Ring/tokens, warning states, map nodes under protanopia, deuteranopia and tritanopia simulation; all distinguishable. | `TC-A11Y-001` |
| Sound-off play | Whole game completable with sound off; every critical audio cue has a visual, text or haptic substitute. | Complete `LVL-01-01..LVL-01-04`, sample `LVL-03-04`, `LVL-04-04`, a story beat and a solved card with all audio muted; zero audio-only information. | `TC-A11Y-003` |
| Reduced motion | Settings toggle removes screen shake, flash, zoom, rapid motion and parallax; replaces with colour, outline, icon, text, static state and sound. | Play full Chapter 1 plus sample mastery/finale with Reduced Motion ON; inspect every `ANM` row alternative; no removed motion occurs. | `TC-A11Y-004` |
| Text size | Settings option for larger text at **150%** of body size without clipping or losing actions. | Layout test at 100%, 125% and 150% on every screen and the six-resolution matrix; all actions remain reachable. | `TC-A11Y-005`, `TC-UI-006` |
| Screen reader and semantics | Every interactive element has a label and role; state changes are announced; visible focus. | Windows Narrator pass on Menu, Map, Gameplay HUD, Echo Wheel, Settings, Hint, Solved, Choice and System dialogs; state changes (seal lit, echo captured, ring full, goal ready, saved) announced. | `TC-A11Y-005` |
| Keyboard and navigation | Complete play and navigation with keyboard only, visible focus, logical tab/arrow order, no focus trap outside intentional modals. | Full Splash → Menu → Map → Level Intro → Level → Echo Wheel → Hint → Pause → Settings → Story → Solved → Retry → Choice → Epilogue → Credits by keyboard only; one complete level without mouse. | `TC-A11Y-002`, `TC-INP-002` |
| Touch targets and one-hand play | N/A — no touch or phone launch. Interactive targets on PC are at least **48x48 px** at 1080p (icon buttons in HUD 56x56 px) with 8 px spacing. | Measure every interactive bound; verify at 100% and 150% text scale. No one-hand touch requirement exists. | `TC-UI-006` |
| Haptics toggle | Independent on/off; haptics default **OFF**; never the only feedback. | Toggle test; trigger all `HAP-001..003` events ON and OFF; visual + audio feedback remains. | `TC-A11Y-007` |
| High contrast | Optional High Contrast mode thickens outlines to 6 px and raises panel opacity for low-light/bright-light readability. | Visual check in dim and bright room; outlines readable on every chapter palette; no clipped focus ring. | `TC-A11Y-001`, `TC-A11Y-005` |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; no strobe; reward events use at most two luminance pulses around the affected element; respect platform/WCAG guidance. | Frame-by-frame capture of solved, restoration, ending, chain and membrane-loop sequences at 60 FPS; count luminance flashes; check full-screen frames. | `TC-A11Y-006` |
| Captions and text alternatives | Meaningful story and audio cues are captioned; no meaning carried only by sound. Story text is its own caption; all SFX rows have a sound-off substitute; portraits accompany speaker name. | Review every `SFX-*` row and every screen; no critical state relies on audio alone. | `TC-A11Y-003`, `TC-LOC-001` |
| Accessible tutorial | Tutorial follows `mechanics.md` section 6 with skip, replay, wrong-input nudge, no timer, large-text, sound-off, reduced-motion and keyboard/gamepad variants. | Test tutorial in standard, 150% text, sound-off and reduced-motion modes; skip and replay work. | `TC-GP-015`, `TC-A11Y-004` |
| Pause and exit | Pause or leave safely without losing major progress; focus loss auto-pauses and mutes; quit confirmation explains what is discarded. | Navigate every screen with Back/Esc/B and quit paths; alt-tab and lock during aim/flight; completed progress and Echo Log persist. | `TC-UI-002`, `TC-GP-017`, `TC-PLAT-003` |

Accessibility is part of the Ethics Audit (`EQ-19`, rows `ETH-019`, `ETH-024`, `ETH-038`, `ETH-046`, `ETH-056`, `ETH-057`, `ETH-059`).

## 2. Contrast verification

Ratios below were computed from the hex tokens in `screens-and-ui.md` section 5 using the WCAG relative-luminance formula; re-measure in the built UI because anti-aliasing and overlays can reduce effective contrast.

| Foreground | Background | Ratio | Requirement | Use / result |
|---|---|---|---|---|
| `#FFF8EC` cream text | `#102033` `COL-BG0` | 15.58:1 | >=4.5 normal | Pass — primary text on darkest panels |
| `#FFF8EC` cream text | `#17324A` `COL-BG1` | 12.50:1 | >=4.5 normal | Pass — card/modal body text |
| `#C9D6E2` secondary text | `#102033` `COL-BG0` | 11.12:1 | >=4.5 normal | Pass — captions and stat labels |
| `#C9D6E2` secondary text | `#17324A` `COL-BG1` | 8.92:1 | >=4.5 normal | Pass — secondary card text |
| `#162538` ink text | `#F6EBD8` `COL-SURFACE` | 13.12:1 | >=4.5 normal | Pass — light-card body text |
| `#162538` ink text | `#E7D6B8` `COL-SURFACE2` | 10.85:1 | >=4.5 normal | Pass — alternate light surface |
| `#FFF8EC` cream text | `#0F766E` `COL-PRIMARY` | 5.18:1 | >=4.5 normal | Pass — primary button label |
| `#FFF8EC` cream text | `#155E5A` `COL-PRIMARY-HOVER` | 7.15:1 | >=4.5 normal | Pass — hover/pressed primary |
| `#FFF8EC` cream text | `#B9472F` `COL-SECONDARY` | 4.97:1 | >=4.5 normal | Pass — secondary button label |
| `#162538` ink text | `#FFD36A` `COL-GOLD` | 10.90:1 | >=4.5 normal | Pass — selected/gold labels |
| `#162538` ink text | `#5FD1B4` `COL-MINT` | 8.31:1 | >=4.5 normal | Pass — membrane/check label |
| `#162538` ink text | `#8ED8F8` `COL-SKY` | 9.83:1 | >=4.5 normal | Pass — ice label |
| `#162538` ink text | `#F4B942` warning | 8.75:1 | >=4.5 normal | Pass — warning icon/label |
| `#FFF8EC` cream text | `#B9472F` error | 4.97:1 | >=4.5 normal | Pass — error label (with icon) |
| `#7FD3FF` focus ring | `#17324A` `COL-BG1` | 7.96:1 | >=3 essential UI | Pass — focus ring on panels |
| `#7FD3FF` focus ring | `#102033` `COL-BG0` | 9.92:1 | >=3 essential UI | Pass — focus ring on world |
| `#F6EBD8` cream pattern | `#7C8794` stone | 3.09:1 | >=3 essential/large only | Pass for essential stone pattern only; never used for body text |
| `#D65A3A` `COL-ACCENT` | `#F6EBD8` cream | 3.70:1 | <4.5 normal | Fail for body text; restricted to icon accents/patterns with ink shapes, never body text |
| `#162538` ink text | `#D65A3A` `COL-ACCENT` | 3.97:1 | <4.5 normal | Fail for body text; labels never placed on accent fill; accent used as non-text pattern/icon only |

**Rule:** new text/background pairings not listed above must be measured before use; any pair below 4.5:1 for normal text is rejected. `COL-ACCENT #D65A3A` is a material/icon accent only; secondary buttons use darker `#B9472F` so cream labels pass 4.97:1.

## 3. Colourblind modes and non-colour backups

Settings > Accessibility offers Colourblind palette: `Off`, `Protanopia`, `Deuteranopia`, `Tritanopia`. Every mode preserves the core hue bonds and rebalances confusing reds/greens toward safer luminance and separation; it is layered with the following **always-on non-colour backups** (never disabled):

| Element | Always-on shape / pattern / icon backup |
|---|---|
| Rubber surface | Raised double chevron pattern (`AST-GP-001`), material label on first encounter, `ANM-VFX-011-rubber-impact` shapes, `SFX-GP-004` |
| Stone surface | Cream hexagon inlay (`AST-GP-002`), hex-chip puff, `SFX-GP-005` |
| Ice surface | Diamond lattice (`AST-GP-003`), diamond-shard puff, `SFX-GP-006` |
| Membrane surface | Cream wave + brass rivets (`AST-GP-004`), double-ring puff, `SFX-GP-007` |
| Pulse Seal | 0/1/2 round pips plus check notch when complete (`AST-GP-006`), objective row check |
| Echo Ring | Filled/dashed slots plus `n/2` text; token kind icon + pattern band + label (`AST-UI-010/011`) |
| Launch / Mechanism / Compound token | Spiral + solid gold band; gear-spiral + mint hatch; linked rings + coral double band (`AST-UI-011`) |
| Echo source / cradle / socket | Spiral glyph, matching icon and text in Echo Wheel; state labels "Available / Captured / Spent" |
| Level node | Lock / bounce-arc / beacon / check / star icons plus text (`AST-UI-012`) |
| Rotor / bridge | Angle pose shape, mint indicator count, bridge extended geometry, toast text |
| Valid / invalid / locked aim and fuse | Check, cross and lock icons plus reason text; never colour alone |
| Reward colour steps 1-6 | Ring count, chevron notch, petal count, spiral, check medallion, halo/caption (`reward-map.md` section 2) |
| Focus / selected / disabled | Double focus ring + lift; gold underline + check; lock glyph + "Disabled" text |

**Test:** `TC-A11Y-001` runs all gameplay and UI colours through protanopia, deuteranopia and tritanopia simulation and checks each backup above; failures block release.

## 4. Reduced motion, photosensitivity and sound-off

- **Reduced Motion toggle (default OFF):** removes screen shake, camera push/zoom, parallax drift, ambient particles, slow motion, card rise/lift, button translate/bounce, confetti, restoration sweeps and glow pulses. Replaces them with instant state swaps or 80-120 ms cross-fades, static outlines, icons, text labels and the same audio cues. Every animation row in `animation-audio.md` has an explicit alternative; `TC-A11Y-004` validates a full reduced-motion playthrough.
- **Photosensitivity:** no full-screen white flash; at most two luminance pulses per reward event around the affected element; event durations enforce under 3 flashes per second; the application never strobes. Colour steps 5 and 6 never overlap. `TC-A11Y-006` reviews 60 FPS captures frame by frame.
- **Sound-off:** all audio can be muted with Master/Music/SFX sliders and mute toggle; every critical cue has a visible or textual substitute in `animation-audio.md` section 5 and per-SFX rows in `asset-engine.md`. Story text is the caption; no puzzle solution depends on audio. `TC-A11Y-003` completes a sound-off sample run.
- **Haptics:** optional, default OFF, independent toggle, never sole feedback. Supports gamepad rumble where the backend provides it (OQ-008); on keyboard/mouse or unsupported devices the toggle is disabled with explanation.

## 5. Localization

- **Launch languages:** **English (`en`)** only. Reason: small-team Windows PC launch with limited budget (`ASM-004`, `ASM-015`). The string-key architecture and 30-40% expansion allowance make later languages possible without code changes. Planned future language candidates are not promised at launch (OQ-010); RTL layout is not required for launch, but text containers are direction-agnostic and no text is baked into art except the logo wordmark and input glyph sheet.
- **String keys:** every visible string uses a unique localization key: `ui.<screen>.<element>`, `level.lvl_01_01.title`, `story.stb_001.l1`, `char.ch_01.name`, `choice.ending_01.preview`, `hint.tier1.<level>`, `system.confirm_quit_attempt`, `sfx.<id>.caption` where needed. No text is baked into UI plates, backgrounds, icons or trailers except `AST-LOGO-001` lettering and `AST-UI-038` keycap/gamepad glyphs.
- **Fonts:** display **Fredoka** (weights 600/700) and body **Atkinson Hyperlegible** (weights 400/700), both SIL OFL 1.1 with licence proof stored in the licence register (`LIC-001`, `LIC-002`); fallbacks Trebuchet MS / Segoe UI / Arial. Latin Extended and punctuation coverage required for English and future Latin-script expansion; no missing glyph boxes (`TC-LOC-002`). Fonts are source-only with no generated prompt.
- **Text expansion:** allow at least **30-40%** expansion for body and button text; layouts are tested with a fake-long German-style locale at 140% on every screen (`TC-UI-006`, `TC-LOC-001`). Text uses wrapping, not truncation; critical buttons never shrink below 48 px height.
- **Formatting:** numbers, plurals and times use keyed format patterns (for example `{shots} of {par}` using ICU-style plural rules or keyed singular/plural pairs); no currency or date formatting exists at launch. English plural forms for "echo/echoes", "shot/shots", "star/stars" are keyed, not concatenated.
- **Workflow:** string keys authored in `Data/Localization/en.json` → automated key extraction and hard-coded-string scan → pseudo-localization and fake-long test locale → translation (future languages) → in-context QA → store metadata localization (future). At launch the workflow stops after English key validation and pseudo/fake-long tests.
- **Content check:** age-appropriate language and tone review for English (`TC-NAR-002`); future languages must re-run tone, rating and cultural review before release.

## 6. Settings and accessibility controls

All settings live on `SCR-SETTINGS-01` and apply immediately; they persist in `save_v1.json`. Independent controls: Master/Music/SFX sliders and mute, Haptics toggle (default Off), Reduced Motion, High Contrast, Colourblind palette (Off/Protanopia/Deuteranopia/Tritanopia), Text Scale (100/125/150%), Extended Trajectory Preview default (Off/On; accessible to all, never affects stars), Input Prompts (Auto/Keyboard/Gamepad), Aim Sensitivity (0.5-2.0), Replay Tutorial, Story Log, Reset Save, Reset to Defaults. There is no consent, ad, notification or purchase setting because those systems do not exist.

**Accessibility acceptance is part of the build gate:** `TC-A11Y-001..007`, `TC-LOC-001..002`, `TC-UI-005..006`, `TC-INP-002..003`, `TC-GP-015`, `TC-ANM-002`, `TC-AUD-003`, `TC-ETH-001` and `TC-PT-001`/`TC-PT-002` (with at least 2 accessibility or low-skill testers per playtest round).

## 7. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and mapped test cases.
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-003`, `TC-A11Y-004`).
- [x] Colourblind variants, non-colour backups, high-contrast mode, keyboard-only flow and photosensitivity review are specified (`TC-A11Y-001`, `TC-A11Y-002`, `TC-A11Y-005`, `TC-A11Y-006`).
- [x] Keyboard-only and screen-reader labels/semantics are specified; no purchase or consent flows exist, so no purchase/consent accessibility path is required.
- [x] Launch language (`en`), fonts, licence status, fallback fonts, text expansion, RTL readiness (not launched) and string-key workflow are specified.
- [x] No text is baked into images except the logo wordmark and allowed input glyphs.
- [x] Settings contain independent sound, music, SFX, haptics (default OFF) and reduced-motion toggles; text scale, high contrast and colourblind modes are independent.
- [x] Interactive target size (48x48 px at 1080p) and focus order are measured and validated; one-hand touch play is N/A with reason (PC-only).
- [x] **Compliance note:** accessibility and localization rules are complete at design level. Contrast in the built UI, Narrator pass, 150% layout, sound-off and reduced-motion playthroughs, photosensitivity capture and colourblind simulation remain `HOLD — verification pending` until a build exists.
