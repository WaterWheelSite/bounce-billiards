#!/usr/bin/env python3
"""Validate the Bounce Billiards design package: files, registers, levels, prompts, IDs, traceability."""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402
from spec_levels import LEVELS, MEMORIES, CHAPTERS  # noqa: E402
from spec_narrative import CAST, BEATS, EPILOGUES, RESTORATIONS  # noqa: E402
from spec_registers import REQUIREMENTS, ASSUMPTIONS, DECISIONS, OPEN_QUESTIONS, RISKS, POLICIES  # noqa: E402
from spec_qa import TESTS, ETHICS  # noqa: E402
from verify_level_solutions import verify_level, verify_all  # noqa: E402

errors: list[str] = []
warnings: list[str] = []


def err(msg: str):
    errors.append(msg)


def warn(msg: str):
    warnings.append(msg)


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "economy.md", "simulation.md", "art-assets.md",
    "animation-audio.md", "technical-plan.md", "accessibility-localization.md",
    "release-legal.md", "implementation-plan.md", "asset-engine.md", "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv", "data/asset-register.csv",
] + [f"data/levels/{l['id']}.json" for l in LEVELS]

N_A_FILES = ["ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]

for rel in REQUIRED_FILES:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 50:
        err(f"missing or empty deliverable: {rel}")
for rel in N_A_FILES:
    if (DOCS / rel).exists():
        err(f"N/A module file should not exist: {rel}")

# README and CI live at repository root, not inside .docs/gameplan
for rel in ["README.md", ".github/workflows/validate-package.yml"]:
    p = ROOT / rel
    if not p.exists() or p.stat().st_size < 20:
        err(f"missing or empty repository file: {rel}")
# remove root-only files from DOCS requirement check problem by re-check (they were required relative DOCS above)
# (handled below after initial existence check by only counting files that should be under DOCS)


def ids_from_table(rel: str, prefix: str) -> list[str]:
    p = DOCS / rel
    if not p.exists():
        return []
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", p.read_text(encoding="utf-8"), re.M)


# ---------------------------------------------------------------- registers
req_ids = ids_from_table("registers/requirements.md", "REQ-")
expected_req = [r[0] for r in REQUIREMENTS]
if req_ids != expected_req or len(set(req_ids)) != len(expected_req):
    err(f"requirements mismatch: got {len(req_ids)} rows, expected {len(expected_req)} in order")
asm_ids = ids_from_table("registers/assumptions.md", "ASM-")
dec_ids = ids_from_table("registers/decision-log.md", "DEC-")
oq_ids = ids_from_table("registers/open-questions.md", "OQ-")
risk_ids = ids_from_table("registers/risk-register.md", "RSK-")
pol_ids = ids_from_table("registers/policy-register.md", "POL-")
for name, ids_, expected in [
    ("ASM", asm_ids, [r[0] for r in ASSUMPTIONS]), ("DEC", dec_ids, [r[0] for r in DECISIONS]),
    ("OQ", oq_ids, [r[0] for r in OPEN_QUESTIONS]), ("RSK", risk_ids, [r[0] for r in RISKS]),
    ("POL", pol_ids, [r[0] for r in POLICIES]),
]:
    if ids_ != expected or len(set(ids_)) != len(expected):
        err(f"{name}: got {len(ids_)} rows / {len(set(ids_))} unique, expected {len(expected)} in order")
if len(risk_ids) < 10:
    err("risk register has fewer than 10 active risks")

# ---------------------------------------------------------------- tests and traceability
tc_rows = ids_from_table("test-notes.md", "TC-")
tc_set = set(tc_rows)
expected_test_ids = [t["id"] for t in TESTS]
if tc_rows != expected_test_ids or len(tc_set) != len(expected_test_ids):
    err(f"test-notes mismatch: got {len(tc_rows)} rows / {len(tc_set)} unique, expected {len(expected_test_ids)}")
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs = set()
trace_tests = set()
trace_count = 0
if trace_path.exists():
    with trace_path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            trace_count += 1
            trace_reqs.add(row["requirement_id"])
            trace_tests.add(row["test_id"])
            if row["requirement_id"] not in req_ids:
                err(f"traceability unknown requirement {row['requirement_id']}")
            if row["test_id"] not in tc_set:
                err(f"traceability references unknown test {row['test_id']} for {row['requirement_id']}")
            for k in ("design_id", "system_id", "component_id", "asset_or_data_id", "evidence"):
                if not row.get(k):
                    err(f"traceability missing {k} for {row['requirement_id']}")
    for r in req_ids:
        if r not in trace_reqs:
            err(f"traceability missing requirement {r}")
    for t in tc_set:
        if t not in trace_tests:
            err(f"traceability does not reference test {t}")
else:
    err("traceability.csv missing")

# ---------------------------------------------------------------- screens
screen_text = (DOCS / "screens-and-ui.md").read_text(encoding="utf-8") if (DOCS / "screens-and-ui.md").exists() else ""
screen_rows = re.findall(r"^### `(SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+)`", screen_text, re.M)
EXPECTED_SCREENS = ["SCR-SPLASH-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-LEVEL-INTRO-01", "SCR-GAME-01", "SCR-ECHO-01", "SCR-PAUSE-01", "SCR-HINT-01", "SCR-SOLVED-01", "SCR-RETRY-01", "SCR-STORY-01", "SCR-ECHO-LOG-01", "SCR-SETTINGS-01", "SCR-CREDITS-01", "SCR-CHOICE-01", "SCR-EPILOGUE-01", "SCR-SYSTEM-01"]
if sorted(screen_rows) != sorted(EXPECTED_SCREENS) or len(screen_rows) != 17:
    err(f"screens-and-ui: expected 17 screen specs, got {screen_rows}")
for scr in EXPECTED_SCREENS:
    # each screen table should contain these field labels
    start = screen_text.find(f"### `{scr}`")
    if start != -1:
        nxt = screen_text.find("\n### ", start + 5)
        block = screen_text[start:nxt if nxt != -1 else len(screen_text)]
        for field in ("Screen ID", "Purpose", "Requirement IDs", "Preconditions", "Layout", "Elements", "States", "Actions", "Animations in / out", "Sounds", "Back behaviour", "Edge cases", "Accessibility", "Analytics"):
            if f"| {field} |" not in block:
                err(f"{scr} missing field row '{field}'")

# ---------------------------------------------------------------- levels and canonical replay
level_errors, _ = verify_all()
errors.extend(level_errors)
mem_ids_meta = {m["id"] for m in MEMORIES}
music_ids_all = {m["id"] for m in MUSIC}
beat_ids = {b["id"] for b in BEATS}
restore_ids = {r["id"] for r in RESTORATIONS}
level_dir = DOCS / "data" / "levels"
json_files = sorted(level_dir.glob("*.json")) if level_dir.exists() else []
if len(json_files) != 16:
    err(f"expected 16 level JSON files, got {len(json_files)}")
json_ids = set()
sample_count = 0
total_optional = 0
for jf in json_files:
    try:
        lvl = json.loads(jf.read_text(encoding="utf-8"))
    except Exception as e:
        err(f"{jf.name}: invalid JSON: {e}")
        continue
    lid = lvl.get("id", "")
    json_ids.add(lid)
    if jf.name != f"{lid}.json":
        err(f"{jf.name}: filename does not match id {lid}")
    if lvl.get("schema") != "bounce-level/1":
        err(f"{lid}: schema must be bounce-level/1")
    needed = ["id", "chapter", "index", "titleKey", "title", "tier", "type", "difficulty", "parShots", "shotLimit", "starRules", "optionalEchoTotal", "optionalMoteIds", "expectedMinutes", "targetFirstTry", "music", "storyBefore", "storyAfter", "restoration", "newElement", "teaching", "summary", "goal", "layoutNote", "objectsDetail", "nodes", "startNode", "seals", "sources", "cradles", "sockets", "rotors", "bridges", "motes", "goalId", "canonicalSolution"]
    for k in needed:
        if k not in lvl:
            err(f"{lid}: missing field {k}")
    if not re.fullmatch(r"LVL-0[1-4]-0[1-4]", lid):
        err(f"{lid}: bad level ID")
    else:
        if lvl.get("chapter") != int(lid[4:6]) or lvl.get("index") != int(lid[7:9]):
            err(f"{lid}: chapter/index mismatch")
    if lvl.get("music") not in music_ids_all:
        err(f"{lid}: unknown music {lvl.get('music')}")
    for key in ("storyBefore", "storyAfter"):
        v = lvl.get(key)
        if v is not None and v not in beat_ids:
            err(f"{lid}: unknown {key} {v}")
    rv = lvl.get("restoration")
    if rv is not None and rv not in restore_ids:
        err(f"{lid}: unknown restoration {rv}")
    # verify canonical replay against JSON payload
    errs, _ = verify_level(lvl, mem_ids_meta)
    errors.extend(f"JSON {e}" for e in errs)
    spec_level = next((l for l in LEVELS if l["id"] == lid), None)
    if spec_level and spec_level["sample"]:
        sample_count += 1
    total_optional += lvl.get("optionalEchoTotal", 0)
if json_ids != {l["id"] for l in LEVELS}:
    err(f"level JSON IDs mismatch: {sorted(json_ids)}")
if total_optional != 12:
    err(f"optional echo total in JSON expected 12, got {total_optional}")
if not (5 <= sample_count <= 10):
    err(f"Standard preset needs 5-10 sample levels, got {sample_count}")

levels_text = (DOCS / "levels.md").read_text(encoding="utf-8") if (DOCS / "levels.md").exists() else ""
for l in LEVELS:
    if f"`{l['id']}`" not in levels_text:
        err(f"levels.md missing level {l['id']}")
if "## 4. Full sample levels" not in levels_text:
    err("levels.md missing sample section")
for m in MEMORIES:
    if f"`{m['id']}`" not in levels_text:
        err(f"levels.md missing memory {m['id']}")

# ---------------------------------------------------------------- narrative
narr = (DOCS / "narrative.md").read_text(encoding="utf-8") if (DOCS / "narrative.md").exists() else ""
if "## 4. Story delivery" in narr and "## 5. Mystery boxes" in narr:
    ds = narr.index("## 4. Story delivery")
    de = narr.index("## 5. Mystery boxes", ds)
    delivery_section = narr[ds:de]
    delivery_rows = []
    for line in delivery_section.splitlines():
        m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
        if not m or '"' not in line:
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        quoted = re.findall(r'"([^"]*)"', cols[3]) if len(cols) > 3 else []
        delivery_rows.append((m.group(1), quoted, line))
    if len(delivery_rows) != 24:
        err(f"narrative delivery table: expected 24 beats, got {len(delivery_rows)}")
    seen = set()
    for bid, quoted, line in delivery_rows:
        if bid in seen:
            err(f"duplicate story beat {bid}")
        seen.add(bid)
        if len(quoted) != 2:
            err(f"story beat {bid} has {len(quoted)} quoted lines, expected 2")
        for q in quoted:
            if len(q) > 72:
                err(f"story beat {bid} line over 72 chars ({len(q)}): {q}")
        if "| Yes |" not in line:
            err(f"story beat {bid} not marked skippable Yes")
    if seen != {f"STB-{i:03d}" for i in range(1, 25)}:
        err(f"story beat IDs are not exactly STB-001..STB-024: {sorted(seen)}")
else:
    err("narrative.md missing story delivery or mystery section")
for b in BEATS:
    for k in ("line1", "line2"):
        if len(b[k]) > 72:
            err(f"spec story beat {b['id']} {k} over 72 chars")
        if b[k] not in narr:
            err(f"narrative.md missing exact line for {b['id']} {k}")
for e in EPILOGUES:
    if f"`{e['id']}`" not in narr or f"`{e['ending']}`" not in narr:
        err(f"narrative.md missing epilogue/ending {e['id']}/{e['ending']}")
for c in CAST:
    if f"`{c['id']}`" not in narr:
        err(f"narrative.md missing cast {c['id']}")
for r in RESTORATIONS:
    if f"`{r['id']}`" not in narr:
        err(f"narrative.md missing restoration {r['id']}")
if "ENDINGS" in narr and "no ending is labelled best" not in narr:
    warn("narrative endings unranked statement wording not found")

# ---------------------------------------------------------------- reward map
reward = (DOCS / "reward-map.md").read_text(encoding="utf-8") if (DOCS / "reward-map.md").exists() else ""
dm_rows = re.findall(r"^\|\s*`(DM-\d{3})`\s*\|", reward, re.M)
if dm_rows != [f"DM-{i:03d}" for i in range(1, 19)]:
    err(f"reward-map expected DM-001..DM-018, got {dm_rows}")
for line in reward.splitlines():
    m = re.match(r"^\|\s*`(DM-\d{3})`\s*\|", line)
    if not m:
        continue
    cols = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cols) < 14:
        err(f"{m.group(1)}: expected 14 columns, got {len(cols)}")
        continue
    if not re.fullmatch(r"[1-6]", cols[9]):
        err(f"{m.group(1)}: level must be 1-6, got '{cols[9]}'")
    if not cols[12] or cols[12] == "—":
        err(f"{m.group(1)}: missing reduced-motion version")
    if cols[13] not in {"N/A", "1", "2", "3", "4", "5", "6"}:
        err(f"{m.group(1)}: colour-combo step must be N/A or 1-6, got '{cols[13]}'")
    if not re.search(r"(Research|Limited|Heuristic)", cols[11]):
        err(f"{m.group(1)}: need served must include evidence strength")
for i in range(1, 7):
    if f"| {i} |" not in reward:
        err(f"reward-map colour combo table missing step {i}")
for i in range(1, 7):
    if f"`AST-VFX-{i:03d}`" not in reward or f"`ANM-VFX-{i:03d}-step{i}`" not in reward:
        err(f"reward-map missing colour step {i} asset/animation IDs")

# ---------------------------------------------------------------- ethics
eth_text = (DOCS / "ethics-audit.md").read_text(encoding="utf-8") if (DOCS / "ethics-audit.md").exists() else ""
eth_rows = re.findall(r"^\|\s*`(ETH-\d{3})`\s*\|", eth_text, re.M)
if eth_rows != [f"ETH-{i:03d}" for i in range(1, 61)]:
    err(f"ethics-audit expected ETH-001..ETH-060, got {len(eth_rows)} rows")
eq_seen = set()
for line in eth_text.splitlines():
    m = re.match(r"^\|\s*`(ETH-\d{3})`\s*\|", line)
    if not m:
        continue
    cols = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cols) < 7:
        err(f"{m.group(1)}: expected 7 columns, got {len(cols)}")
        continue
    eq = cols[2].strip("`")
    eq_seen.add(eq)
    if f"`{eq}`" not in {f"`EQ-{i:02d}`" for i in range(1, 22)}:
        err(f"{m.group(1)}: invalid question {eq}")
    if cols[3] != "PASS":
        err(f"{m.group(1)}: non-PASS result {cols[3]}")
    if not cols[4] or len(cols[4]) < 20:
        err(f"{m.group(1)}: missing concrete evidence")
missing_eq = [f"EQ-{i:02d}" for i in range(1, 22) if f"EQ-{i:02d}" not in eq_seen]
if missing_eq:
    err(f"ethics-audit missing EQ coverage: {missing_eq}")
if "| FIX |" in eth_text:
    err("ethics-audit contains open FIX row")
if "Thank You Test statement" not in eth_text:
    err("ethics-audit missing Thank You Test statement")

# ---------------------------------------------------------------- asset-engine coverage
ae_text = (DOCS / "asset-engine.md").read_text(encoding="utf-8") if (DOCS / "asset-engine.md").exists() else ""
ae_ids = re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", ae_text, re.M)
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
expected_visual = []
for a in non_font_assets:
    vs = a["variants"]
    for v in vs:
        expected_visual.append(a["id"] if len(vs) == 1 else f"{a['id']}-{v}")
expected_sfx = []
for s in SFX:
    vs = s["variants"]
    for v in vs:
        expected_sfx.append(s["id"] if len(vs) == 1 else f"{s['id']}-{v}")
expected_music = [f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]]
expected_anim = [a["id"] for a in ANIMS]
expected_store = [st["id"] for st in STORE]
expected_fonts = [f[0] for f in FONTS]
expected_all = expected_visual + expected_anim + expected_sfx + expected_music + expected_store + expected_fonts
ae_id_set = set(ae_ids)
for group_name, group in [("visual", expected_visual), ("anim", expected_anim), ("sfx", expected_sfx), ("music", expected_music), ("store", expected_store), ("fonts", expected_fonts)]:
    missing = [x for x in group if x not in ae_id_set]
    if missing:
        err(f"asset-engine missing {group_name} rows: {missing[:8]}")
extra = sorted(ae_id_set - set(expected_all))
if extra:
    err(f"asset-engine has unexpected row IDs: {extra[:10]}")
dups = sorted({x for x in ae_ids if ae_ids.count(x) > 1})
if dups:
    err(f"asset-engine duplicate row IDs: {dups[:10]}")
expected_total = len(expected_visual) + len(expected_anim) + len(expected_sfx) + len(expected_music) + len(expected_store)
if expected_total != 507 or len(expected_visual) != 215 or len(expected_anim) != 169 or len(expected_sfx) != 89 or len(expected_music) != 22 or len(expected_store) != 12:
    err(f"unexpected generated output counts: visual {len(expected_visual)}, anim {len(expected_anim)}, sfx {len(expected_sfx)}, music {len(expected_music)}, store {len(expected_store)}, total {expected_total}")
if "Coverage result: PASS — zero missing prompts." not in ae_text:
    err("asset-engine missing coverage PASS statement")
if any(x.startswith("TEMP-ASSET") for x in ae_id_set):
    err("asset-engine contains a TEMP-ASSET row (should list only final assets)")
# per-row prompt token checks
row_map = {}
for line in ae_text.splitlines():
    m = re.match(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", line)
    if m:
        row_map[m.group(1)] = line
for oid in expected_visual:
    if oid in ("AST-LOGO-001", "AST-UI-038"):
        continue
    if oid in row_map and not ("top-left 45" in row_map[oid] and "#162538" in row_map[oid] and "soft drop shadow" in row_map[oid]):
        err(f"asset-engine visual prompt {oid} missing 2.5D style tokens")
for oid in expected_anim:
    if oid in row_map and not ("top-left 45" in row_map[oid] and "#162538" in row_map[oid] and "Sheet layout:" in row_map[oid]):
        err(f"asset-engine animation prompt {oid} missing 2.5D/sheet tokens")
for oid in expected_sfx:
    if oid in row_map and not ("LUFS" in row_map[oid] and "dBTP" in row_map[oid] and "Length:" in row_map[oid]):
        err(f"asset-engine SFX prompt {oid} missing loudness/length tokens")
for oid in expected_music:
    if oid in row_map and not ("BPM" in row_map[oid] and "LUFS" in row_map[oid] and "loop" in row_map[oid].lower()):
        err(f"asset-engine music prompt {oid} missing BPM/LUFS/loop tokens")

# ---------------------------------------------------------------- asset register
reg_path = DOCS / "data" / "asset-register.csv"
if reg_path.exists():
    with reg_path.open(encoding="utf-8") as f:
        reg_rows = list(csv.DictReader(f))
    reg_ids = {r["asset_id"] for r in reg_rows}
    expected_reg = {a["id"] for a in ASSETS} | font_ids
    if reg_ids != expected_reg:
        err(f"asset register mismatch: missing {sorted(expected_reg - reg_ids)[:5]}, extra {sorted(reg_ids - expected_reg)[:5]}")
    if len(reg_rows) != len(expected_reg):
        err(f"asset register duplicate rows: {len(reg_rows)} rows for {len(expected_reg)} IDs")
    for r in reg_rows:
        for k in ("name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "status"):
            if not (r.get(k) or "").strip():
                err(f"asset register {r.get('asset_id')}: empty field {k}")
        if "TEMP-ASSET" in json.dumps(r):
            err(f"asset register {r.get('asset_id')} contains TEMP-ASSET")
else:
    err("asset-register.csv missing")

# art-assets mentions every base asset and font
art_text = (DOCS / "art-assets.md").read_text(encoding="utf-8") if (DOCS / "art-assets.md").exists() else ""
for a in ASSETS:
    if f"`{a['id']}`" not in art_text:
        err(f"art-assets.md inventory missing base asset {a['id']}")
for f_ in FONTS:
    if f"`{f_[0]}`" not in art_text:
        err(f"art-assets.md missing font {f_[0]}")

# ---------------------------------------------------------------- reuse audit
reuse_path = DOCS / "reuse-register.csv"
allowed_decisions = {"REUSE", "CONFIGURE", "COMPOSE", "EXTEND", "NEW", "REBUILD"}
if reuse_path.exists():
    with reuse_path.open(encoding="utf-8") as f:
        reuse_rows = list(csv.DictReader(f))
    required_cols = {"component_id", "name", "category", "status", "evidence", "capability_match", "decision", "rationale", "limitations", "integration_effort", "effort_saved", "tests"}
    if reuse_rows:
        missing_cols = required_cols - set(reuse_rows[0].keys())
        if missing_cols:
            err(f"reuse-register missing columns: {sorted(missing_cols)}")
    if len(reuse_rows) < 18:
        err(f"reuse-register expected at least 18 candidates, got {len(reuse_rows)}")
    for r in reuse_rows:
        if r.get("decision") not in allowed_decisions:
            err(f"reuse {r.get('component_id')}: invalid decision {r.get('decision')}")
        if r.get("decision") in ("NEW", "REBUILD") and "reuse failure" not in (r.get("rationale", "") + " " + r.get("limitations", "")).lower():
            err(f"reuse {r.get('component_id')}: NEW/REBUILD missing reuse-failure explanation")
        for k in ("evidence", "limitations", "tests", "rationale", "integration_effort", "effort_saved"):
            if not (r.get(k) or "").strip():
                err(f"reuse {r.get('component_id')}: empty field {k}")
    reuse_ids = {r["component_id"] for r in reuse_rows}
    for i in range(1, 19):
        if f"CMP-{i:03d}" not in reuse_ids:
            err(f"reuse-register missing CMP-{i:03d}")
else:
    err("reuse-register.csv missing")

# ---------------------------------------------------------------- module activation
mod_text = (DOCS / "module-activation.md").read_text(encoding="utf-8") if (DOCS / "module-activation.md").exists() else ""
CATALOG = [
    ("Game understanding and profile", "ACTIVE"), ("Mechanics and interaction", "ACTIVE"), ("UI and screens", "ACTIVE"),
    ("Player experience", "ACTIVE"), ("Prototype and validation", "ACTIVE"), ("Reuse audit", "ACTIVE"),
    ("Technical architecture", "ACTIVE"), ("Art and asset pipeline", "ACTIVE"), ("QA and playtesting", "ACTIVE"),
    ("Accessibility and localization", "ACTIVE"), ("Ethics", "ACTIVE"), ("Game feel and reward", "ACTIVE"),
    ("Level and content design", "ACTIVE"), ("Narrative and world", "ACTIVE"),
    ("Progression and economy", "ACTIVE"), ("Simulation and systems", "ACTIVE"),
    ("AI and procedural systems", "NOT APPLICABLE"), ("Animation and audio", "ACTIVE"),
    ("Monetization and live ops", "NOT APPLICABLE"), ("Retention", "NOT APPLICABLE"),
    ("Analytics and privacy", "NOT APPLICABLE"), ("Release and legal", "ACTIVE"), ("Asset prompts", "ACTIVE"),
]
for name, status in CATALOG:
    pat = r"^\|\s*" + re.escape(name) + r"\s*\|\s*" + status
    if not re.search(pat, mod_text, re.M):
        err(f"module-activation missing row or status for {name} ({status})")
if "19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED" not in mod_text:
    err("module-activation counts line '19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED' missing")
for name in ("AI and procedural systems", "Monetization and live ops", "Retention", "Analytics and privacy"):
    m = re.search(r"^\|\s*" + re.escape(name) + r"\s*\|[^|]*\|([^|]+)\|", mod_text, re.M)
    if not m or len(m.group(1).strip()) < 20:
        err(f"module-activation N/A reason missing for {name}")

# ---------------------------------------------------------------- deliverable manifest
manifest = (DOCS / "deliverable-manifest.md").read_text(encoding="utf-8") if (DOCS / "deliverable-manifest.md").exists() else ""
del_rows = re.findall(r"^\|\s*`(DEL-\d{3})`\s*\|", manifest, re.M)
if len(del_rows) < 25 or len(del_rows) != len(set(del_rows)):
    err(f"deliverable-manifest expected at least 25 unique DEL rows, got {len(del_rows)}")
for line in manifest.splitlines():
    m = re.match(r"^\|\s*`(DEL-\d{3})`\s*\|", line)
    if not m:
        continue
    cols = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cols) < 9:
        err(f"{m.group(1)}: expected 9 manifest columns, got {len(cols)}")
        continue
    status = cols[4]
    if not (status.startswith("Written") or status.startswith("N/A")):
        err(f"{m.group(1)}: status must be Written or N/A, got '{status}'")
    if status.startswith("N/A") and len(status.replace("N/A", "").strip(" —-")) < 10:
        err(f"{m.group(1)}: N/A status must include reason")

# ---------------------------------------------------------------- forbidden placeholders and draft phrasing
for p in sorted(DOCS.rglob("*.md")):
    if p.name in ("id-registry.md",):
        continue
    txt = p.read_text(encoding="utf-8")
    for pat, label in [(r"\bTBD\b", "TBD"), (r"\betc\.", "etc."), (r"and so on", "and so on"), (r"\bTODO\b", "TODO")]:
        if re.search(pat, txt, re.I):
            err(f"{p.relative_to(DOCS)} contains forbidden placeholder phrase '{label}'")
    for pat in (r"\?\s*no\b", r"\?\s*Use\b"):
        if re.search(pat, txt):
            err(f"{p.relative_to(DOCS)} contains unresolved draft phrasing '{pat}'")
# wildcard refs that confuse reference resolution (explicit check to keep docs precise)
for p in sorted(DOCS.rglob("*.md")):
    if p.name in ("id-registry.md", "GAME-DESIGN.md"):
        continue
    txt = p.read_text(encoding="utf-8")
    for bad in ("AST-BG-C*-*", "AST-BG-C4-*"):
        if bad in txt:
            err(f"{p.relative_to(DOCS)} contains ambiguous wildcard asset reference '{bad}'; list IDs explicitly")

# ---------------------------------------------------------------- ID registry coverage and reference resolution
registry = (DOCS / "registers" / "id-registry.md").read_text(encoding="utf-8") if (DOCS / "registers" / "id-registry.md").exists() else ""
reg_set = set(re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", registry, re.M))
must_be_in_registry = (
    set(req_ids) | set(asm_ids) | set(dec_ids) | set(oq_ids) | set(risk_ids) | set(pol_ids) |
    set(tc_set) | set(screen_rows) | {l["id"] for l in LEVELS} | {c["id"] for c in CHAPTERS} |
    {b["id"] for b in BEATS} | {e["id"] for e in EPILOGUES} | {e["ending"] for e in EPILOGUES} |
    {c["id"] for c in CAST} | {r["id"] for r in RESTORATIONS} | {m["id"] for m in MEMORIES} |
    {f"DM-{i:03d}" for i in range(1, 19)} | set(eth_rows) | {f"EQ-{i:02d}" for i in range(1, 22)} |
    {f"MECH-{i:03d}" for i in range(1, 11)} | {f"CTRL-{i:02d}" for i in range(1, 14)} |
    {f"OBJ-{i:03d}" for i in range(1, 17)} | {f"SYS-{i:03d}" for i in range(1, 19)} |
    {f"CMP-{i:03d}" for i in range(1, 19)} | {f"PARAM-{i:02d}" for i in range(1, 16)} |
    {f"VAL-SIM-{i:02d}" for i in range(1, 6)} | {f"UNLOCK-{i:02d}" for i in range(1, 13)} |
    {f"LIC-{i:03d}" for i in range(1, 13)} | {f"TEMP-ASSET-{i:03d}" for i in range(1, 9)} |
    set(expected_anim) | set(expected_sfx) | set(expected_music) | set(expected_visual) |
    set(expected_store) | {f[0] for f in FONTS} | {h["id"] for h in HAPTICS} |
    {f"MOTIF-{n}" for n in ("BOBO", "NIM", "PELL", "WARDEN")} |
    {f"ELEV-{i}" for i in range(4)}
)
missing_reg = sorted(x for x in must_be_in_registry if x not in reg_set)
if missing_reg:
    err(f"id-registry missing {len(missing_reg)} IDs, first: {missing_reg[:15]}")

defined_anm = set(expected_anim)
defined_sfx_out = set(expected_sfx)
defined_mus = {m["id"] for m in MUSIC} | set(expected_music)
defined_ast_out = set(expected_visual) | {f[0] for f in FONTS}
defined_ast_base = {a["id"] for a in ASSETS} | {f[0] for f in FONTS} | defined_ast_out
defined_store = set(expected_store)
defined_hap = {h["id"] for h in HAPTICS}
defined_tc = set(tc_set)
defined_scr = set(screen_rows)
defined_lvl = {l["id"] for l in LEVELS}
defined_stb = {b["id"] for b in BEATS}
defined_epi = {e["id"] for e in EPILOGUES}
defined_ending = {e["ending"] for e in EPILOGUES}
defined_ch = {c["id"] for c in CAST}
defined_chap = {c["id"] for c in CHAPTERS}
defined_restore = {r["id"] for r in RESTORATIONS}
defined_mem = {m["id"] for m in MEMORIES}
defined_dm = {f"DM-{i:03d}" for i in range(1, 19)}
defined_eth = {f"ETH-{i:03d}" for i in range(1, 61)}
defined_eq = {f"EQ-{i:02d}" for i in range(1, 22)}
defined_req = set(req_ids)
defined_asm = set(asm_ids)
defined_dec = set(dec_ids)
defined_oq = set(oq_ids)
defined_rsk = set(risk_ids)
defined_pol = set(pol_ids)
defined_mech = {f"MECH-{i:03d}" for i in range(1, 11)}
defined_ctrl = {f"CTRL-{i:02d}" for i in range(1, 14)}
defined_obj = {f"OBJ-{i:03d}" for i in range(1, 17)}
defined_sys = {f"SYS-{i:03d}" for i in range(1, 19)}
defined_cmp = {f"CMP-{i:03d}" for i in range(1, 19)}
defined_param = {f"PARAM-{i:02d}" for i in range(1, 16)}
defined_valsim = {f"VAL-SIM-{i:02d}" for i in range(1, 6)}
defined_unlock = {f"UNLOCK-{i:02d}" for i in range(1, 13)}
defined_lic = {f"LIC-{i:03d}" for i in range(1, 13)}
defined_tmp = {f"TEMP-ASSET-{i:03d}" for i in range(1, 9)}
defined_motif = {f"MOTIF-{n}" for n in ("BOBO", "NIM", "PELL", "WARDEN")}
defined_elev = {f"ELEV-{i}" for i in range(4)}
defined_col = set(re.findall(r"`(COL-[A-Z0-9]+(?:-[A-Z0-9]+)*)`", (DOCS / "screens-and-ui.md").read_text(encoding="utf-8"))) if (DOCS / "screens-and-ui.md").exists() else set()

CHECK_PATTERNS = [
    ("ANM", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", defined_anm),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", defined_sfx_out | {s["id"] for s in SFX}),
    ("MUS", r"MUS-\d{3}(?:-[a-z_]+)?", defined_mus),
    ("AST", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", defined_ast_base),
    ("STORE", r"STORE-\d{3}", defined_store),
    ("HAP", r"HAP-\d{3}", defined_hap),
    ("SCR", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+", defined_scr),
    ("LVL", r"LVL-\d{2}-\d{2}", defined_lvl),
    ("STB", r"STB-\d{3}", defined_stb),
    ("EPI", r"EPI-\d{3}", defined_epi),
    ("ENDING", r"ENDING-\d{2}", defined_ending),
    ("CH", r"CH-\d{2}", defined_ch),
    ("CHAP", r"CHAP-\d{2}", defined_chap),
    ("RESTORE", r"RESTORE-\d{2}", defined_restore),
    ("MEM", r"MEM-\d{2}", defined_mem),
    ("DM", r"DM-\d{3}", defined_dm),
    ("ETH", r"ETH-\d{3}", defined_eth),
    ("EQ", r"EQ-\d{2}", defined_eq),
    ("REQ", r"REQ-\d{3}", defined_req),
    ("ASM", r"ASM-\d{3}", defined_asm),
    ("DEC", r"DEC-\d{3}", defined_dec),
    ("OQ", r"OQ-\d{3}", defined_oq),
    ("RSK", r"RSK-\d{3}", defined_rsk),
    ("POL", r"POL-\d{3}", defined_pol),
    ("TC", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+", defined_tc),
    ("MECH", r"MECH-\d{3}", defined_mech),
    ("CTRL", r"CTRL-\d{2}", defined_ctrl),
    ("OBJ", r"OBJ-\d{3}", defined_obj),
    ("SYS", r"SYS-\d{3}", defined_sys),
    ("CMP", r"CMP-\d{3}", defined_cmp),
    ("PARAM", r"PARAM-\d{2}", defined_param),
    ("VAL-SIM", r"VAL-SIM-\d{2}", defined_valsim),
    ("UNLOCK", r"UNLOCK-\d{2}", defined_unlock),
    ("LIC", r"LIC-\d{3}", defined_lic),
    ("TEMP-ASSET", r"TEMP-ASSET-\d{3}", defined_tmp),
    ("MOTIF", r"MOTIF-[A-Z]+", defined_motif),
    ("ELEV", r"ELEV-\d", defined_elev),
    ("COL", r"COL-[A-Z0-9]+(?:-[A-Z0-9]+)*", defined_col),
]
for p in sorted(DOCS.rglob("*")):
    if not p.is_file() or p.suffix not in (".md", ".json", ".csv"):
        continue
    rel = p.relative_to(DOCS).as_posix()
    if rel in ("registers/id-registry.md", "GAME-DESIGN.md", "registers/traceability.csv", "data/asset-register.csv", "reuse-register.csv"):
        continue
    txt = p.read_text(encoding="utf-8", errors="replace")
    # strip explicit wildcard fragments before scanning so ranges do not create junk tokens
    txt = re.sub(r"AST-BG-C\*-\*", "", txt)
    for fam, pat, ok in CHECK_PATTERNS:
        rx = re.compile(r"\b(" + pat + r")\b")
        for m in rx.finditer(txt):
            val = m.group(1).rstrip(".,")
            if val in ok:
                continue
            # Accept shorthand family prefixes such as ANM-CH-001, SFX-CHAR-001, ANM-UI-009-node
            # when they refer to a concrete defined ID with an additional -suffix.
            if fam in ("ANM", "SFX") and any(d.startswith(val + "-") for d in ok):
                continue
            if fam == "AST" and any(d.startswith(val + "-") for d in ok):
                continue
            err(f"{rel}: unresolved {fam} reference '{val}'")

# ---------------------------------------------------------------- master docs and progress sanity
game_design = (DOCS / "GAME-DESIGN.md").read_text(encoding="utf-8") if (DOCS / "GAME-DESIGN.md").exists() else ""
for marker in ("## 1.", "## 2.", "## 3.", "Final self-check", "HOLD", "Bounce Billiards"):
    if marker not in game_design:
        err(f"GAME-DESIGN.md missing marker '{marker}'")
if len(game_design) < 5000:
    err(f"GAME-DESIGN.md too short ({len(game_design)} chars)")
progress = (DOCS / "PROGRESS.md").read_text(encoding="utf-8") if (DOCS / "PROGRESS.md").exists() else ""
for marker in ("Gate 1", "Gate 2", "Gate 3", "Gate 4", "Gate 5", "Gate 6", "HOLD", "Next actions"):
    if marker not in progress:
        err(f"PROGRESS.md missing marker '{marker}'")

# ---------------------------------------------------------------- summary
print("Bounce Billiards package validation")
print(f"  requirements: {len(req_ids)} | tests: {len(tc_rows)} | traceability links: {trace_count} | screens: {len(screen_rows)} | levels: {len(json_ids)} | samples: {sample_count} | optional echoes: {total_optional}")
print(f"  story beats: {len(BEATS)} | epilogues: {len(EPILOGUES)} | rewards: {len(dm_rows)} | ethics rows: {len(eth_rows)}")
print(f"  asset-engine rows: {len(ae_ids)} | expected outputs: {len(expected_visual)}+{len(expected_anim)}+{len(expected_sfx)}+{len(expected_music)}+{len(expected_store)} = {expected_total} + {len(expected_fonts)} fonts")
print(f"  asset register rows: {len(reg_rows) if reg_path.exists() else 0} | ID registry IDs: {len(reg_set)} | reuse candidates: {len(reuse_rows) if reuse_path.exists() else 0}")
if warnings:
    print("WARNINGS:")
    for w in warnings[:20]:
        print("  -", w)
if errors:
    print(f"FAILED with {len(errors)} error(s):")
    for e in errors[:120]:
        print("  ERROR:", e)
    sys.exit(1)
print("PASS: zero validation errors")
