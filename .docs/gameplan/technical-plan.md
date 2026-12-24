# Technical Plan — Bounce Billiards: The Last Rebound

Owner of the Unity baseline, assembly and scene boundaries, key systems (`SYS-*`), save/load, migration, performance budgets, platform adaptation, build/CI/release/rollback and debug stripping. General Unity standards are owned by `references/unity-production-standards.md`; physics rules by `simulation.md`; implementation sequencing by `implementation-plan.md`; QA cases by `test-notes.md`.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS (6000.x LTS line) | Pin the latest verified Unity 6 LTS patch at project bootstrap (OQ-005); record exact patch in `BUILD.md` and `Packages/manifest.json`. Do not upgrade mid-production without a DEC. | Stability and long-term support | Technical lead |
| Render pipeline | Universal Render Pipeline (URP) 2D Renderer | Pin URP package version at bootstrap with Unity 6 LTS; 2D Renderer, HDR off, MSAA off, no post-processing bloom; vignette/glow are pre-authored sprites/VFX | 2.5D sprite performance and consistent look | Technical lead |
| Scripting backend | IL2CPP, x64 | Release and beta builds use IL2CPP; Mono allowed only for Editor iteration | Performance and stripping | Technical lead |
| Minimum OS | Windows 10 22H2 (64-bit), Windows 11 (64-bit) | Verify Microsoft support lifecycle before launch (`POL-008`) | Steam PC target | Technical lead |
| Input | Unity Input System package | Pin package version at bootstrap; `InputRouter` maps keyboard+mouse and XInput-compatible gamepad to gameplay intents; no legacy Input Manager reads | Device parity and rebinding-friendly intents | Technical lead |
| UI text | TextMeshPro (UGUI 2.0) | Fredoka and Atkinson Hyperlegible font assets with fallbacks; all strings via keys | Crisp text, accessibility scaling | UI developer |
| 2D tools | SpriteRenderer, 2D collider math in custom `SimCore2D`, no Unity `Rigidbody2D`/`Physics2D` for outcomes | Pure 2D plane at Z=0; presentation sprites only | Determinism and reproducibility | Technical lead |
| Data format | ScriptableObjects for authored level/chapter/material data; JSON export `bounce-level/1` | Versioned schema in `levels.md`; runtime loads validated data; save JSON `save_v1` | Designer workflow, diffable content, validation | Technical lead |
| Content delivery | Addressables for chapter sprites, music and level scenes; core UI/fonts in always-loaded group | Pin Addressables version at bootstrap; one chapter loaded at a time; unload on Map return | Memory budget and chapter streaming | Technical lead |
| Localization | Keyed JSON string tables + `LocalizationService` (no external localization package dependency at launch) | Launch language `en`; keys such as `ui.menu.continue`, `story.stb_001.l1`; pseudo-locale and fake-long test locale supported | Simple English launch with future-ready keys | Technical lead |
| Testing | Unity Test Framework (EditMode + PlayMode) + Python package validators | Pin UTF version at bootstrap; EditMode for domain, PlayMode for flow and physics replay | Automated regression and determinism proof | QA lead |
| Version control | Git + Git LFS for PSD/AI/WAV/source project files; GitHub `WaterWheelSite/bounce-billiards` | `main` protected; feature branches; semantic tags | Team workflow and reproducible source | Technical lead |
| CI | GitHub Actions | Python package validation on push/PR (`.github/workflows/validate-package.yml`); Unity build workflow added once the Unity project exists | Early validation, artifact reproducibility | Technical lead |
| Build target | Windows x64 standalone (`StandaloneWindows64`) | One launch platform; no WebGL/mobile/console build in launch scope | Scope control (`ASM-002`) | Technical lead |

**External dependencies:** Unity 6 LTS, URP 2D, Input System, Addressables, TextMeshPro/UGUI 2.0, Unity Test Framework, Git LFS. No ad, analytics, IAP, consent, notification, network, cloud-save or crash-reporting SDK is included at launch. Every third-party package and font is recorded in the licence register (`release-legal.md`).

## 2. Architecture, scenes and assembly boundaries

**Layers (dependency direction inward):**

- `Game.Domain` — pure C# class library (no UnityEngine except `Vector2d` value type). Owns `SimCore2D` physics, material profiles, collision shapes, Echo Ring rules, compound vector math, level rule evaluation, stars, attempt state and save-independent progression types. Fully unit-testable in EditMode.
- `Game.Application` — use cases and orchestration: start level, route input intents, execute launch/replay/fuse, apply level results, drive story/restoration/ending callbacks, update save snapshots, open hint/assist. Depends on Domain and interfaces only.
- `Game.Infrastructure` — file save (`SaveService`), keyed localization, input adapter, audio file loading, settings persistence, platform-free file paths. No network or platform monetization code.
- `Game.Content` — ScriptableObjects for `LevelDefinition`, `ChapterDefinition`, `MaterialProfile`, `TutorialStep`, `StoryBeat`, `EchoSourceDefinition`, plus exporters and runtime validators.
- `Game.Presentation` — MonoBehaviours for scene bootstrap, `BoboView`, `SurfaceView`, `SealView`, `EchoSourceView`, `CradleView`, `SocketView`, `RotorView`, `BridgeView`, `GoalWellView`, `MoteView`, `CameraRig`, `VfxPool`, `UIManager`, screen controllers, `AudioHapticsManager`, `SettingsAccessibilityService`.
- `Game.DebugTools` — debug overlay, cheats and replay inspector, excluded from release builds (section 8).
- `Game.Tests` — EditMode domain tests, PlayMode flow tests, content/replay tests.

**Scenes:** `Boot` (bootstrap, `AppRoot` services, splash), `Menu` (main menu, settings, Echo Log, credits), `Map` (world/chapter map, level intro), `Gameplay` (level scene loaded additively by chapter with HUD and overlay canvases), `Ending` (choice, epilogue, credits transitions). `AppRoot` persists services and `UIManager` across scenes; gameplay scene unloads cleanly on return to Map, releasing chapter Addressables handles and pools.

**Assembly definitions:** `Game.Domain.asmdef`, `Game.Application.asmdef`, `Game.Infrastructure.asmdef`, `Game.Content.asmdef`, `Game.Presentation.asmdef`, `Game.DebugTools.asmdef` (Editor/Development only via define constraint and build exclusion), `Game.Tests.EditMode.asmdef`, `Game.Tests.PlayMode.asmdef`. Domain and Application do not reference Presentation or UnityEngine UI. Tests reference Domain/Application directly.

**Event flow:** `InputRouter` → intent → `LevelSession` (Application) → `SimCore2D` step (Domain) → `DomainEvent` list → `LevelPresentation`/`UIManager`/`AudioHapticsManager` consume events. Presentation never writes domain state. Events are plain structs; no per-frame heap allocations in gameplay hot paths.

**Pooling and cleanup:** `VfxPool` capacity 200 particles per type; HUD counters update by reference; level colliders are structs in a preallocated array; all Addressables handles, event subscriptions and audio sources are released on scene unload; no `FindObjectOfType` in gameplay.

## 3. Key systems

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| `SYS-001` Input Adapter | Map keyboard/mouse/gamepad to aim, power, launch, cancel, Echo Wheel, recall, pause, hint, reset intents; device glyph switching; rebinding-ready action map. | `InputRouter` events: `AimChanged`, `PowerChanged`, `LaunchPressed`, `CancelPressed`, `EchoActionPerformed`, `RecallHeld`, `PausePressed`, `HintPressed`, `ResetHeld`. | No gamepad → keyboard/mouse still work; disconnect during play → pauses and opens `SCR-SYSTEM-01`; focus loss → cancel aim and pause; no network. | `TC-INP-001..004`, `TC-PLAT-003`, input test adapter injecting intents. |
| `SYS-002` Game Flow / State Machine | Boot → Menu → Map → Level Intro → Gameplay (`REST/AIM/FLIGHT/SETTLE/ECHO_OPEN`) → Solved/Retry/Story/Choice/Epilogue; overlay stack; quit confirmations. | `LevelSession` methods: `StartLevel`, `ApplyIntent`, `Tick`, `ResetAttempt`, `Pause`, `Resume`, `CompleteLevel`, `ConfirmEnding`; events `StateChanged`, `LevelSolved`, `AttemptFailed`. | Any unexpected exception → safe return to Map with backup save and friendly `SCR-SYSTEM-01`; no state trap. | `TC-UI-001..002`, `TC-GP-010..011`, `TC-GP-017`, `TC-GP-019`; state-machine unit tests. |
| `SYS-003` Deterministic Physics Simulator | Fixed 120 Hz `SimCore2D` step, swept circle collisions, drift, rest/recall, contact ordering, state hash. | `ISimCore`: `Step(LevelState, dt) -> StepResult`; `Reset(LevelDefinition)`; `ComputeHash()`. | Flight capped at 8.0 s and bounded by level bounds; max 8 catch-up steps; pause freezes; no randomness; no Unity physics. | `VAL-SIM-01..05`, `TC-GP-002..003`, `TC-GP-014`, `TC-GP-020`; EditMode and PlayMode replay. |
| `SYS-004` Collision & Material Rules | Material profiles, normal/tangent response, speed cap, contact thresholds, swept segment/arc/capsule tests. | `MaterialProfile` data; `CollisionResolver.Resolve(...)`; `IContactRule`. | Invalid surface data rejected at load; unknown material falls back to safe error state, never silently to rubber. | `VAL-SIM-01`, `TC-GP-002`, `TC-GP-009`; property tests for speed cap and reflection. |
| `SYS-005` Level Rules / Objective Evaluator | Seal pips, Echo Source capture/drain, cradle/socket matching, rotor/bridge latches, Mote pickup, Goal Well gate, stars, win/fail precedence. | `LevelRules.ApplyContact(...)`, `LevelRules.EvaluateGoal(...)`, `LevelRules.ComputeStars(...)`. | Goal before seals stays locked; zero shots never occurs at start; failed goal check never throws; Reset restores attempt state deterministically. | `VAL-SIM-03/04`, `TC-GP-003..013`, `TC-GP-019`; boundary unit tests. |
| `SYS-006` Level Loader & Content Validator | Load `LevelDefinition` by stable ID from Addressables; validate schema, refs, bounds, overlaps, nodes, music/story/restoration IDs before starting. | `ILevelRepository.Load(levelId) -> LevelDefinition`; `LevelValidator.Validate(level) -> ValidationReport`. | Invalid level → dev build error with report; release → skip to Map with friendly recovery and keep previous level available; no crash. | `TC-LVL-002..004`; EditMode validator tests; Python `validate_package.py`. |
| `SYS-007` Hint & Assist System | Generate tier 1-3 hints from canonical solution; track failed attempts; offer free auto-assist after 3 fails; extend preview option. | `HintProvider.GetHint(levelId, attemptState, tier)`; `AssistService.OnAttemptFailed()`; events `HintShown`, `AssistOffered`. | Hint data missing → disable hint with reason "Hint unavailable" rather than wrong hint; no purchase/network path. | `TC-GP-016`, `TC-LVL-005`; canonical hint replay test. |
| `SYS-008` Save System | Load/save `save_v1` JSON atomically with backup, checksum, version, migration; persist completion, stars, echoes, story, endings, settings, tutorial flags. | `ISaveService.Load() -> SaveData`; `Save(SaveData)`; `TryRecover()`; events `SaveRecovered`, `SaveFailed`. | Corrupt primary → load backup; both corrupt → fresh save with notice; storage full → keep previous save and show friendly dialog; future version → read-only safe notice; no clock/online dependency. | `TC-SAVE-001..004`, `TC-UI-005`, `TC-GP-017`; fault-injection adapter. |
| `SYS-009` UI Manager / Screen Stack | Screen navigation, modal stack, focus trap, 300 ms debounce, back handling, focus restore, top-first popup closure, toast queue. | `UIManager.Push(screen, payload)`, `Pop()`, `ShowModal`, `CloseTop`, `ShowToast`; events `ScreenChanged`, `FocusRestored`. | Missing screen asset → log and return to Menu; rapid input ignored; focus never lost; no dead-end screen. | `TC-UI-001..006`, `TC-ANM-002`; PlayMode navigation tests. |
| `SYS-010` Camera Rig / 2.5D Layers | Orthographic side-view framing, aim push, intro push, four-layer parallax factors 0.15/0.35/0.70/1.15, sorting layers and foreground mask. | `CameraRig.SetMode(Explore/Aim/Intro)`, `SetChapter`, `SetParallaxEnabled`; layer config asset. | Reduced motion disables drift/parallax; missing layer → static background; aspect resize reflows camera width. | `TC-ANM-003`, `TC-UI-006`, `TC-PLAT-002`, `TC-ART-002`. |
| `SYS-011` Audio & Haptics Manager | Play/stop SFX and music layers, variant rotation, pitch humanization, ducking/quiet dip, crossfades, mixer groups, voice cap, haptics map and toggle, focus handling. | `IAudioManager.PlaySfx(id, variantContext)`, `PlayMusic(id, layerMask)`, `Duck(group, dB, ms)`, `SetMixer`, `PlayHaptic(id)`; event `AudioFocusLost`. | Missing audio asset → silent fallback without crash and logs ID; focus loss mutes/pauses; haptics unsupported → toggle hidden or no-op; no network audio. | `TC-AUD-001..003`, `TC-A11Y-007`, audio event recorder adapter. |
| `SYS-012` Narrative & Story Player | Play STB beats (2 lines, skippable, replayable), record seen beats, trigger epilogues and restorations, store ending choice. | `StoryPlayer.PlayBeat(beatId, onDone)`, `PlayEnding(endingId)`, `RestorationService.Play(restoreId)`; events `BeatSeen`, `RestorationStarted`. | Missing portrait/beat → text-only safe fallback; skip always available; reward state saved before restoration animation. | `TC-GP-018`, `TC-NAR-001..005`, `TC-GP-019`. |
| `SYS-013` Echo Ring / Inventory | Two-slot token list, capture, drain, drop, matching cradle/socket checks, compound vector; HUD read model. | `EchoRing.TryCapture(source)`, `Drop(index)`, `CanReplay(echo, node)`, `Fuse(i, j) -> CompoundResult`, `Consume(...)`. | Full ring skips capture with reason; invalid fuse/replay returns reason string; ring never exceeds 2; deterministic slot order. | `VAL-SIM-03/05`, `TC-GP-005..008`, `TC-UI-003..004`. |
| `SYS-014` Settings & Accessibility | Store/apply audio, haptics, reduced motion, high contrast, colourblind palette, text scale, input prompts, extended preview, aim sensitivity; reset save/tutorial. | `SettingsService.Current`, `Apply(settings)`, `Changed` event; `AccessibilityProfile` data. | Settings file corrupt → defaults with notice; changes apply immediately; rejecting/absent services N/A because none exist. | `TC-UI-005`, `TC-A11Y-001..007`, `TC-UI-006`. |
| `SYS-015` Localization String Table | Load keyed JSON per language, resolve keys, fallback to `en`, format numbers/plurals, pseudo/fake-long locale for tests. | `ILocalization.Get(key, args)`, `SetLocale(code)`; string table assets. | Missing key → visible `[key]` in development and English fallback in release with log, never blank UI; no network translation. | `TC-LOC-001..002`, `TC-A11Y-005`. |
| `SYS-016` Performance & Diagnostics | Frame timing, GC, draw calls, memory, state hash, replay log writer, debug overlay only in development; no PII. | `PerfMonitor`, `ReplayLog` (level ID, input hash, state hash, node, tick), `DebugOverlay`. | Diagnostics never alter gameplay; disabled in release except local state hash for QA build; logs contain no PII. | `TC-PERF-001..003`, `TC-GP-020`, `TC-REL-002`. |
| `SYS-017` Build, CI & Content Validation | Run Python validators, Unity EditMode/PlayMode tests, content validation, IL2CPP build, size check, debug strip scan, artifact archive. | CI workflow files; build scripts; `BuildReport.json`. | CI failure blocks merge; Unity license unavailable → job fails clearly, no false green; no secrets committed. | `TC-QA-001`, `TC-REL-002`, `TC-AS-001`, `TC-LVL-002..004`. |
| `SYS-018` Debug & QA Tools | Cheat menu, state overlay, slow motion, canonical hint ghost, hitbox view, unlock/clear save; development builds only. | `CheatMenu` (development only), `DebugOverlay`, `ReplayInspector`. | Not compiled into release; release hotkeys unbound; release build scan fails if symbols/prefabs remain. | `TC-REL-002`; release artifact scan. |

**Platform services:** Ads, IAP, analytics, consent, notifications and cloud save are **not present** (premium offline game, DEC-011). If any is ever proposed, it must sit behind an interface with offline and no-service fallbacks and pass a DEC plus ethics re-audit before implementation. Core gameplay has zero platform-service dependency and runs offline when launched; Steam distribution wrappers are external to the core.

## 4. Save/load, versioning and migration

- **Save file:** `save_v1.json` under `%USERPROFILE%\AppData\LocalLow\WaterWheelSite\BounceBilliards\`; backup `save_v1.bak`; temporary `save_v1.tmp`. Maximum size 256 KB; UTF-8 JSON; keys sorted for deterministic checksum.
- **What is saved:** `schemaVersion` (1), `checksum` (FNV-1a over canonical payload without checksum), `completedLevels` map by level ID with `bestStars`, `bestShots`, `optionalEchoes`; `optionalEchoes` global set; `endingChosen` (`ENDING-01`, `ENDING-02` or null); `seenStoryBeats`; `restorationsSeen`; `tutorialFlags`; `assistChoice` per level; `settings` (master/music/sfx volume, master/muted, haptics, reducedMotion, highContrast, colourblindMode, textScale, extendedPreviewDefault, inputPromptMode, aimSensitivity); `lastPlayedLevel` (for Continue focus only). No currency, consent, ad, purchase, streak or telemetry fields exist.
- **Example payload:**

```json
{
  "schemaVersion": 1,
  "checksum": "fnv1a64:0123456789abcdef",
  "completedLevels": {
    "LVL-01-01": {"bestStars": 3, "bestShots": 2, "optionalEchoes": []},
    "LVL-01-02": {"bestStars": 3, "bestShots": 2, "optionalEchoes": ["MEM-01"]}
  },
  "optionalEchoes": ["MEM-01"],
  "endingChosen": null,
  "seenStoryBeats": ["STB-001", "STB-002", "STB-003"],
  "restorationsSeen": ["RESTORE-01"],
  "tutorialFlags": ["tut_aim_done", "tut_seal_done"],
  "assistChoice": {},
  "settings": {
    "master": 0.8, "music": 0.7, "sfx": 0.8, "muted": false,
    "haptics": false, "reducedMotion": false, "highContrast": false,
    "colourblindMode": "off", "textScale": 1.0,
    "extendedPreviewDefault": false, "inputPromptMode": "auto", "aimSensitivity": 1.0
  },
  "lastPlayedLevel": "LVL-01-03"
}
```

- **When saved:** after level completion before "Progress saved" is shown; after settings change (debounced at most 1 write per 0.5 s); after a story beat is first marked seen; after ending confirmation; on clean Pause/quit; never per physics tick and never mid-flight.
- **Atomic write procedure:** (1) serialize canonical payload; (2) compute checksum; (3) write to `save_v1.tmp` and flush/close; (4) if existing `save_v1.json` is valid, copy it to `save_v1.bak.tmp` then replace `save_v1.bak`; (5) replace `save_v1.json` with `save_v1.tmp`; (6) emit `Saved` only after all steps succeed. On failure, keep previous primary/backup and emit `SaveFailed` for `SCR-SYSTEM-01`.
- **Load procedure:** read primary → verify schemaVersion and checksum → if fail, read backup → if backup valid, recover, keep it as primary and notify once via `SaveRecovered`; if both fail, start fresh save with notice and preserve corrupt files as `.corrupt` for support without personal data. If `schemaVersion > current`, load read-only, show "This save is from a newer version" and refuse to overwrite.
- **Migration chain:** migrations are pure functions `Migrate_vN_to_vN+1(dict) -> dict` applied in order; each adds defaults for new fields and never reads missing data as fatal. Example: future `v2` adds `accessibility.cameraShakeStrength` default `0.0` and renames `settings.textScale` from numeric to enum `"100"|"125"|"150"`; `migrate_1_to_2` maps `1.0 -> "100"`, `1.25 -> "125"`, `1.5 -> "150"` and preserves all completion sets. Every migration has a fixture test (`TC-SAVE-002`).
- **Clock manipulation:** no daily rewards, streaks, timers, offline earnings or purchase timers exist; the app never reads wall-clock time for gameplay or progression, so changing the device clock has no effect. Save `lastPlayedLevel` is not a timestamp.
- **Offline / cloud:** game is fully offline and playable without network; no cloud save, no account, no Steam Cloud at launch (`ASM-021`). Reinstalling loses local progress unless the player manually backups; this is documented in FAQ. Steam Cloud is an optional post-launch backlog item (OQ-011).
- **Save tests:** kill mid-write, corrupt primary, delete primary, read-only/full storage, rapid saves, future version, migration fixtures, mid-flight quit, reinstall (TC-SAVE-001..004).

## 5. Determinism and repeatability

The exact approach is owned by `mechanics.md` section 5 and `simulation.md` sections 3-4: custom deterministic `SimCore2D` in double precision at fixed 120 Hz, no `Rigidbody2D`/`Physics2D` for outcomes, no randomness, contacts sorted by `(timeOfImpact, colliderId)`, accumulator capped at 8 substeps, state hash over tick/state/shots/Bobo state/ring/seals/motes/sources/rotors/bridges. **Unity physics may differ across devices and frame rates — therefore it is not used for gameplay outcomes.** Required proof: 100 repeated runs of representative canonical levels on two device classes (low-end integrated and target desktop) must produce identical state hashes, shot counts, seal states and rest nodes, with Bobo final position within 0.01 m (`TC-GP-020`, `REQ-034`). Replay logs store level ID, input-sequence hash, state hash, final rest node and tick so QA can compare runs; logs contain no personal data.

## 6. Performance budgets

Starting budgets are `ASM-018`, measured on release-like IL2CPP builds with a 30-minute soak. The target is **60 FPS, never below 30 FPS**, on every supported class (laptops should be on AC power with representative thermal state).

| Metric | Low-end integrated (Iris Xe, 8 GB RAM, SSD) | Target desktop (GTX 1650/1660, 16 GB RAM, SSD) | High desktop (RTX 3060, 16 GB RAM, NVMe) | Notes |
|---|---|---|---|---|
| Target FPS | 60 target, never below 30 | 60 target, never below 30 | 60+ (VSync option) | Frame time budget 16.67 ms target, 33.3 ms floor. |
| Draw calls | <= 120 | <= 150 | <= 180 | Sprite atlases, batching, no per-object UI canvas. |
| Working memory | <= 900 MB | <= 1.2 GB | <= 1.5 GB | Includes Unity runtime and Mono/IL2CPP heap. |
| Texture memory | <= 380 MB | <= 420 MB | <= 420 MB | One chapter loaded at a time via Addressables. |
| Audio memory | <= 96 MB | <= 128 MB | <= 128 MB | Music streamed, SFX compressed in memory. |
| Install / build size | <= 1.8 GB | <= 1.8 GB | <= 1.8 GB | Verify store size limits at submission (`POL`). |
| Cold start to Main Menu | <= 8 s | <= 6 s | <= 5 s | Warm OS cache acceptable; record both. |
| Level load time | <= 1.5 s | <= 1.0 s | <= 0.8 s | Map → playable after Begin. |
| Restart time | <= 0.8 s | <= 0.6 s | <= 0.5 s | Retry/Reset to playable (mechanics target under 1 s). |
| GC allocation per frame in gameplay | <= 1 KB average, no recurring spike > 8 KB | <= 1 KB average | <= 1 KB average | No per-frame allocations in hot paths. |
| 30-minute soak | No leak, stable FPS, memory within budget | Same | Same | Cycle menus, levels, Echo Wheel, hints, restorations, story. |
| Battery / heat | Check laptop thermals for throttling below 30 FPS | Check GPU/CPU temps | Check fans | Desktop build; no mobile battery target. |

**Memory-warning and context-loss:** PC memory warning is unlikely under 900 MB; if the OS signals low memory, release unloaded chapter Addressables bundles, VFX pools and music streams and show a friendly retry. No WebGL context-loss path exists because WebGL is not a target.

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save / lifecycle notes |
|---|---|---|---|---|---|---|
| Windows 10 22H2 / Windows 11 64-bit (Steam) | `StandaloneWindows64` IL2CPP x64; installer/zip via Steam depot; <= 1.8 GB `ASM`; verify current Steam depot rules (`POL-003`) | 25-40 min sessions, 2-4 levels; offline | None within launch scope; no Steam Cloud/achievements at launch | Keyboard+mouse and XInput-compatible gamepad; prompt glyph auto-switch; hot-plug detection | N/A — no ads, no purchases, no platform monetization flow | Save under LocalLow; atomic + backup; focus loss pauses/mutes; alt-tab, lock, monitor change tested; no admin rights needed for normal play. |

**Minimum supported OS:** Windows 10 22H2 and Windows 11 64-bit; verify current Microsoft lifecycle (`POL-008`) and Steam requirements before launch. **Steam Input / gamepad:** XInput-compatible gamepad at launch; DualShock/DualSense via Steam Input is verified at beta as an OQ-008/OQ-009 check. **Steam Deck / Proton:** not a launch requirement; evaluate after launch (OQ-009). **No mobile, console, WebGL, VR/XR or macOS builds exist in launch scope.**

## 8. Build, CI, release, rollback and debug stripping

**Versioning:** semantic version `MAJOR.MINOR.PATCH` plus build number, e.g. `0.1.0+100`; artifact name `bounce-billiards_win64_<version>_<build>.zip`; tag `v0.1.0` on the release commit. Branch strategy: `main` protected, feature branches, PR review required, semantic version tag at milestone.

**Reproducible build steps (to run once the Unity project exists):**

1. Install pinned Unity 6 LTS patch from `BUILD.md` and restore `Packages/manifest.json` + `packages-lock.json`.
2. Run package checks: `python tools/verify_level_solutions.py` and `python tools/validate_package.py`.
3. Run Unity EditMode tests: `Unity.exe -batchmode -nographics -projectPath . -runTests -testPlatform EditMode -testResults TestResults/editmode.xml`.
4. Run Unity PlayMode smoke + physics replay: `Unity.exe -batchmode -projectPath . -runTests -testPlatform PlayMode -testResults TestResults/playmode.xml`.
5. Validate all 16 `LevelDefinition` assets against `bounce-level/1` via `ContentValidation` menu/commandlet; fail on any error.
6. Build Windows x64 IL2CPP release with `BuildScripts/BuildWindows.cs` and development build with `BuildScripts/BuildWindowsDev.cs`; output to `Builds/Windows/<version>/`.
7. Run post-build scan (`tools/verify_release_build.py`, planned): reject if artifact exceeds 1.8 GB, contains `TEMP-ASSET`, `DebugTools`, `CheatMenu`, `F1`–`F9` cheat bindings, `Development` watermark or committed secrets.
8. Archive artifacts (zip + SHA-256 + `BuildReport.json`) and upload to the release record/Steam depot branch.

**CI pipeline (GitHub Actions):** existing `.github/workflows/validate-package.yml` runs Python package validation and canonical replay on push/PR with Python 3.12. Planned `.github/workflows/unity-build.yml` (added with the Unity project) runs steps 2-8 on `windows-latest` with Unity license secrets, caches Library, uploads test XML and build artifact. Failed validation/tests/scans block merge. No secrets are stored in the repository; Unity license and Steam credentials are GitHub secrets or local Steamworks configuration only.

**Release and rollback:** beta branch → internal QA → optional closed playtest → default branch staged rollout on Steam; monitor crash-free sessions via Steam's own reporting only (no in-game telemetry), store reviews and support contact. Rollback is immediate by setting the Steam default branch back to the previous known-good build and depot manifest; no online services or server state exist, so rollback is purely a client build swap. Feature flags / remote kill switches are N/A because there are no remote services; every client feature is fixed per build. Any content fix ships as a new patch build; save migrations preserve progress.

**Debug/cheat menu for QA only (`Game.DebugTools`, SYS-018):**

| Cheat / tool | Key (development only) | Purpose | Release stance |
|---|---|---|---|
| Unlock all levels | F1 | Test later chapters and restorations | Not compiled/bound in release |
| Add 5 shots | F2 | Test late-level routes and star boundaries | Not compiled/bound in release |
| State overlay | F3 | Inspect Bobo state, ring, seals, rotors, bridges, tick, FPS | Not compiled/bound in release |
| Slow motion 0.25x | F4 | Inspect contact timing and VFX | Not compiled/bound in release |
| Teleport to next rest node | F5 | Reach test spots quickly | Not compiled/bound in release |
| Grant all echoes / tokens | F6 | Test Echo Wheel, fuse and replay | Not compiled/bound in release |
| Clear save | F7 | Reset test state | Not compiled/bound in release |
| Canonical hint ghost | F8 | Compare hint overlay to replay | Not compiled/bound in release |
| Hitbox and collider overlay | F9 | Inspect geometry and bounds | Not compiled/bound in release |

**Strip proof:** `Game.DebugTools` is guarded by `#if UNITY_EDITOR || DEVELOPMENT_BUILD` and excluded from release asmdef/build via build script; release input action map contains no F1-F9 bindings; the post-build scan fails if any debug symbol, cheat string, debug prefab path or `TEMP-ASSET` appears in the artifact (`TC-REL-002`). A DEVELOPMENT_BUILD banner is shown on any development build so a debug build cannot be mistaken for release.

## 9. Coding standards and hygiene

- **Language and style:** C# 9+ compatible with Unity 6 LTS; nullable reference annotations enabled in Domain/Application; file-scoped namespaces; one public type per file; naming `PascalCase` types/methods, `_camelCase` private fields, `camelCase` locals; small pure methods in Domain; no magic numbers in gameplay (all in `SimConstants` or data assets).
- **Architecture hygiene:** Domain/Application must not reference `UnityEngine` UI, scenes or platform APIs; Presentation MonoBehaviours are thin adapters; event subscriptions are added in `OnEnable` and removed in `OnDisable`; no `DontDestroyOnLoad` singletons beyond `AppRoot`; no static mutable gameplay state.
- **Logging and privacy:** `Debug.Log` only in development; no PII, save contents, filesystem user paths or secrets in logs; release logs only sanitized error categories; error dialogs never show raw stack traces or codes.
- **Assets and Git:** Git LFS for PSD/AI/WAV/Unity source binaries; no unused assets; Addressables groups documented; `Library/`, `Temp/`, `Build/`, `UserSettings/`, `.env` ignored (`.gitignore`); commits follow the user's configured git identity with no tool/Claude attribution (global instruction).
- **Review:** every PR runs package validation, EditMode/PlayMode tests and a checklist review against affected requirements/tests; architecture decisions go to `registers/decision-log.md`; no direct pushes to protected `main`.
- **Third-party packages:** only the baseline packages in section 1; versions pinned in `manifest.json`/`packages-lock.json`; every addition requires a licence-register entry and dependency review.

## 10. Technical acceptance criteria

- [x] Unity version policy, render pipeline, scripting backend, minimum OS, input, UI text, 2D tools, data format, testing, localization, version control and CI baseline are recorded with pinning rules and owners; exact patch versions are pinned at bootstrap (OQ-005).
- [x] Scenes, assemblies, dependency direction and all 18 systems have responsibility, interface/events, failure/offline behaviour and test hooks.
- [x] Ads, purchases, analytics, consent and notifications are absent by product decision; no core gameplay dependency on any platform service exists.
- [x] Save is atomic with backup, checksum, version number, migration examples, corruption recovery and clock-manipulation handling; no mid-flight save.
- [x] Physics determinism approach is honest and testable: custom fixed-step domain, no Unity physics outcomes, 100-run two-device proof required (`TC-GP-020`).
- [x] Performance budgets cover 60 FPS target / 30 FPS floor, memory, texture/audio memory, load, restart, GC, build size and a 30-minute soak on three hardware classes.
- [x] Platform adaptation covers Windows 10 22H2 and Windows 11 64-bit; policy entries `POL-001..012` exist in `registers/policy-register.md`.
- [x] Debug/cheat menu is listed with development-only gating and a release strip proof; multiplayer/networking is not requested and no networking is designed.
- [x] Build, CI, release, rollback and reproducible steps are recorded; `implementation-plan.md` sequences the work.
- [x] **Compliance note:** technical design is complete and ready to bootstrap. No Unity project, build, performance measurement, determinism replay or platform run exists yet; all execution items remain `HOLD — verification pending`.
