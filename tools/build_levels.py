"""Generate data/levels/*.json and levels.md for Bounce Billiards from spec_levels.py."""
from pathlib import Path
import json
from spec_levels import LEVELS, CHAPTERS, MEMORIES
from spec_narrative import BEAT_BY_ID, RESTORE_BY_ID
from verify_level_solutions import verify_all

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data" / "levels"


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def json_payload(level):
    return {
        "schema": "bounce-level/1",
        "id": level["id"],
        "chapter": level["chapter"],
        "index": level["index"],
        "titleKey": level["titleKey"],
        "title": level["title"],
        "tier": level["tier"],
        "type": level["type"],
        "difficulty": level["difficulty"],
        "parShots": level["parShots"],
        "shotLimit": level["shotLimit"],
        "starRules": {
            "one": "Reach the Goal Well with all required seals complete.",
            "two": "Complete the level with shotsUsed <= parShots + 2.",
            "three": "Complete the level with shotsUsed <= parShots AND every optional Memory Echo in the level collected.",
        },
        "optionalEchoTotal": level["optionalEchoTotal"],
        "optionalMoteIds": level["optionalMoteIds"],
        "expectedMinutes": level["expectedMinutes"],
        "targetFirstTry": level["targetFirstTry"],
        "music": level["music"],
        "storyBefore": level["storyBefore"],
        "storyAfter": level["storyAfter"],
        "restoration": level["restoration"],
        "newElement": level["newElement"],
        "teaching": level["teaching"],
        "summary": level["summary"],
        "goal": level["goal"],
        "layoutNote": level["layoutNote"],
        "objectsDetail": level["objectsDetail"],
        "nodes": level["nodes"],
        "startNode": level["startNode"],
        "seals": level["seals"],
        "sources": level["sources"],
        "cradles": level["cradles"],
        "sockets": level["sockets"],
        "rotors": level["rotors"],
        "bridges": level["bridges"],
        "motes": level["motes"],
        "goalId": level["goalId"],
        "canonicalSolution": level["canonicalSolution"],
    }


def write_json():
    DATA.mkdir(parents=True, exist_ok=True)
    for level in LEVELS:
        path = DATA / f"{level['id']}.json"
        path.write_text(json.dumps(json_payload(level), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(LEVELS)


def beats_for(level):
    refs = []
    if level["storyBefore"]:
        refs.append(level["storyBefore"])
    if level["storyAfter"]:
        refs.append(level["storyAfter"])
    return refs


def write_levels_md():
    lines = []
    lines.append("# Levels and Content Design — Bounce Billiards: The Last Rebound")
    lines.append("")
    lines.append("Owner of the 16-level launch scope, difficulty curve, `bounce-level/1` data format, full sample levels, content pipeline and level acceptance criteria. Mechanics and physics rules are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; feedback by `reward-map.md`; asset IDs by `art-assets.md`.")
    lines.append("")
    lines.append("## 1. Structure")
    lines.append("")
    lines.append("- **Chapters:** 4 (`CHAP-01`..`CHAP-04`), 4 handcrafted levels each, **16 levels total** (`LVL-01-01`..`LVL-04-04`).")
    lines.append("- **Content types:** 2 Tutorial (`LVL-01-01`, `LVL-01-02`), 9 Standard (`01-03`, `02-01`, `02-02`, `02-03`, `03-01`, `03-02`, `03-03`, `04-01`, `04-02`), 4 Story (`01-04`, `02-04`, `03-04`, `04-03`), 1 Spectacle (`04-04`, which also carries the finale story beat and final choice).")
    lines.append("- **Difficulty tiers:** Tutorial 2, Easy 3, Medium 4, Hard 5, Expert 2. No Relax, Bonus, Daily or Endless type exists at launch: the finite story adventure has no fail-free scoring variant, daily puzzle or generated content.")
    lines.append("- **Relief after ramps:** lower-load levels with no new mechanic follow each ramp: `LVL-01-03` (after two tutorials), `LVL-02-01` (after the Chapter 1 story level), `LVL-03-01` (introduces compounding in a forgiving single-cradle loop), and `LVL-04-01` (a mastery remix of the Chapter 3 pattern before the Expert levels).")
    lines.append("- **Optional Memory Echoes:** exactly **12** (`MEM-01`..`MEM-12`) across the launch map, at most 1 per level, all reachable in a single save; each unlocks an Echo Log vignette (`AST-ECHO-001`..`AST-ECHO-012`). Chapter distribution: 2 / 3 / 3 / 4.")
    lines.append("- **No timer, no daily gate, no purchase gate:** each level has a par shot count and a shot limit of par + 3; optional echoes affect stars and Echo Log only.")
    lines.append("- **Full samples:** 9 levels are specified in full in section 4: `LVL-01-01`, `LVL-01-02`, `LVL-01-04`, `LVL-02-01`, `LVL-02-04`, `LVL-03-02`, `LVL-03-04`, `LVL-04-02`, `LVL-04-04`.")
    lines.append("")
    lines.append("### Chapter overview")
    lines.append("")
    lines.append("| Chapter | Title | Location | Levels | Summary | Restoration |")
    lines.append("|---|---|---|---|---|---|")
    for ch in CHAPTERS:
        lines.append(f"| `{ch['id']}` | {ch['title']} | {ch['location']} | {ch['range']} | {md(ch['summary'])} | {ch['restoration']} |")
    lines.append("")
    lines.append("### Launch map")
    lines.append("")
    lines.append("| Level | Title | Ch. | Tier / type | Par (limit) | Optional | New idea | Teaching purpose | Restoration | Story before / after |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for l in LEVELS:
        story = ", ".join(beats_for(l)) or "N/A"
        restore = l["restoration"] or "N/A"
        lines.append(f"| `{l['id']}` | {md(l['title'])} | {l['chapter']} | {l['tier']} / {l['type']} | {l['parShots']} ({l['shotLimit']}) | {l['optionalEchoTotal']} | {md(l['newElement'])} | {md(l['teaching'])} | {restore} | {story} |")
    lines.append("")
    lines.append("### Optional Memory Echo placement")
    lines.append("")
    lines.append("| Memory | Title | Level | Echo Log art | Vignette text |")
    lines.append("|---|---|---|---|---|")
    for m in MEMORIES:
        lines.append(f"| `{m['id']}` | {md(m['title'])} | `{m['level']}` | `{m['asset']}` | {md(m['text'])} |")
    lines.append("")
    lines.append("## 2. Difficulty curve")
    lines.append("")
    lines.append("Targets are `ASM` starting values to validate in prototype and vertical-slice playtests. The curve ramps over roughly three levels, then offers a lower-load relief level or a new idea in a safe shape. First-try targets fall from 95% in the tutorial to 28% in the finale; hints and assists are always free.")
    lines.append("")
    lines.append("| Level | Tier | Type | Par / limit | Target first-try (`ASM`) | Avg. time (`ASM`) | Psych target | Notes |")
    lines.append("|---|---|---|---|---|---|---|---|")
    psych_targets = {
        "LVL-01-01": "Curiosity and safety", "LVL-01-02": "Competence and delight", "LVL-01-03": "Curiosity, low pressure",
        "LVL-01-04": "Competence, relatedness", "LVL-02-01": "Wonder at echo discovery", "LVL-02-02": "Autonomy in echo order",
        "LVL-02-03": "Competence, spatial insight", "LVL-02-04": "Relatedness, mastery blend", "LVL-03-01": "Insight, creative combination",
        "LVL-03-02": "Focused mastery", "LVL-03-03": "Planning and synthesis", "LVL-03-04": "Relatedness, earned pride",
        "LVL-04-01": "Confidence, familiar pattern", "LVL-04-02": "Mastery peak", "LVL-04-03": "Reflection, full vocabulary",
        "LVL-04-04": "Awe, ownership, shared choice",
    }
    for l in LEVELS:
        lines.append(f"| `{l['id']}` | {l['tier']} | {l['type']} | {l['parShots']} / {l['shotLimit']} | {l['targetFirstTry']} | {l['expectedMinutes']} min | {md(psych_targets[l['id']])} | {md(l['newElement'])} |")
    lines.append("")
    lines.append("## 3. Content unit data format — `bounce-level/1`")
    lines.append("")
    lines.append("Each level is stored as JSON under `data/levels/<level-id>.json`. All 16 launch levels are present and validate against the field and state rules below. Geometry positions in the final build are authored in the Unity Level Definition asset and exported to the same schema; the canonical solution is an event-level plan (sequence of launch events, echo operations and contacts) checked by `tools/verify_level_solutions.py`.")
    lines.append("")
    lines.append("| Field | Rule |")
    lines.append("|---|---|")
    lines.append("| `schema` | Must be `bounce-level/1`. |")
    lines.append("| `id` | Unique `LVL-<chapter>-<index>`; 16 values `LVL-01-01`..`LVL-04-04`. |")
    lines.append("| `chapter`, `index` | Integer chapter 1-4 and index 1-4 matching the ID. |")
    lines.append("| `titleKey`, `title` | Localization key and English working title. |")
    lines.append("| `tier`, `type`, `difficulty` | Allowed enums: tier `Tutorial/Easy/Medium/Hard/Expert`; type `Tutorial/Standard/Story/Spectacle`. |")
    lines.append("| `parShots`, `shotLimit` | Integer par 2-6; shot limit equals par + 3. |")
    lines.append("| `starRules` | Fixed rules: 1 star = goal complete; 2 stars = complete with shots <= par + 2; 3 stars = complete with shots <= par and all optional motes collected. |")
    lines.append("| `optionalEchoTotal`, `optionalMoteIds`, `motes` | Count equals optional mote list length (0 or 1 at launch); each mote ID exists in `MEM-01..MEM-12` and is placed once across the launch map. |")
    lines.append("| `music`, `storyBefore`, `storyAfter`, `restoration` | Existing IDs from `animation-audio.md`, `narrative.md`; `null` allowed for story/restoration where not applicable. |")
    lines.append("| `nodes`, `startNode`, `goalId` | Rest-point IDs; start and goal nodes must exist; goal is `G`. |")
    lines.append("| `seals` | Each seal has `id`, `hits` 1 or 2, `material` in `rubber/stone/ice/membrane`, `required: true`. |")
    lines.append("| `sources` | `kind` is `launch` (with vector `[vx,vy]`, magnitude 4-16 m/s) or `mechanism`. |")
    lines.append("| `cradles`, `sockets` | Each references an existing node; sockets match a mechanism source and open an existing bridge. |")
    lines.append("| `rotors`, `bridges` | Rotors reference existing bridges; bridges start closed unless `initiallyOpen`. |")
    lines.append("| `canonicalSolution` | Ordered launch events (`shot`, `from`, `mode`, `aimDeg`, `powerPct`, `echo`, `fuse`, `contacts`, `restAt`) and mechanism replay events (`action: replayMechanism`, `at`, `echo`). Normal shots require aim 0-360 and power 20-100; echo shots require the echo in the ring and a matching cradle at `from`; compound shots require two distinct launch echoes in the ring and a cradle at `from`; contacts are ordered and validated against seals, motes, sources, rotors, bridges and goal. |")
    lines.append("| `targetFirstTry`, `expectedMinutes` | Positive starting values labelled `ASM` until playtest; not used by runtime rules. |")
    lines.append("")
    lines.append("**Validation rules:** unique IDs; all referenced node, source, cradle, socket, rotor, bridge, seal and mote IDs exist; positions in-bounds and non-overlapping in the Unity authoring asset; canonical shot count equals par; every required seal completes before the goal contact; goal is the final contact; every optional mote is collected in the canonical solution so three stars are reachable; echo ring never exceeds 2; captured sources do not capture again; compound vector stays within 4-16 m/s; bridge crossing requires the bridge open; no shot after goal.")
    lines.append("")
    lines.append("**Example file:** [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json). All 16 JSON files follow the same shape.")
    lines.append("")
    lines.append("## 4. Full sample levels")
    lines.append("")
    for l in [x for x in LEVELS if x["sample"]]:
        lines.append(f"### `{l['id']}` — {l['title']} ({l['tier']} {l['type']})")
        lines.append("")
        lines.append("| Field | Content |")
        lines.append("|---|---|")
        lines.append(f"| Goal | {md(l['goal'])} |")
        lines.append(f"| Layout | {md(l['layout'])} |")
        lines.append(f"| Layout note | {md(l['layoutNote'])} |")
        lines.append(f"| Objects | {md(l['objectsDetail'])} |")
        lines.append(f"| Limits and stars | Par **{l['parShots']}** shots; shot limit **{l['shotLimit']}**; optional Memory Echoes **{l['optionalEchoTotal']}**. 1 star = complete; 2 stars = complete within {l['parShots'] + 2} shots; 3 stars = complete within {l['parShots']} shots" + (" and collect " + ", ".join(l["optionalMoteIds"]) + "." if l["optionalMoteIds"] else ".") + " |")
        lines.append(f"| Canonical solution | {md(l['solutionText'])} |")
        lines.append(f"| Optional echoes | {md(', '.join(l['optionalMoteIds']) if l['optionalMoteIds'] else 'None')} |")
        lines.append(f"| Teaching purpose | {md(l['teaching'])} |")
        lines.append(f"| Expected time (`ASM`) | {l['expectedMinutes']} minutes; first-try target {l['targetFirstTry']} (`ASM`) |")
        lines.append(f"| Psych Rationale | {md(l['psychRationale'])} |")
        lines.append(f"| Data mapping | `data/levels/{l['id']}.json`; music `{l['music']}`; story before `{l['storyBefore'] or 'N/A'}`; story after `{l['storyAfter'] or 'N/A'}`; restoration `{l['restoration'] or 'N/A'}` |")
        lines.append("")
        lines.append(f"**Three-star check:** the canonical replay uses {l['parShots']} shots, lights all {len(l['seals'])} seals" + (f" and collects {', '.join(l['optionalMoteIds'])}." if l['optionalMoteIds'] else " with no optional echoes in this level.") + " `tools/verify_level_solutions.py` confirms this on every run.")
        lines.append("")
    lines.append("## 5. Content pipeline")
    lines.append("")
    lines.append("1. **Author in Unity:** a Level Definition ScriptableObject holds nodes, surfaces, seals, sources, cradles, sockets, rotors, bridges, motes, goal, music, story references and camera bounds; the editor exports `bounce-level/1` JSON for validation and diffing.")
    lines.append("2. **Schema and reference validator:** `tools/validate_package.py` checks IDs, fields, refs, optional echo totals, story/music/restoration references and forbidden placeholders.")
    lines.append("3. **Canonical replay check:** `tools/verify_level_solutions.py` checks echo ring state, capture, replay, compound fuse, seal pips, bridges, goal precedence, par and three-star reachability.")
    lines.append("4. **Physics replay check (planned at bootstrap):** a Unity PlayMode replay driver runs the canonical aim/power inputs through `SimCore2D` and records final state hash, seals and rest nodes; 100 repeated runs on two device classes must agree (REQ-034, TC-GP-020).")
    lines.append("5. **Human play check:** designer plays without hints first, then with hints; QA confirms readability, no soft locks, and that the intended insight appears before frustration; playtest checks first-try success and time against the `ASM` targets.")
    lines.append("6. **Rejection criteria:** unsolvable or non-reproducible; ambiguous aim or sealed-in solution; exceeds shot limit; hint mismatch; soft lock; duplicated idea with no new twist; unreadable surface or echo state; exceeding performance budget; first-try success below target for two playtest rounds without a design fix.")
    lines.append("7. **Production rate (`ASM`):** 1.5 finished levels per designer-week including validator pass, physics replay and one human play check; one new mechanic prototype per two weeks before content scale.")
    lines.append("8. **Versioning and rollback:** level IDs are stable; content schema version bumps require a migration; a bad level is rolled back by restoring its JSON and ScriptableObject from Git; save data stores completion by level ID and star count, never array index.")
    lines.append("")
    lines.append("## 6. Post-launch content")
    lines.append("")
    lines.append("N/A — no live-ops service, seasonal events, daily puzzles or paid content are in launch scope (premium one-time purchase, DEC-011). `release-legal.md` section 2 lists optional update backlogs only as business backlog, not as promised live-service content.")
    lines.append("")
    lines.append("## 7. Acceptance criteria")
    lines.append("")
    lines.append("- [x] Every level has an ID, tier, type, intended solution and star thresholds.")
    lines.append("- [x] Every launch level passes the canonical event-level replay (`tools/verify_level_solutions.py`); full Unity physics replay is tracked as `TC-GP-020` and remains `HOLD — verification pending` until a build exists.")
    lines.append("- [x] The Standard preset requires 5-10 full samples; 9 full samples are specified in section 4, covering Tutorial, Easy, Medium, Hard and Expert tiers plus Standard, Story, Tutorial and Spectacle types.")
    lines.append("- [x] Every hint solution matches the same `canonicalSolution` data used by the replay verifier.")
    lines.append("- [x] Difficulty curve shows ramps, relief levels and target first-try values marked `ASM`.")
    lines.append("- [x] No level requires a paid hint or purchase; hints are free and unlimited in `mechanics.md`.")
    lines.append("- [x] No Relax type exists at launch; if one is added later it must have no fail state before shipping.")
    lines.append("- [x] Target durations are marked `ASM`; playtest validation is tracked in `test-notes.md`.")
    lines.append("- [x] All 16 data files are checked for solvability, soft-lock rules and broken references by the package validator.")
    lines.append("- [x] **Compliance note:** all level-content design requirements are satisfied at design level. Geometry replay and duration validation remain `HOLD — verification pending` until the Unity prototype and playtests exist.")
    lines.append("")
    (DOCS / "levels.md").write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


if __name__ == "__main__":
    errors, _ = verify_all()
    if errors:
        for e in errors:
            print("ERROR:", e)
        raise SystemExit(1)
    n = write_json()
    nlines = write_levels_md()
    print(f"Wrote {n} level JSON files and levels.md ({nlines} lines)")
