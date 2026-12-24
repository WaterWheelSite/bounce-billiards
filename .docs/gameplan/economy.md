# Progression and Collection (No Currency Economy) — Bounce Billiards: The Last Rebound

Owner of progression goals, unlock schedule, whole-game progression balance, collection/restoration structure, integrity rules and progression rationale. The skill's progression/economy module is active in **progression-only** form: the game has meaningful unlocks, stars and optional Echo Log collection, but no currency, upgrades, shop, resource economy or economic decisions (`DEC-016`). Levels live in `levels.md`; narrative beats and endings in `narrative.md`; screens in `screens-and-ui.md`.

## 1. Progression goals and player choices

- **Chapter progression:** complete a chapter's four levels to unlock the next chapter; completing `LVL-01-04`, `02-04`, `03-04` and `04-04` opens the next chapter and its story beat. Progression is linear and cannot be lost.
- **Level mastery:** every level awards 1-3 stars: 1 = complete; 2 = complete within `par + 2` shots; 3 = complete within `par` shots and all optional Memory Echoes collected. Best stars per level are saved with `max(previous, new)`.
- **Optional discovery:** 12 Memory Echoes (`MEM-01..MEM-12`) unlock twelve Echo Log vignettes and 12 thumbnails; they never gate completion, chapters or endings.
- **Player choices without currency:** which echoes to capture and keep in the two-slot ring; whether to replay, fuse or drop; whether to spend a shot on an optional Mote detour; whether to pursue par; and the unranked final choice between `ENDING-01` and `ENDING-02`.
- **No upgrade tree, no power growth, no purchasable convenience:** Bobo's abilities are fixed for all 16 levels; later levels combine the same verbs in richer arrangements.

## 2. Currencies and resources

**No currency exists.** There are no `CUR-*` IDs, no wallets, no prices, no sources/sinks, no caps and no starting balances. The only finite in-level resources are the shot stock (`par + 3`) and Echo Ring slots (2), which reset per attempt and are specified in `mechanics.md` and `simulation.md`; they are not persistent economy resources.

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| N/A — no currency | N/A | N/A | N/A | N/A | N/A | N/A | The game is a premium finite puzzle adventure; progress is skill, discovery and completion, never accumulation or spending (`DEC-016`). |

**Whole-game economy simulator:** N/A — no currencies, upgrades, shop, ads or economic decisions exist, so the Standard-preset simulator requirement (which applies only if an economy or ads exist) does not trigger. No simulator run count or result is claimed.

## 3. Whole-game balance and pacing through launch

All 16 levels are included in the base game; there are no costs, grind walls, locked paid levels or currency rewards. The table below is the complete progression balance.

| Level | Chapter | Par (limit) | Optional echoes | 3-star requirement | Max stars after level | Cumulative echoes | Approx. first-pass time (`ASM`) |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | 1 | 2 (5) | 0 | <=2 shots | 3 | 0 | 2 min |
| `LVL-01-02` | 1 | 2 (5) | 1 (`MEM-01`) | <=2 shots + MEM-01 | 6 | 1 | 3 min |
| `LVL-01-03` | 1 | 3 (6) | 0 | <=3 shots | 9 | 1 | 3 min |
| `LVL-01-04` | 1 | 4 (7) | 1 (`MEM-02`) | <=4 shots + MEM-02 | 12 | 2 | 5 min |
| `LVL-02-01` | 2 | 3 (6) | 0 | <=3 shots | 15 | 2 | 4 min |
| `LVL-02-02` | 2 | 5 (8) | 1 (`MEM-03`) | <=5 shots + MEM-03 | 18 | 3 | 5 min |
| `LVL-02-03` | 2 | 3 (6) | 1 (`MEM-04`) | <=3 shots + MEM-04 | 21 | 4 | 4 min |
| `LVL-02-04` | 2 | 5 (8) | 1 (`MEM-05`) | <=5 shots + MEM-05 | 24 | 5 | 6 min |
| `LVL-03-01` | 3 | 4 (7) | 0 | <=4 shots | 27 | 5 | 5 min |
| `LVL-03-02` | 3 | 4 (7) | 1 (`MEM-06`) | <=4 shots + MEM-06 | 30 | 6 | 6 min |
| `LVL-03-03` | 3 | 5 (8) | 1 (`MEM-07`) | <=5 shots + MEM-07 | 33 | 7 | 7 min |
| `LVL-03-04` | 3 | 6 (9) | 1 (`MEM-08`) | <=6 shots + MEM-08 | 36 | 8 | 8 min |
| `LVL-04-01` | 4 | 5 (8) | 1 (`MEM-09`) | <=5 shots + MEM-09 | 39 | 9 | 8 min |
| `LVL-04-02` | 4 | 5 (8) | 1 (`MEM-10`) | <=5 shots + MEM-10 | 42 | 10 | 8 min |
| `LVL-04-03` | 4 | 6 (9) | 1 (`MEM-11`) | <=6 shots + MEM-11 | 45 | 11 | 9 min |
| `LVL-04-04` | 4 | 6 (9) | 1 (`MEM-12`) | <=6 shots + MEM-12 | 48 | 12 | 10 min |

**Totals:** 16 levels, 4 chapters, 48 possible stars, 12 optional Memory Echoes, 2 endings, 0 currencies, 0 prices, 0 upgrade costs, 0 grind walls. First-pass time at target pace is about 88 minutes of level play plus story, restoration and exploration, so the 4-6 hour total assumes replays, optional echo hunting and reading (`ASM-014`). All pacing values are `ASM` until playtest.

**Pacing checks:**
- No forced grind: every required level is unlocked by completing the previous required level; no repetition is required to earn entry.
- No soft lock: hints, auto-assist, free Reset and Retry are always available; shot limit is generous; no currency can go negative.
- No negative balance or dead end: there is no balance; completed levels can always be replayed and any missed Mote can be collected on replay.
- Free-player completion: within the purchased base game there are no further purchases; every level, every Echo Log entry and both endings are available to every player. The game is not free-to-play; a demo, if ever released, is a separate business decision and is not represented as the full game.
- Optional-spender path: none exists; there are no conveniences, boosts, hints for sale or cosmetics.

## 4. Unlock schedule

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact level or currency cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNLOCK-01` | `LVL-01-01`..`LVL-01-04` (Chapter 1) | Available from new save | 0 — included | First node available; later nodes show lock + previous-level requirement | Safety and immediate play |
| `UNLOCK-02` | `LVL-02-01` (Chapter 2) | `LVL-01-04` completed | 0 — included | Chapter 2 tab shows lock until `LVL-01-04` closes, then animates available | Curiosity and chapter reward |
| `UNLOCK-03` | `LVL-03-01` (Chapter 3) | `LVL-02-04` completed | 0 — included | Chapter 3 tab shows "Finish Chapter 2" | Rising stakes |
| `UNLOCK-04` | `LVL-04-01` (Chapter 4) | `LVL-03-04` completed | 0 — included | Chapter 4 tab shows "Finish Chapter 3" | Anticipation |
| `UNLOCK-05` | Final choice and both endings | `LVL-04-04` completed and `STB-024` seen | 0 — included | Echo Log > Endings shows "Complete LVL-04-04" | Autonomy and closure |
| `UNLOCK-06` | Echo Log > Story tab | Available from first visit; beats appear as seen or skipped | 0 — included | Empty/undiscovered rows without spoilers | Replay and reflection |
| `UNLOCK-07` | Echo Log > Endings revisit | First ending confirmed | 0 — included | Endings tab shows chosen ending and Revisit Choice | Dignified replay |
| `UNLOCK-08` | Replay Tutorial | Always available from Settings > Controls | 0 — included | Button visible | Accessibility and returning players |
| `UNLOCK-09` | Extended trajectory preview default | Always available from Settings > Accessibility | 0 — included | Off/On toggle, no cost, no star penalty | Accessibility without pay/penalty |
| `UNLOCK-10` | Replay any completed level | Level completed | 0 — included | Node shows Replay in Level Intro | Voluntary mastery |
| `UNLOCK-11` | `RESTORE-01..08` overlays and chapter restored maps | Mapped level completed (see `narrative.md` section 6) | 0 — included | Caption and before/after preview | Ownership and visible change |
| `UNLOCK-12` | Echo Log vignette for `MEM-xx` | Collect `MEM-xx` and complete that level | 0 — included | Card shows locked silhouette and level hint | Curiosity and collection |

**Day 1 / Day 7 / Day 30 (calendar elapsed, not a streak or obligation):** at an assumed pace of one 25-40 minute session every 1-2 days (`ASM-014`):
- **Day 1:** Chapter 1 (`LVL-01-01..01-04`) completed; 2-3 Echoes discovered; first two restorations seen; player can stop cleanly at any solved card.
- **Day 7:** Chapters 2-3 completed or in progress; Echo capture, replay and compound mastered; 5-8 Echoes discovered; `RESTORE-05`/`06` reached; no streak requirement exists, so missing days costs nothing.
- **Day 30:** All 16 levels complete; 40-48 stars; up to 12/12 Echoes; one or both endings seen; Echo Log and Story explored. The game is finite; there is no daily obligation to keep a player returning.

The "next unlock" is always shown honestly: Map shows the next locked node and its requirement; Echo Log shows `n/12`; no fake timer, "last chance" or purchase shortcut exists.

## 5. Upgrades, collection and restoration structure

**Upgrades: none.** Bobo has fixed radius, speed range and Echo Ring capacity for the entire game. There is no upgrade cost, tier, prerequisite or power growth, so no upgrade table is applicable.

**Collections and mastery tree (non-economic):**

| Item | Count | Source | Effect | Prerequisite | Visible world change | Time to earn for a free player (`ASM`) |
|---|---|---|---|---|---|---|
| Stars (`stars` per level) | 48 max (3 per level) | Complete levels at par and with optional echoes | Mastery mark only; no power, no gate | Level unlocked and completed | Star medallions on Map nodes and Level Intro | Entire game, 4-6 h first pass; replays optional |
| Memory Echoes `MEM-01..12` | 12 | Collect the Mote in its mapped level and complete the level | Unlocks Echo Log vignette `AST-ECHO-001..012`; no power, no gate | Access to mapped level | Echo Log card + counter `n/12`; no map gameplay change | 12 optional detours across the 16 levels; 1-3 h extra if hunting all |
| Restoration milestones `RESTORE-01..08` | 8 | Complete mapped levels | Visual/audio restoration of the world | Required progression | Lamps, bridge, grove, rails, governor ring, First Table rings and dawn overlays; chapter maps restored | Along the main path, 4-6 h total |
| Story beats `STB-001..024` | 24 | Advance/skip mapped beats | Echo Log Story entry | Beat reached | Story log entries; no gameplay power | Along the main path |
| Endings `ENDING-01/02` | 2 | Complete `LVL-04-04` and choose | Epilogue art/lines and Echo Log ending record | `STB-024` seen | Epilogue tableau; map fully restored in both | Both available in one completion + revisit |

**Trade-offs that create real choice without currency:** spent shots are limited per attempt; the Echo Ring holds only two tokens; fusing two launch echoes spends both for one new trajectory; collecting an optional Mote may require a shot or a different route than par; dropping a token is irreversible until Reset. These choices reset freely with no permanent penalty, so autonomy is real and low-stakes.

## 6. Anti-exploit and integrity

- **No currency or timer exploits:** there are no balances, prices, daily rewards, streaks, offline earnings or clocks in gameplay; changing the device clock has no effect on progress, stars, Echoes or unlocks.
- **Double-claim prevention:** `completedLevels[levelId].bestStars = max(existing, newStars)`; `optionalEchoes` is a set keyed by `MEM-xx`; Echo Log unlocks are idempotent; replaying a level never duplicates a Mote unlock or reduces stars.
- **Abandoned attempts:** Mote collection and star progress from an incomplete attempt are discarded; only completion commits. Mid-flight quit restarts the attempt cleanly (DEC-015).
- **Negative/overflow prevention:** stars are clamped to 1-3 on write; counts are integers derived from level data; no numeric currency can overflow.
- **Save tamper:** single-player offline progress has no competitive or purchase value; save integrity is protected by schema validation, checksum and atomic backup (`technical-plan.md` section 4). A player editing local save only affects their own game; no leaderboard, marketplace or unlock purchase exists to exploit.
- **Interrupted claims:** completion write is atomic; if interrupted, primary or backup remains valid and the solved card shows "Progress saved" only after a successful write; a failed write queues a friendly recovery dialog and keeps the prior valid save.
- **Dominant strategy / inflation:** no economy to inflate. Within a level, the canonical route proves 3 stars are reachable; multiple valid routes are welcome. No reward scales with repetition, spend, time away or luck.
- **Simulator:** N/A — no economy or ads exist, so no simulator is required or claimed.

## 7. Acceptance criteria

- [x] Progression goals and player choices are defined: chapter/level unlock, 1-3 stars, 12 optional Echoes, 2 endings; no currency, upgrades or shop.
- [x] Currency table is explicitly N/A with no `CUR-*` IDs; no source/sink test is required because no currency exists.
- [x] Whole-game progression table covers all 16 launch levels through the ending, with totals 48 stars, 12 Echoes, 0 costs and no grind wall.
- [x] Free-player completion within the purchased game is verified by design: no IAP, DLC, paid hint, ad or paid gate exists; both endings and all 16 levels are included.
- [x] Negative balances, double claims, clock cheating and interrupted claims are handled or explicitly N/A with reasons.
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 progression without any streak or daily obligation, and states what the player sees before unlock.
- [x] Simulator run counts are N/A because no economy or ads exist (Standard rule triggers only when they exist).
- [x] Every progression mechanic has a Psych Rationale and evidence strength (autonomy/competence/ownership; Research/Limited/Heuristic).
- [x] No progression rule violates `references/ethics.md` hard rules 1-5 (no paid randomness, gambling look-alike, fake scarcity, pay-to-win or paywalled completion).
- [x] **Compliance note:** progression and collection design is complete at design level. Real unlock pacing, star-attainment distribution and Echo collection rate remain `HOLD — verification pending` until Round 2 playtests; no economy simulator result is claimed.
