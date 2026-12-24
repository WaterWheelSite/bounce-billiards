# Release, Legal and Production — Bounce Billiards: The Last Rebound

Owner of platform policy summary, MVP scope and cut list, production plan, milestones, roles, budget assumptions, store and launch assets, launch/update checklist, 90-day plan, privacy/data inventory, licence register, IP clearance, support/incident handling and sign-off. Policy rows live in `registers/policy-register.md`; risks in `registers/risk-register.md`; open questions in `registers/open-questions.md`; implementation sequencing in `implementation-plan.md`.

**Status:** Standard-preset checklist complete at design level. **Legal, trademark, age rating, policy re-verification, store submission and budget approvals are `HOLD — verification pending`.** Nothing in this file is legal advice; a qualified reviewer must sign off before release.

## 1. Platform policy summary

- **Target platform:** Windows 10 22H2 / Windows 11 64-bit via Steam (`POL-001..004`, `POL-007..009`, `POL-012`). No mobile, console, web, macOS or XR launch.
- **Policy register:** 12 rows `POL-001..POL-012` with source URL, date checked (2026-12-24), conservative value, owner and next review (2027-03-24). No policy page was fetched with an authenticated Steamworks session in this design run; every row says to verify current platform policy in Steamworks before submission.
- **Conservative product stance:** premium one-time purchase; no ads, IAP, loot boxes, paid randomness, subscriptions, accounts, analytics, telemetry, notifications, chat, UGC, external links or in-game purchases. Store copy makes no guaranteed retention, revenue or addiction claims (ethics rule 15).
- **Age rating:** target ESRB E10+ / PEGI 7 as assumptions (`ASM-005`, `POL-005`, `POL-006`); complete official questionnaires and adopt the actual rating before store copy freeze (`OQ-004`).
- **AI disclosure:** any AI-assisted art, audio or tooling must be disclosed accurately in the Steam content survey and licence register (`POL-012`, `ASM-017`, `OQ-007`).

## 2. Production plan and scope

### MVP scope (what ships)

- **Game:** 4 chapters x 4 handcrafted levels = 16 levels; 2 endings (`ENDING-01`, `ENDING-02`); 24 story beats; 8 restoration milestones; 12 optional Memory Echoes and Echo Log; 9 full sample levels in design; tutorial and full hints/assist; star mastery.
- **Systems:** deterministic `SimCore2D`, Echo Ring and Echo Wheel, save/load with atomic backup and migration, 17 screens/overlays, full accessibility options, keyboard+mouse and gamepad parity, settings, credits.
- **Assets:** 122 base assets expanded to 215 visual outputs; 169 animation outputs; 89 SFX outputs; 22 music stems; 12 store assets; 2 source-only OFL fonts; 507 generated prompts + 2 fonts with zero missing.
- **Platform:** Windows 64-bit IL2CPP build via Steam; English launch; offline single-player.
- **Store/legal:** Steam page assets, honest copy, privacy notice for local-only data, licence register, age-rating questionnaire, EULA/support outline, IP clearance.

### Cut list (out of MVP / deferred)

- Localization beyond English (`OQ-010`).
- Achievements, trading cards, Steam Cloud sync, leaderboards (`ASM-021`, `OQ-011`).
- Steam Deck Verified / Proton certification (`OQ-009`).
- Voice acting, animated cutscenes, cinematic trailers beyond the 15-30 s gameplay preview.
- Bonus/Relax levels, daily puzzle, endless mode, speedrun mode, challenge modifiers, sandbox editor.
- Photo mode, cosmetics, DLC chapters, console/mobile ports.
- Physical collector editions, merchandise, external community/social features.
- Any live-service event, season pass, battle pass or subscription.

If schedule pressure occurs, cuts follow this order: defer optional backlog features first, reduce store promo variants from 12 to required minimum, reduce Echo Log vignette polish only with a DEC, and never cut accessibility, save integrity, core Echo tutorial or the 16-level ending. A scope change after baseline goes to `registers/decision-log.md` and re-runs affected requirements/tests.

### Post-launch backlog (updates 1-3 — optional, not promised)

| Update | Window (ASM) | Content | Go / no-go rule |
|---|---|---|---|
| Update 1 — Quality and accessibility | Weeks 5-8 after launch | Bug fixes, difficulty tuning from player feedback, extra language(s) if approved, Steam Deck check if approved | Go only if P0/P1 defects are closed, player feedback identifies a clear gap, and budget is approved; no forced cadence. |
| Update 2 — Echo Log expansion | Weeks 9-12 after launch | Optional additional Memory Echo vignettes or challenge routes integrated into existing 16-level map without breaking saves | Go only if Update 1 is stable and player demand supports it; all new content tested by full regression; no paid gate. |
| Update 3 — Platform convenience | Later, only if approved | Steam Cloud, achievements or trading cards | Go only after save-path testing and policy re-check; no gameplay balance tied to achievements; no paid randomness. |

No live-ops service, seasonal event, daily obligation or guaranteed update cadence is promised. Updates are premium-free patches if pursued.

### Definition of done

- **Feature:** meets linked requirements and acceptance criteria; unit/integration tests added and passing; no P0/P1 defects; accessibility states verified; copy in localization keys; documented in owning file; traceability row updated.
- **Level:** `bounce-level/1` JSON and Unity data validate; canonical solution passes physics replay (100 runs) and hints match; human play check passes; first-try success and time within target or a documented DEC fix; no soft lock; optional echoes reachable; data committed.
- **Screen:** all layout/states/elements/actions/animations/sounds/back/edge/accessibility specified and implemented; passes layout matrix at 100% and 150%; keyboard/gamepad/mouse; focus restore; text keys; no missing glyphs.
- **Asset:** matches contract, palette, 2.5D look, silhouette, size, pivot, import settings, atlas and licence; accepted in target camera; prompt row and register row present; no `TEMP-ASSET`; audio loudness/level verified.
- **Build:** CI package checks, EditMode/PlayMode tests, content validation, debug strip scan, size/memory/FPS checks, 30-minute soak and smoke list pass; no open P0/P1; version/tag and build notes ready.

### Roles and responsibilities (RACI-style)

| Role | Deliverables | Approval authority |
|---|---|---|
| Product owner / user | Budget, platform/business model confirmation, release go/no-go, final title clearance | Final launch approval; resolves OQ-001/OQ-006 |
| Producer | Schedule, milestones, store submission, policy register, sign-off tracking, support plan | Milestone exit and release candidate readiness |
| Game designer / design lead | Mechanics, levels, narrative integration, balance, tutorial, hints, ethics audit, traceability | Design baseline and content design changes |
| Unity engineer / technical lead | SimCore2D, systems, save, UI implementation, build/CI, performance, debug stripping | Technical acceptance and build readiness |
| Art / UI lead | Art direction, asset production, 2.5D look consistency, UI implementation, store art | Visual acceptance and asset licence proof |
| Audio lead (staff or contract) | SFX, music stems, mixing/loudness, haptics map, audio acceptance | Audio acceptance |
| QA lead / playtest coordinator | Test plan, automated/human test execution, playtests, device matrix, defect triage | Test evidence and Gate 4/6 recommendations |
| Legal / privacy reviewer (external or owner) | Privacy notice, EULA, IP/trademark clearance, age rating, licence review | Legal/privacy sign-off before submission |

### Milestones (all durations `ASM`, sequence in `implementation-plan.md`)

| Milestone | Duration (`ASM`) | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 Design baseline sign-off | 1 week | This package reviewed; ASM/OQ confirmed or revised | Design baseline approved; P0/P1 design gaps closed; prototype pass criteria agreed | User review of OQ-001/OQ-006, design package |
| M1 Prototype | 3 weeks | 3-level Unity greybox (`LVL-01-01`, `01-02`, `02-01`), `SimCore2D`, Echo Ring, controls, pause/retry/hint | Gate 4 pass criteria met with 5 players or fix/retest logged; physics replay deterministic; no P0 | Unity bootstrap OQ-005; 3 levels |
| M2 Vertical slice | 6 weeks | Final-look Chapter 1 + two Chapter 2 levels, final UI, audio/art slice, accessibility slice, first restoration | Round 2 playtest thresholds met; validator + physics replay pass; debug strip scan works; budgets measured | M1; art/audio first batches; save system |
| M3 Content production | 16 weeks | Remaining 12 levels, all 122 base assets/215 visual outputs, 169 animations, 89 SFX outputs, 22 music stems, 24 story beats, 2 endings, store base art | All 16 levels pass replay; all assets accepted in camera; content freeze; no TEMP-ASSET; no P0/P1 content defects | M2; asset-engine batches; audio production |
| M4 Beta / full playtest | 4 weeks | Feature-complete beta, full test pass, accessibility pass, performance/soak, Round 2/final playtest 5-8 players | Zero open P0/P1; accessibility tests pass; 30-min soak stable; ethics re-audit PASS; final design DECs logged | M3; full QA suite; playtest recruitment |
| M5 Closed beta / soft launch | 3 weeks | Steam beta branch build, 20-50 external players, opt-in survey, crash/refund/review watch | Decision gate Proceed/Tune/Fix/Stop met (section 4); store page ready in draft | M4; Steamworks access; support inbox |
| M5b Contingency, rating and store buffer | 6 weeks (`ASM`) | Absorb schedule overrun, age-rating wait, Steam page review and legal review | Buffer consumed or remaining time recorded; launch gate still requires every checklist item | M5; external reviews |
| M6 Launch | 2 weeks | Release candidate, store page live, age rating and legal sign-off, launch build | All checklist items complete; Go decision recorded; rollback build ready | M5/M5b; legal/rating/sign-off; policy re-verification |
| M7 Post-launch 90 days | 13 weeks | Hotfixes, tuning, optional updates 1-3, review response, rollback/kill-switch readiness | P0/P1 response within 48 h (`ASM`); review response within 3 business days (`ASM`); post-change checks logged | M6; support and update process |

Nominal launch path is about 35 weeks plus up to 6 weeks of contingency/rating/store buffer (~41 weeks or about 9.5 months, `ASM-015`); the 90-day post-launch plan brings the full window to about 12 months. Durations overlap across roles where noted.

### Work breakdown, pipelines and cadence

- **Design/content:** author in Unity ScriptableObjects → export `bounce-level/1` → validator → canonical replay → physics replay → human play check → playtest → freeze. Weekly design review; every change logged.
- **Art:** prompt/commission from `asset-engine.md` batches → source file → export → in-camera review → acceptance → register. Weekly art review; rejected work logged; asset budget checked monthly.
- **Audio:** compile SFX/music list from `animation-audio.md` → generate/commission → loudness/loop checks → in-game mix → acceptance. Audio batches aligned to chapter production.
- **Localization:** English string keys → automated hard-coded scan → pseudo/fake-long layout tests → future languages after approval.
- **QA:** daily smoke on new builds; automated tests on PR; weekly exploratory charter; playtest rounds at M1 and M2/M4; defect triage daily during beta.
- **Tooling:** Python spec generators and validators (`tools/*.py`) regenerate docs/JSON/prompts/registers; CI runs package validation and solution verifier on every push.
- **Communication:** weekly 45-minute production sync; milestone review; PR review; DEC log for scope/design changes; single source of truth is this design package plus repository `main`.
- **Document change control:** owning file first, then rebuild `GAME-DESIGN.md` and registers; any changed number/ID updates every occurrence and re-runs traceability/tests.

### Budget and cost assumptions (all `ASM`, verify with vendors)

| Line | Assumption | Notes / owner |
|---|---|---|
| People effort | About 260 person-weeks total: design/content 40, engineering 70, art/UI/animation 80, audio 25, QA/playtest 30, production/legal 15 | 5-7 people over 9-12 months; confirm with OQ-006 / producer |
| Art outsource or generation | Prompts cover 507 generated outputs; internal or commissioned art budget to be quoted | Art director; licence and AI disclosure proof required |
| Audio | 89 SFX outputs, 22 music stems; internal or commissioned; no voice acting | Audio lead |
| Fonts and packages | Fredoka and Atkinson Hyperlegible OFL at no licence fee; Unity 6 LTS and baseline packages under Unity licence terms | Verify Unity commercial terms and font proof (OQ-007) |
| Tools and infrastructure | GitHub repository under WaterWheelSite (public), GitHub Actions minutes, Git LFS storage, local build machines | Technical lead; free/low tiers assumed, verify |
| QA hardware | One low-end integrated laptop, one target desktop GPU, one high desktop or cloud-equivalent; monitors 16:9, 16:10, 21:9 | QA lead; confirm actual devices |
| Steam Direct / platform fees | Verify current Steamworks fee and recoupable terms (`POL-003`); not assumed in package | Producer |
| Legal / rating / trademark | External review, trademark search, rating questionnaires, privacy/EULA review | Producer/legal; quotes pending |
| Launch marketing | No paid acquisition committed in MVP; store page, trailer, demo consideration, creator outreach only if budget approved | Producer; no guaranteed revenue/retention claims |

### Build-start gate

Design baseline is signed off; P0/P1 design gaps are closed or explicitly accepted with owner; prototype pass criteria and 3-level greybox scope are agreed; Unity LTS patch and package versions are pinned (`OQ-005`); Steamworks access and repo branches exist; the team confirms budget/timeline (`OQ-006`). Any scope change after sign-off goes to the Decision Log and re-runs affected requirements/tests.

### Risk, open questions and handoff

- **Risks:** 15 active risks `RSK-001..RSK-015` in `registers/risk-register.md`; highest priority: aim/echo comprehension (RSK-001/002), canonical-vs-physics mismatch (RSK-003), determinism (RSK-004), 2.5D art volume (RSK-005), overall scope (RSK-009), platform/rating/IP (RSK-011), QA harness readiness (RSK-014).
- **Open questions:** 12 `OQ-001..OQ-012`; first to resolve are `OQ-001` (confirm assumptions), `OQ-002` (prototype result), `OQ-003` (title/trademark), `OQ-006` (team/budget).
- **Documentation handoff:** this package under `.docs/gameplan/` plus generators in `tools/` and CI workflow; `GAME-DESIGN.md` is the master snapshot; owning files win if snapshot and file disagree.

## 3. Store and launch assets

### Steam store checklist (verify current platform policy at submission)

| Platform | App icon | Cover / capsule | Screenshots | Video | Short / long description | Keywords / category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Steam (Windows) | 512x512 `AST-ICON-001`; verify current sizes `POL-001` | Header 920x430, small 462x174, main 1232x706, library capsule 600x900, library hero 3840x1240 (`STORE-001..005`; verify current Steamworks dimensions and library asset rules `POL-001`) | 5 screenshot plates `STORE-006..010`, 1920x1080, real gameplay composites; verify current minimum and ordering `POL-002` | 15-30 s gameplay trailer storyboard `STORE-011`, thumbnail `STORE-012`; real gameplay only, hook in first 3 s | Drafts in section 3.2; lengths/keywords verified in Steamworks `POL-001`/`POL-002` | Steam tags: Puzzle, Physics, Story Rich, Cute, Relaxing, 2.5D, Singleplayer, Adventure; category Adventure/Casual/Indie to verify in Steamworks | ESRB E10+ / PEGI 7 target (pending `OQ-004`, `POL-005/006`) | Content survey (`POL-012`), AI disclosure, privacy notice URL, depot/build checklist `POL-003`, no in-game purchases, no ads |

### Store asset list

| Asset ID | File name (suggested) | Dimensions / format | Purpose | Locale variants | Owner |
|---|---|---|---|---|---|
| `AST-ICON-001` | `store/app_icon_512.png` | 512x512 PNG, no alpha required by store | Launcher/store icon | Global | Art lead |
| `STORE-001` | `store/header_capsule_920x430.png` | 920x430 PNG sRGB | Steam header capsule | Global; localized logo variants if required | Art lead |
| `STORE-002` | `store/small_capsule_462x174.png` | 462x174 PNG sRGB | Small capsule/list thumbnail | Global | Art lead |
| `STORE-003` | `store/main_capsule_1232x706.png` | 1232x706 PNG sRGB | Main store capsule | Global; localized logo if required | Art lead |
| `STORE-004` | `store/library_capsule_600x900.png` | 600x900 PNG sRGB | Library vertical capsule | Global | Art lead |
| `STORE-005` | `store/library_hero_3840x1240.png` | 3840x1240 PNG sRGB | Library hero banner | Global | Art lead |
| `STORE-006` | `store/screenshot_01_aim.png` | 1920x1080 PNG composite | Screenshot 1 — aim and bounce | Captions per language | Art + UI + QA capture |
| `STORE-007` | `store/screenshot_02_materials.png` | 1920x1080 PNG composite | Screenshot 2 — four materials | Captions per language | Art + UI + QA |
| `STORE-008` | `store/screenshot_03_echo_leap.png` | 1920x1080 PNG composite | Screenshot 3 — capture echo and leap | Captions per language | Art + UI + QA |
| `STORE-009` | `store/screenshot_04_compound.png` | 1920x1080 PNG composite | Screenshot 4 — two echoes, one bounce | Captions per language | Art + UI + QA |
| `STORE-010` | `store/screenshot_05_first_table.png` | 1920x1080 PNG composite | Screenshot 5 — First Table dawn | Captions per language | Art + UI + QA |
| `STORE-011` | `store/trailer_storyboard_1920x1080.png` | 1920x1080 PNG 3x2 panels | Trailer storyboard source | Global | Producer + art |
| `STORE-012` | `store/trailer_thumbnail_1280x720.png` | 1280x720 PNG sRGB | Trailer thumbnail | Global | Art lead |

All store assets use prompts `STORE-001..012` in `asset-engine.md`; screenshots must be composited from real build gameplay with real UI and captions, never fake gameplay. Fonts in store art follow the OFL licence; no existing IP, competitor marks or copied capsule layouts. Size limits are verified in Steamworks (`POL-001`).

### Store copy and metadata drafts

- **Short description (draft, about 160 characters):** "A cozy 2.5D puzzle adventure about Bobo, a living comet who bounces, catches echoes and reconnects a sleeping floating world." (Verify length limits in Steamworks.)
- **Long description (draft):**

  "In the universe of Rebound, nothing travels in a straight line. Floating islands, gentle creatures and ancient machines move through a shared current called the Pulse — until the day it disappears. You play as Bobo, a small living comet who cannot walk, but can aim, launch, ricochet and turn every collision into a way forward. Bend around ice, spring off membranes, light pulse seals, and discover Echo Bounce: hit a memory-bearing creature or machine to catch its last motion, carry it in your two-slot Echo Ring, replay it at a matching cradle or socket, or fuse two launch echoes into a brand-new trajectory. Explore four handcrafted chapters across a cozy workshop station, a waking canyon, an indigo switchyard and the colossal First Table at dawn. Meet Nim the tinkerer, Pell the Springling and the gentle Pulse Warden, and uncover why the network was switched off. With no timer, free hints and a calm pace, Bounce Billiards is a complete single-player story about sharing the load — and deciding what the last rebound should be."

- **Feature bullets:**
  - "Bounce as movement: aim, launch and chain multi-contact shots across four tactile materials."
  - "Echo Bounce: capture a giant's last leap or a broken machine's last turn, then replay or fuse two echoes into a new route."
  - "16 handcrafted levels in 4 chapters, 12 optional Memory Echoes, and 2 unranked endings."
  - "A warm 2.5D storybook world that visibly wakes as you restore each chapter."
  - "No timer, no purchases, no ads, free hints and full keyboard, gamepad, sound-off, reduced-motion and colourblind support."
- **What's New template:** "Update <version> — <date>: <one-line summary>. Fixes: <bug fix bullets>. Improvements: <accessibility/balance/quality bullets>. No new purchases or ads; save files from version <previous> continue automatically." Never claim guaranteed retention or revenue.
- **Keywords/tags:** Puzzle, Physics, Story Rich, Cute, Relaxing, 2.5D, Singleplayer, Adventure, Family Friendly; verify allowed categories/tags and avoid trademarked or misleading tags.
- **Category:** Adventure / Casual / Indie (verify in Steamworks).
- **Differentiation:** not a sports billiards simulator or score-chasing pool game; the identity is collision as the language of exploration, with memory (Echo Bounce), environmental restoration and a finite warm story. No competitor names are used in copy.
- **Screenshot plan:** 5 screenshots in order: (1) aim arc and first bounce with real HUD proving the core verb; (2) four materials with pattern badges; (3) Mossback echo capture/replay leap; (4) Compound Echo fusion in the Switchyard; (5) First Table dawn and scale. Each caption states only what the screenshot shows; first screenshot proves gameplay immediately.

### Preview video storyboard (20-25 seconds; hook in first 3 seconds)

| Time | Visual | On-screen text (optional, localized) | Audio / music | Purpose |
|---|---|---|---|---|
| 0.0-3.0 s | Black-to-navy reveal; a single gold arc lands on Bobo, first bounce lights one seal and a rubber ripple spreads. | "One bounce can wake a world." | Soft spark + first marimba note (`SFX-GP-004`, `MUS-003`) | Hook in first 3 s with real gameplay. |
| 3.0-7.0 s | Quick real-gameplay cuts: rubber chevrons, stone hexagon, ice slide curve, membrane stretch; Bobo hits a two-hit seal and Goal Well activates. | "Every surface answers." | `SFX-GP-004..007`, seal chime | Show material identity and core loop honestly. |
| 7.0-12.0 s | Driftfall Canyon: Bobo captures the golden spiral from sleeping Mossback, settles at Echo Cradle, replays the leap across the gap as Pell cheers. | "Catch a memory. Replay its leap." | `SFX-GP-011`, `SFX-GP-014`, canyon music | Prove the unique Echo Bounce twist. |
| 12.0-16.5 s | The Switchyard: two Echo tokens orbit and fuse; Compound Echo launches through two seals in one shot. | "Two echoes. One new path." | `SFX-GP-015`, `SFX-GP-014`, mint launch | Show depth and "choreographer" fantasy. |
| 16.5-21.0 s | Fast restoration montage: station lamps, blooming canyon bridge, aligned rails, governor ring and First Table rings waking. | "Bring the Pulse home." | `SFX-WORLD-001..008` highlights, rising theme | Emotional payoff and visible world change. |
| 21.0-25.0 s | Dawn at the First Table with Bobo, Nim, Pell and the Warden; logo and release call-to-action. | "Bounce Billiards — The Last Rebound" + "Out now on Steam" only when true, or "Wishlist on Steam" | `SFX-WIN-003`, `MUS-011` tail | Clear brand and store action. |

Trailer uses only actual captured gameplay and approved art; no fake gameplay, cinematic-only claims, paid-randomness imagery or guarantee language. Subtitles burned in or provided as captions; localize on-screen text only when languages are approved.

## 4. Soft launch, launch and update checklist

### Closed beta / soft launch (Standard checklist)

- **Format:** Steam beta branch build for 3 weeks (`ASM`), 20-50 external players recruited from target profile, NDA not required beyond standard beta terms; opt-in survey after 2-3 sessions; no in-game telemetry, so feedback comes from surveys, optional opt-in crash notes, Steam crash reporting, refund rate and store reviews.
- **Metrics (`ASM`, validate/agree at M5):** crash-free sessions >= 99%; tutorial completion (survey/observed) >= 85%; median session 20-40 minutes; survey enjoyment >= 4/5; fairness >= 4/5; zero P0/P1 defects reported; refund rate not above Steam category norm (verify current data); review sentiment positive with no recurring accessibility/save issue.
- **Decision gates (`ASM`):**
  - **Proceed:** all above met or exceeded, no open P0/P1, store page and legal ready.
  - **Tune:** enjoyment/fairness 3.5-3.9 or tutorial completion 70-84% with no P0/P1 → fix tutorial/balance/economy-free pacing and rerun targeted beta for 1 week.
  - **Fix:** any P0/P1, crash-free < 99%, or recurring save/accessibility defect → hold launch, fix, full regression, retest.
  - **Stop:** core enjoyment < 3.5 or Echo rule comprehension below 70% after two fixes → return to design/prototype, log DEC, do not launch.
- **Support readiness:** support contact on store page, FAQ draft (save location, backup, system requirements, known issues, accessibility settings), rollback build staged, community/review response owner assigned.
- **Exit criteria:** decision recorded in Decision Log with evidence file, build number and owner.

### Launch/update checklist

- [ ] Store assets and captions complete in every launch language format (`POL-001`, `POL-002`).
- [ ] Store copy accurate, spell-checked, no guaranteed retention/revenue claims, no competitor marks, screenshots match build (`TC-REL-001`).
- [ ] Privacy notice URL, EULA/support/FAQ ready; data safety/disclosure verified; age rating questionnaire complete (`POL-005..007`, `POL-012`).
- [ ] Policy register rows re-verified within review window; owners and dates valid.
- [ ] Closed beta Go decision recorded; P0/P1 zero; smoke list passing on release candidate.
- [ ] Steam depot/build checklist complete (`POL-003`); rollback build and depot branch ready.
- [ ] Pricing and regional pricing set in Steamworks (`POL-004`); no in-game purchases to configure.
- [ ] Store page review, release date and launch announcement scheduled; review-response and incident owners named.
- [ ] Update process: version/tag, save migration, patch notes template, rollback procedure, post-change test checklist documented.

### 90-day post-launch plan (Standard checklist)

| Window | Focus | Actions | Rollback / kill switch | Review |
|---|---|---|---|---|
| Weeks 1-2 | Monitor and hotfix | Watch Steam discussions, reviews, refunds, platform crash reports and support contact; fix P0/P1 within 48 h (`ASM`) via patch builds; respond to reviews within 3 business days (`ASM`). | Roll back default branch to previous known-good build if a hotfix regresses; no server kill switch needed. | Daily triage during week 1; weekly summary. |
| Weeks 3-4 | Tune difficulty and accessibility | Analyze verbal/survey feedback and review themes; tune hint timing, aim sensitivity defaults, material readability or level geometry through DEC; no pay/ads introduced. | Revert specific data/level asset to prior version via patch; full regression before patch. | End of week 4 go/no-go for Update 1. |
| Weeks 5-8 | Optional Update 1 (quality/accessibility/localization if approved) | Ship fixes and approved language(s)/Steam Deck check; run full tests, accessibility checks, save migration and store update. | Keep previous build as Steam beta rollback; feature flags not needed offline; revert patch if crash/regression rises. | Post-update metric review after 1 week. |
| Weeks 9-12 | Optional Update 2/3 and satisfaction review | If approved: extra Echo Log vignettes/routes or platform conveniences; otherwise monitor and maintain. Review Thank You Test, fairness and accessibility feedback; update risk register and plan next steps without obligation. | Same patch rollback; no seasonal events or live-service dependencies to disable. | End-of-90-day review with owner sign-off. |

No seasonal events, fake urgency, guilt notifications, paid-only progress or dark patterns are planned. Any future change must pass a fresh ethics re-audit.

## 5. Legal, privacy and compliance

### Ethics / policy summary

`ethics-audit.md` contains 60 rows `ETH-001..ETH-060`, all PASS at design stage with **0 open FIX**, covering `EQ-01..EQ-21`. Compliance sign-off is owned by the product owner with legal/privacy review before submission; release-candidate re-audit is required (`TC-ETH-001`). No mechanic launches with an open FIX. Thank You Test statement is recorded in `ethics-audit.md`.

### Age rating and content descriptors

- **Target audience:** 10+ general/family audience (`ASM-005`); target ESRB E10+ (Fantasy themes mild, if any) and PEGI 7 as assumptions pending official review (`OQ-004`, `POL-005`, `POL-006`).
- **Content descriptors prep:** non-violent puzzle; no blood, gore, weapons, horror, suggestive content, profanity, alcohol, tobacco, drugs, gambling, loot boxes, in-game purchases, ads, UGC, chat or data sharing. Mild cartoon peril is limited to Bobo drifting off a floating edge and being gently recalled; no character is harmed. A friendly character (Nim) makes a past mistake out of fear; tone is gentle and non-frightening.
- **Child-directed status:** not specifically child-directed; general 10+ audience. No ads, purchases, accounts, external links or data collection exist, so parent gate, COPPA/GDPR-K consent and behavioural-advertising rules are N/A; verify any platform family/age requirements at submission (`POL-005`, `POL-006`, `POL-010`).
- **AI disclosure:** art/audio generated with AI assistance must be disclosed in store content survey and licence register; commissioned work must include IP ownership assignment (`POL-012`, `ASM-017`).

### Privacy policy outline and data inventory

**Data inventory (launch build):**

| Data item | Purpose | Required? | Legal basis (indicative, legal review pending) | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save file (`save_v1.json`, `save_v1.bak`) | Store level completion, stars, Memory Echoes, story/restoration flags, settings | Required for progress persistence; game still playable without saving | Performance of contract / legitimate interest in local game functionality; no personal data collected | Player's own device | Nobody; never uploaded | Until player resets save or deletes file | Settings > Data > Reset Save, or delete local file; uninstall removes app data folder unless kept | N/A — local-only, no analytics/ads consent | No personal data; no child data collected |
| Local log files (development builds only) | Debug and QA diagnosis; sanitized, no content paths? Release logs only sanitized error category | Optional in release | Legitimate interest in stability; no personal data | Player's device | Nobody | Overwritten each session or deleted on exit | Delete log folder; no logs in release beyond standard OS crash handling | N/A | No personal data |
| Steam platform data (client-side) | Distribution, launcher, optional overlay, platform crash/refund handling by Steam client | Platform requirement outside game | Valve Steam subscriber agreement and privacy policy (`POL-007`) | Steam client, not the game code | Valve per Steam policy | Per Steam policy | Per Steam account/privacy tools | N/A for game | Per Steam policy |
| Analytics / telemetry events | None | No | N/A | None | None | None | None | No consent gate because no collection | No data |
| Ads / IAP / account / location / contacts / microphone / camera / photos | None | No | N/A | None | None | None | None | N/A | No access requested |

**Privacy notice outline:** (1) who publishes the game and support contact; (2) the game collects **no** analytics, accounts, personal data, location, contacts, microphone, camera or advertising identifiers; (3) progress and settings are stored only in a local save file on the player's device and are not transmitted; (4) Steam client processing is governed by Valve's privacy policy; (5) how to delete local save/settings via Settings > Reset Save or by removing the local files; (6) children's privacy — no personal data collected, no behavioural advertising; (7) changes to the notice and effective date; (8) rights/contact and how to make a request (even though no personal data is held); (9) data security note (no secrets in client, no PII in logs). Regional requirements (GDPR, CCPA/CPRA, COPPA, platform data safety) are verified with legal review before submission (`POL-010`). No data is sold or shared; no third-party SDK is bundled.

### Ads and IAP disclosures

The store page and packaging state plainly: **no in-game purchases, no ads, no loot boxes, no subscriptions**. Price is set on Steam and controlled by the store; refunds follow Steam policy (`POL-004`). No in-game store, currency or purchase prompt exists; support/refund path is Steam support plus the published support contact.

### Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fredoka font | Google Fonts / OFL upstream | Font | SIL Open Font License 1.1 | Yes | Per OFL (credits/licence file) | Permitted under OFL | Licence file to download and store before build (`OQ-007`) | Pending proof |
| `LIC-002` | Atkinson Hyperlegible font | Braille Institute / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Per OFL (credits/licence file) | Permitted under OFL | Licence file to download and store before build (`OQ-007`) | Pending proof |
| `LIC-003` | Unity 6 LTS Editor and runtime | Unity Technologies | Engine | Unity licence terms (verify commercial seat terms) | Verify seat plan | Per Unity terms | Per Unity terms | Unity account/seat proof at bootstrap | Pending |
| `LIC-004` | Input System package | Unity Technologies | Code package | Unity Companion License | Yes under Unity licence | No extra | Permitted within Unity | Package manifest + licence file | Pending bootstrap |
| `LIC-005` | Universal Render Pipeline (2D Renderer) | Unity Technologies | Code package | Unity Companion License | Yes under Unity licence | No extra | Permitted within Unity | Package manifest + licence file | Pending bootstrap |
| `LIC-006` | Addressables package | Unity Technologies | Code package | Unity Companion License | Yes under Unity licence | No extra | Permitted within Unity | Package manifest + licence file | Pending bootstrap |
| `LIC-007` | TextMeshPro / UGUI 2.0 | Unity Technologies | Code package | Unity Companion License | Yes under Unity licence | No extra | Permitted within Unity | Package manifest + licence file | Pending bootstrap |
| `LIC-008` | Unity Test Framework | Unity Technologies | Code package | Unity Companion License | Yes under Unity licence | No extra | Permitted within Unity | Package manifest + licence file | Pending bootstrap |
| `LIC-009` | Original art, UI and VFX (`AST-*`, `STORE-*`) | Project-owned; AI-assisted or commissioned per prompt batch | Art | Project ownership; AI disclosure per batch (`POL-012`) | Yes | No third-party attribution required for project-owned work | Project-owned | Source files + generation/commission records + assignment contracts; register proof pending | Pending production |
| `LIC-010` | Original SFX and character vocal-like tones (`SFX-*`) | Project-owned; generated or commissioned | Audio | Project ownership; AI disclosure per batch | Yes | None for project-owned work | Project-owned | Source files, generation/commission records, contracts | Pending production |
| `LIC-011` | Original music and stems (`MUS-*`) | Project-owned; composed or commissioned | Audio | Project ownership; AI disclosure per batch | Yes | None for project-owned work | Project-owned | Project files, composition/commission agreements | Pending production |
| `LIC-012` | Build and repository tooling (Python stdlib, Git LFS, Steamworks distribution wrapper) | Python Software Foundation, GitHub, Valve | Tool / platform | PSF licence, Git LFS MIT, Valve Steamworks terms (verify current) | Tools not shipped; distribution per Steam terms | Per tool licences if redistributed | N/A | Locked tool versions and platform agreement | Pending final verification |

All fonts, art, audio and packages must have proof stored before beta. No copied assets, ripped music, stock images, trademarked characters or unlicensed sound libraries are permitted. AI-generated content disclosure must be accurate.

### IP clearance

- **Trademark/name search:** pending (`OQ-003`); search "Bounce Billiards", "The Last Rebound" and "Bobo" in relevant game/software classes and target markets before art production scale; record findings and keep an alternate title list.
- **Similarity check:** compare mechanics, art, characters, UI and audio against existing games in the puzzle/physics genre; the game's identity is collision-as-language plus Echo capture/replay/fuse and world restoration, not a licensed or cloned property. Document comparison outcomes; no existing game names or characters in store copy without nominative legal review.
- **Ownership:** every commissioned piece has a written assignment; staff/contractor IP terms confirmed; contributor licences recorded.

### Terms, support and incident handling

- **Terms/EULA:** short plain-language terms covering single-user licence, no warranty beyond statutory rights, local save behaviour, no online services, acceptable use (none beyond law), and Steam terms precedence where applicable; legal review required before launch.
- **Support:** support contact published on store page and in FAQ; response targets: P0/data-loss reports acknowledged within 24 h (`ASM`), other support within 3 business days (`ASM`); FAQ covers save location/backup, graphics/performance, accessibility settings, controller, refunds via Steam, known issues.
- **Security/privacy incident process:** detect/report → contain (rollback build/default branch to previous build if client-caused, remove affected asset) → notify product owner and legal reviewer → fix and test → publish plain-language notice if user impact → document in Decision Log/incident record. No server-side kill switch exists; rollback is client build rollback. No secrets in client, no PII in logs, no unnecessary permissions.
- **Review response:** monitor Steam reviews after launch; respond respectfully to accessibility, save or performance themes; never argue with or shame players; track recurring issues as risks/backlog.

## 6. Sign-off and handoff

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | User (to confirm OQ-001/OQ-006) | Design package accepted for planning; production/launch approval pending | 2026-12-24 (design handoff) | Budget, platform, business model confirmation pending |
| Producer | Producer (role) | Production checklist and milestones drafted | 2026-12-24 | Store/legal/rating sign-off pending |
| Design lead | Design lead (role) | Design baseline complete at design level | 2026-12-24 | Playtest/difficulty evidence pending |
| Technical lead | Technical lead (role) | Technical baseline and CI plan ready to bootstrap | 2026-12-24 | Unity patch pin, performance, determinism proof pending |
| Art / audio lead | Art/audio lead (role) | Asset and audio specifications complete | 2026-12-24 | Licence proof, asset production, loudness measurement pending |
| QA lead | QA lead (role) | Test plan and Gate 4/6 protocol accepted | 2026-12-24 | All build-dependent tests pending |
| Legal / privacy reviewer | To be engaged | Not yet reviewed | — | Privacy notice, EULA, IP/trademark, rating and policy re-verification pending (`OQ-003`, `OQ-004`, `ASM-022`) |

**Documentation handoff:** complete package in `.docs/gameplan/`; regenerate docs with `tools/build_artifacts.py`, `build_levels.py`, `build_narrative.py`, `build_registers.py`, `build_qa.py`, `build_id_registry.py`; validate with `tools/verify_level_solutions.py` and `tools/validate_package.py`; `GAME-DESIGN.md` is the master snapshot at handoff.

## 7. Acceptance criteria

- [x] Every platform policy item has a `POL` row with source, date, owner and next review (12 rows in `registers/policy-register.md`); unverified values carry conservative wording and "verify current platform policy".
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified for Steam/Windows with asset IDs, dimensions, file names, locale variants and owners.
- [x] Soft launch plan has a 3-week window (`ASM`), 20-50 participants, metrics and Proceed/Tune/Fix/Stop gates (`ASM`), plus a launch/update checklist.
- [x] MVP scope, cut list, roles, milestones, budget assumptions and 15-row risk register exist; post-launch backlog 1-3 is defined as optional and not promised.
- [x] Age rating target, content descriptors, privacy policy outline, data inventory, children's rules (no data/ads/purchases), and ads/IAP disclosures are specified.
- [x] Every third-party asset/package has a licence-register row (`LIC-001..LIC-012`); proof status is explicit and pending where applicable.
- [x] Trademark and similarity check is listed as pending with owner and milestone (`OQ-003`); no clearance is falsely claimed.
- [x] 90-day post-launch plan has monitoring, tuning, updates, rollback/kill-switch procedure and review cadence.
- [x] Legal/privacy sign-off owner and status are recorded as pending; no legal approval is fabricated.
- [x] Store copy contains no guaranteed retention, revenue or addiction claims; all copy is accurate and non-manipulative.
- [x] **Compliance note:** release/legal/production planning is complete at Standard checklist level. Legal review, trademark search, official age rating, licence proof, Steamworks policy re-verification, store submission and production approvals remain `HOLD — verification pending`; no release readiness is claimed.
