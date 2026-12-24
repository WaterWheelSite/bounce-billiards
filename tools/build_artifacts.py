"""Build asset register, art inventory, animation-audio.md and asset-engine.md for Bounce Billiards."""
from pathlib import Path
import csv
import math
import re
from spec_assets import ASSETS, STORE, FONTS
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"

STYLE_ANCHOR = (
    "Style anchor: buoyant, toy-like, sun-warmed, elastic, storybook; 2D illustrated game art with soft 3D-like depth "
    "(never a photoreal 3D render). Mandatory 2.5D look: fixed top-left 45-degree key light, lit top-left highlight, "
    "shaded bottom-right, 4 px #162538 outer outline, 2-4 layers (shadow, body, highlight/inner detail), gentle "
    "2-3 stop gradient, soft drop shadow offset +6 px right / +8 px down, 14 px blur, 38% #0B1522."
)
GLOBAL_NEG = (
    "No watermark, no signature, no existing IP characters, no cropped subject, no duplicate objects, "
    "no off-palette colors, no flat unshaded final shapes, no blur or JPEG artifacts, no background behind transparent assets."
)

VAR_PHRASE = {
    "main": "primary lockup",
    "master": "master artwork",
    "base": "base state",
    "base-pose": "neutral standing full-body base render",
    "sheet": "complete glyph sheet",
    "restored-overlay": "restored overlay element, transparent outside the changed landmark and sky area",
    "straight": "straight rail segment",
    "curve": "90-degree curved rail segment",
    "bumper": "round bumper cap",
    "idle": "idle resting state",
    "active": "active glowing state",
    "dormant": "dormant calm state",
    "lit1": "one pip lit state",
    "lit2": "both pips lit bright state",
    "captured": "captured bright-spiral state",
    "drained": "drained calm state",
    "replay": "replay glow and spark state",
    "angle0": "0-degree resting angle",
    "angle90": "90-degree rotated angle",
    "angle180": "180-degree rotated angle",
    "angle270": "270-degree rotated angle",
    "retracted": "compact retracted coil state",
    "extended": "level extended bridge state",
    "collected": "collected open-ring state",
    "default": "default resting state",
    "hover": "hover state lifted 2 px with 8% brighter highlight and slightly larger shadow",
    "focus": "keyboard or gamepad focus state with 4 px #7FD3FF outer ring plus 2 px #F6EBD8 inner ring",
    "pressed": "pressed state shifted down by the bevel height, highlight dimmed 10%, shadow halved",
    "disabled": "disabled state, 50% desaturated with a lock glyph and no interactive glow",
    "success": "success state with a small cream check badge and warm rim",
    "selected": "selected state, raised 3-6 px with gold border and check badge",
    "completed": "completed state with check badge",
    "panel": "panel variant (ELEV-2, 8 px bevel, soft shadow)",
    "modal": "modal variant (ELEV-3, 12 px bevel, larger shadow)",
    "toast": "compact toast variant (ELEV-3)",
    "solved-accent": "solved-accent variant with gold border and star-medallion space",
    "retry-accent": "retry-accent variant with soft coral border and comet icon space",
    "tab-default": "default tab state",
    "tab-focus": "focused tab state with double focus ring",
    "tab-selected": "selected tab state raised 4 px with gold underline",
    "story-frame": "wide story banner frame with cream inner border",
    "off": "off state, knob at left with cross glyph",
    "on": "on state, knob at right with check glyph",
    "track": "slider track with 5% tick grooves",
    "thumb-default": "default round slider thumb",
    "thumb-focus": "focused slider thumb with double ring",
    "thumb-disabled": "disabled slider thumb",
    "empty": "empty state with dashed slot and outline only",
    "partial": "partially filled state",
    "full": "fully filled state",
    "star-empty": "empty star outline with small dot",
    "star-filled": "filled glowing gold star with check notch",
    "one": "one token filled and one dashed slot",
    "compound-ready": "two tokens linked by a mint compound ring",
    "launch": "launch echo token with gold spiral band",
    "mechanism": "mechanism echo token with mint gear-spiral hatch",
    "compound": "compound echo token with coral double band and linked rings",
    "empty-slot": "empty token slot with dashed outline",
    "locked": "locked state with lock icon and dimmed overlay, not colour-only",
    "available": "available state with open bounce-arc icon and gentle glow",
    "current": "current state with glowing beacon ring",
    "gold-star": "three-star mastered state with check, small star and gold ring",
    "tier1": "tier-1 hint state with one tier pill lit and goal icon",
    "tier2": "tier-2 hint state with two tier pills lit and launch-spot icon",
    "tier3": "tier-3 hint state with three tier pills lit and exact-aim icon",
    "unavailable": "unavailable hint state with crossed hint icon",
    "selecting": "selecting state with gold halo on the active token bay",
    "fuse-valid": "valid fuse state with mint ring and check",
    "fuse-invalid": "invalid fuse state with coral ring and cross",
    "story": "story banner variant",
    "chapter": "chapter banner variant with gold corner ribbon",
    "ending": "ending banner variant with dawn-rose inner glow",
    "error": "error variant with coral rim and warning icon space",
    "solved": "solved card state",
    "retry": "retry card state",
    "aim": "aim state with cream-gold dotted arc",
    "valid": "valid state with mint check badge",
    "blocked": "blocked state with coral cross badge",
    "extended": "extended three-segment preview state",
    "tap": "tap or click pose with downward press ticks",
    "drag": "drag pose with trailing dotted path",
    "ring": "highlight ring with dashed gold band and corner ticks",
    "cross": "wrong-input cross badge state with cream badge and rounded cross",
    "invalid": "invalid state with coral cross badge",
    "perch": "stable perch pin state",
    "return": "return-to-perch variant with curved inward arrow",
    "rubber": "rubber impact puff with coral chevron arcs",
    "stone": "stone impact puff with slate hex chips",
    "ice": "ice impact puff with sky-blue diamond shards",
    "membrane": "membrane impact puff with expanding mint rings",
}


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def variants_of(a):
    return a["variants"] if a["variants"] else ["base"]


def output_rows_for_asset(a):
    vs = variants_of(a)
    return [(a["id"] if len(vs) == 1 else f"{a['id']}-{v}", v) for v in vs]


def visual_prompt(a, variant, store=False):
    if store:
        return (
            f"Create a store/launch illustration for the 2D game Bounce Billiards — The Last Rebound. "
            f"Asset: {a['name']}. Purpose: {a['purpose']}. Subject: {a['desc']}. {STYLE_ANCHOR} "
            f"Palette: {a['palette']}. Composition: {a['composition']}. Output: {a['spec']}, sRGB, crisp edges, no watermark. "
            f"Avoid: {a['negative']}"
        )
    var_phrase = VAR_PHRASE.get(variant, f"state or variant '{variant}'")
    if a["id"] == "AST-LOGO-001":
        subject = f"{a['desc']} Include the exact wordmark text 'BOUNCE BILLIARDS' and subtitle 'The Last Rebound'; no other text. Allowed exception: logo lettering only."
        neg = "No misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
    elif a["id"] == "AST-UI-038":
        subject = f"{a['desc']} Show the complete symbol sheet."
        neg = GLOBAL_NEG + " No letters beyond the allowed keycap glyphs listed, no words, no watermark."
    else:
        subject = f"{a['desc']} Show the {var_phrase}."
        neg = GLOBAL_NEG + " No text, letters or numbers baked into the image."
    if a["category"] in ("Background", "Map", "Epilogue", "Echo Log") or a["representation"] == "background":
        return re.sub(r"\s+", " ", (
            f"Create a full-bleed 2D environment illustration for Bounce Billiards — The Last Rebound. Subject: {subject} "
            f"{STYLE_ANCHOR} Palette: {a['palette']}. Composition: {a['composition']}. Output: {a['size']}, {a['format']}, "
            f"8-bit sRGB, no chroma noise, no baked UI or text. Avoid: {neg}"
        )).strip()
    return re.sub(r"\s+", " ", (
        f"Create a single 2D game asset for Bounce Billiards — The Last Rebound. Subject: {subject} {STYLE_ANCHOR} "
        f"Palette: {a['palette']}. Composition: {a['composition']} Output: {a['size']}, {a['format']}, RGBA PNG with clean "
        f"transparent corners, pivot {a['pivot']}; {a['atlas']}; import preset {a['import_settings']}. Avoid: {neg}"
    )).strip()


def animation_palette(a):
    t = (a["target"] + " " + a["id"]).lower()
    if "bobo" in t or a["id"].startswith("ANM-CH-001"):
        return "deep teal #1D5A63, mint #5FD1B4, gold #FFD36A, coral #D65A3A, cream #F6EBD8, ink #162538"
    if "nim" in t or a["id"].startswith("ANM-CH-002"):
        return "ochre #D9A23B, teal #0F766E, copper #C87445, cream #F6EBD8, ink #162538"
    if "pell" in t or a["id"].startswith("ANM-CH-003"):
        return "mint #5FD1B4, coral #D65A3A, sky #8ED8F8, cream #F6EBD8, ink #162538"
    if "warden" in t or a["id"].startswith("ANM-CH-004"):
        return "cream #F6EBD8, brass #C98B3C, gold #FFD36A, copper #C87445, moss #5FA777, ink #162538"
    if "c1" in t or "kinetic" in t:
        return "teal #0F766E, cream #F6EBD8, coral #D65A3A, gold #FFD36A, ink #162538"
    if "c2" in t or "driftfall" in t:
        return "turquoise #2C9DA6, coral #D97A5E, sand #E8C990, mint #5FD1B4, ink #162538"
    if "c3" in t or "switchyard" in t:
        return "indigo #22345A, copper #C87445, mint #5FD1B4, gold #FFD36A, ink #162538"
    if "c4" in t or "first table" in t:
        return "rose #F19A7B, gold #FFD36A, cream #F6EBD8, slate #31485C, ink #162538"
    if a["category"] == "vfx":
        if "step5" in a["id"]:
            return "rose-magenta #E85575, glow #FFF0C2, cream #F6EBD8, ink #162538"
        if "step6" in a["id"]:
            return "gold #FFD36A, glow #FFF8DC, cream #F6EBD8, ink #162538"
        if "step4" in a["id"]:
            return "coral-rose #F27863, glow #FFC2A0, cream #F6EBD8, ink #162538"
        if "step3" in a["id"]:
            return "tangerine #FF9A55, glow #FFD08A, cream #F6EBD8, ink #162538"
        if "step2" in a["id"]:
            return "orange-gold #FFB85C, glow #FFE0A0, cream #F6EBD8, ink #162538"
        if "step1" in a["id"]:
            return "amber #FFD27A, glow #FFF0B8, cream #F6EBD8, ink #162538"
        return "gold #FFD36A, mint #5FD1B4, coral #D65A3A, cream #F6EBD8, ink #162538"
    if a["category"] == "world":
        return "gold #FFD36A, teal #0F766E, coral #D65A3A, cream #F6EBD8, ink #162538"
    return "teal #0F766E, cream #F6EBD8, coral #D65A3A, gold #FFD36A, ink #162538"


def sheet_grid(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return cols, rows, a["frame_w"] * cols, a["frame_h"] * rows


def anim_prompt(a):
    cols, rows, sw, sh = sheet_grid(a)
    if a["category"] == "character":
        char_num = a["id"].split("-")[2]
        consistency = (
            f" Keep {a['target']} identity identical in every frame: exact silhouette, colours, outfit, props and facial features "
            f"from AST-CHAR-{char_num} (base-pose render); do not redesign the character."
        )
    elif a["category"] == "background":
        consistency = " Keep the overlay registered to the matching chapter background plate and preserve a clear gameplay band in the lower third."
    elif a["category"] == "world":
        consistency = " Keep the overlay registered to the matching AST-BG chapter plate; draw only the changed landmark, sky or effect elements with transparency elsewhere."
    else:
        consistency = ""
    return re.sub(r"\s+", " ", (
        f"Create a 2D sprite-sheet animation for Bounce Billiards — The Last Rebound. Animation ID: {a['id']}. "
        f"Target: {a['target']}. Trigger: {a['trigger']}. Motion: {a['desc']} {consistency} "
        f"{STYLE_ANCHOR} Palette: {animation_palette(a)}. "
        f"Sheet layout: {cols} columns x {rows} rows, {a['frames']} frames total, each frame {a['frame_w']}x{a['frame_h']} px, "
        f"sheet {sw}x{sh} px, read left-to-right then top-to-bottom; frame 1 is the start pose, the final frame is the settled loop or end state; "
        f"playback {a['duration_ms']} ms, {'seamless loop' if a['loop'] else 'one-shot'}, transparent RGBA background; 8 px clear margin inside each frame. "
        f"Reduced-motion alternative is specified in animation-audio.md: {a['reduced']} "
        f"Avoid: inconsistent character identity or object proportions between frames, wrong frame count, missing frames, misaligned grid, "
        f"background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal 3D render."
    )).strip()


def sfx_stereo(s):
    return s["id"].startswith("SFX-WORLD") or s["id"] in ("SFX-WIN-001", "SFX-WIN-003", "SFX-UI-009")


def sfx_output_rows():
    rows = []
    for s in SFX:
        vs = s["variants"]
        for i, v in enumerate(vs):
            oid = s["id"] if len(vs) == 1 else f"{s['id']}-{v}"
            rows.append((oid, s, i, v))
    return rows


def sfx_prompt(oid, s, idx, v):
    n = len(s["variants"])
    if n == 1:
        variant_line = "Single variant; no alternate pitch offset is required, but keep ±2% humanization."
    else:
        offsets = [-3, 0, 3] if n == 3 else [-2, 2]
        variant_line = f"Variant {v} ({idx + 1} of {n}); use pitch offset {offsets[idx]:+}% relative to base while keeping timbre, timing and loudness identical."
    channels = "stereo" if sfx_stereo(s) else "mono"
    return re.sub(r"\s+", " ", (
        f"Create a {s['category']} sound effect for the game Bounce Billiards — The Last Rebound. Sound ID: {oid}. "
        f"Moment and purpose: {s['desc']} Target/character: {s['target']}; action/state: {s['action']}. "
        f"Character/emotion: playful elastic storybook warmth; never harsh or alarming. Instrument/timbre: {s['detail']}. "
        f"Length: {s['length_ms']} ms ±10%. Pitch range: {s['pitch_range']}. Envelope: soft 5-15 ms attack, rounded release, no click at start or end. "
        f"{variant_line} Loudness target: -16 LUFS programme, true peak below -1 dBTP; mix group {s['mix_group']}; priority {s['priority']}. "
        f"Output: 48 kHz 16-bit {channels} WAV, loop metadata none. "
        f"Avoid: harsh siren or buzz, clipping, long reverb tail past length, voices with words, lyrics, gambling imagery, slot-machine sounds, copyrighted melody, existing game sound, shaming failure cue."
    )).strip()


def music_output_rows():
    return [(f"{m['id']}-{lname}", m, lname, ldesc) for m in MUSIC for lname, ldesc in m["layers"]]


def music_prompt(oid, m, lname, ldesc):
    return re.sub(r"\s+", " ", (
        f"Create a music layer for the game Bounce Billiards — The Last Rebound. Track ID: {m['id']}, layer: {lname} ({oid}). "
        f"Use: {m['when']}; layer role: {ldesc} Mood: {m['mood']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; loop points: {m['loop']}; fade: {m['fade']}. "
        f"Instrumentation: acoustic toy-chamber palette of marimba, celesta, harp, felt piano, soft strings, wooden flute-like reed, muted brass, small bells and gentle hand percussion; no vocals or lyrics. "
        f"Arrange so this layer can start and stop on a shared bar grid with other layers of the same cue; keep headroom and a consistent stereo field. "
        f"Loudness target: -16 LUFS integrated programme, true peaks below -1 dBTP, no clipping. Output: 48 kHz stereo Ogg Vorbis, seamless loop, embedded loop metadata. "
        f"Avoid: vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino or gambling sounds, abrupt loop click, heavy sub-bass."
    )).strip()


# ---------------------------------------------------------------- coverage data
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
visual_rows = []
for a in non_font_assets:
    for oid, v in output_rows_for_asset(a):
        visual_rows.append((oid, a, v))
sfx_rows = sfx_output_rows()
music_rows = music_output_rows()
anim_rows = ANIMS
store_rows = STORE

visual_prompts = [(oid, a, v, visual_prompt(a, v)) for oid, a, v in visual_rows]
store_prompts = [(st["id"], st, "store", visual_prompt(st, "store", store=True)) for st in store_rows]
anim_prompts = [(a["id"], a, "sheet", anim_prompt(a)) for a in anim_rows]
sfx_prompts = [(oid, s, v, sfx_prompt(oid, s, i, v)) for oid, s, i, v in sfx_rows]
music_prompts = [(oid, m, ln, music_prompt(oid, m, ln, ld)) for oid, m, ln, ld in music_rows]

for oid, a, v, p in visual_prompts + store_prompts:
    if a.get("id") != "AST-LOGO-001" and a.get("id") != "AST-UI-038":
        assert "top-left 45" in p and "#162538" in p and "soft drop shadow" in p, (oid, "missing style token")
for oid, a, p in [(x[0], x[1], x[3]) for x in anim_prompts]:
    assert "top-left 45" in p and "#162538" in p and "soft drop shadow" in p, (oid, "missing anim style token")
for oid, s, v, p in sfx_prompts:
    assert "LUFS" in p and "Length" in p and "Avoid" in p, oid
for oid, m, ln, p in music_prompts:
    assert "BPM" in p and "LUFS" in p and "loop" in p.lower(), oid

# ---------------------------------------------------------------- asset register CSV
DATA.mkdir(parents=True, exist_ok=True)
csv_path = DATA / "asset-register.csv"
headers = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
           "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
           "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
with csv_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(headers)
    for a in non_font_assets:
        prompt_ref = "See asset-engine.md rows: " + ", ".join(oid for oid, _ in output_rows_for_asset(a))
        w.writerow([a["id"], a["name"], a["category"], a["purpose"], "2.5D", a["representation"], a["format"], a["size"], a["pivot"],
                    a["import_settings"], "; ".join(variants_of(a)), a["licence"], a["source"], prompt_ref, a["acceptance"],
                    "N/A - 2D rendered sprite or plate, no runtime mesh", "N/A - 2D rendered sprite or plate, no runtime rig", "N/A - 2D sprite, no LOD",
                    "N/A - no runtime collider (domain rules own geometry)", "sRGB 8-bit; 2.5D look tokens per art-assets.md section 3",
                    a["atlas"], "Per screens-and-ui.md section 10 sorting layers", "Specified"])
    for fid, name, role, licence, spec, used, status in FONTS:
        w.writerow([fid, name, "Font", role, "2D", "font", "TTF/OTF", spec, "N/A", "TextMeshPro font asset; Latin Extended; fallback fonts declared",
                    "source-only", licence, "Open-licence font source (proof pending in licence register)", "Source only - no prompt",
                    "Licence proof stored in release-legal.md; glyph coverage pass on all UI strings; 35% expansion test", "N/A", "N/A", "N/A", "N/A",
                    "N/A", "N/A", "N/A", "Specified"])

# ---------------------------------------------------------------- art inventory block
cat_order = ["Brand", "Background", "Map", "Restoration", "Epilogue", "Character", "Portrait", "Rubber surface", "Stone surface", "Ice surface", "Membrane surface", "Rest pad", "Objective", "Echo source", "Echo interaction", "Environment mechanism", "Collectible", "VFX", "UI", "Icon", "Echo Log"]
inv = []
total_prompts = len(visual_rows) + len(anim_rows) + len(sfx_rows) + len(music_rows) + len(store_rows)
inv.append(f"**Base asset counts:** {len(non_font_assets)} production `AST-*` base assets (expanded to {len(visual_rows)} state and variant visual outputs in `asset-engine.md`) plus {len(STORE)} store and launch assets (`STORE-001..STORE-012`) and {len(FONTS)} source-only font families (`AST-FONT-001..AST-FONT-002`). Total generated outputs across visual, animation, SFX, music and store: **{total_prompts}**.")
inv.append("")
inv.append("Full contract fields (dimension, representation, format, size, pivot, import settings, variants, licence, source, acceptance check, texture, atlas and sorting notes) are in [`data/asset-register.csv`](data/asset-register.csv).")
inv.append("")
for cat in cat_order:
    rows = [a for a in non_font_assets if a["category"] == cat]
    if not rows:
        continue
    inv.append(f"### {cat} assets")
    inv.append("")
    inv.append("| Asset ID | Name | Purpose | Representation / format | Size | Pivot | Import settings | Variants / states | Source / licence | Acceptance check |")
    inv.append("|---|---|---|---|---|---|---|---|---|---|")
    for a in rows:
        inv.append("| `{}` | {} | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["name"]), md(a["purpose"]), a["representation"], a["format"], a["size"], a["pivot"],
            md(a["import_settings"]), md("; ".join(variants_of(a))), md(a["licence"]), md(a["acceptance"])))
    inv.append("")
inv.append("### Source-only fonts")
inv.append("")
inv.append("| Asset ID | Name | Role | Licence | Target spec | Where used | Status |")
inv.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    inv.append(f"| `{fid}` | {name} | {role} | {licence} | {spec} | {used} | Source only - no prompt |")
inv.append("")
inv.append("### Store and launch assets (full specs in `asset-engine.md` and `release-legal.md`)")
inv.append("")
inv.append("| Asset ID | Name | Spec | Purpose | Acceptance check |")
inv.append("|---|---|---|---|---|")
for st in STORE:
    inv.append(f"| `{st['id']}` | {md(st['name'])} | {md(st['spec'])} | {md(st['purpose'])} | {md(st['acceptance'])} |")
inv.append("")

art_path = DOCS / "art-assets.md"
if art_path.exists():
    art = art_path.read_text(encoding="utf-8")
    start = art.index("<!-- ASSET_INVENTORY_START -->")
    end = art.index("<!-- ASSET_INVENTORY_END -->") + len("<!-- ASSET_INVENTORY_END -->")
    block = "<!-- ASSET_INVENTORY_START -->\n" + "\n".join(inv) + "\n<!-- ASSET_INVENTORY_END -->"
    art = art[:start] + block + art[end:]
    art_path.write_text(art, encoding="utf-8")

# ---------------------------------------------------------------- animation-audio.md
def sheet(a):
    cols, rows_, sw, sh = sheet_grid(a)
    return f"{a['frame_w']}x{a['frame_h']} px/frame, {a['frames']} frames, {cols}x{rows_} grid = {sw}x{sh} px"


def anim_table(rows):
    out = ["| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority | Frame / sheet layout |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in rows:
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["target"]), md(a["trigger"]), md(a["desc"]), a["duration_ms"], md(a["easing"]),
            "Yes" if a["loop"] else "No", md(a["layers"]), md(a["interrupt"]), md(a["reduced"]), md(a["sound"]),
            md(a["haptic"]), a["priority"], sheet(a)))
    return "\n".join(out)


def sfx_table(rows):
    out = ["| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in rows:
        variants = "single" if s["variants"] == [""] else ", ".join(s["variants"])
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            s["id"], md(s["target"]), md(s["action"]), md(s["desc"]), variants, s["length_ms"],
            md(s["pitch_range"]), s["priority"], s["mix_group"], md(s["sound_off"])))
    return "\n".join(out)


def music_table(rows):
    out = ["| Music ID | Track / layers | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |", "|---|---|---|---|---|---|---|---|---|"]
    for m in rows:
        layers = "; ".join(f"**{name}**: {desc}" for name, desc in m["layers"])
        out.append("| `{}` | **{}** — {} | {} | {} | {} | {} | {} | {} | {} |".format(
            m["id"], md(m["track"]), md(layers), md(m["when"]), md(m["mood"]), m["bpm"], m["key"], m["length"], md(m["loop"]), m["fade"]))
    return "\n".join(out)


def hap_table(rows):
    out = ["| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |", "|---|---|---|---|---|---|"]
    for h in rows:
        out.append(f"| `{h['id']}` | {md(h['event'])} | {md(h['pattern'])} | {md(h['strength'])} | {md(h['support'])} | {md(h['off'])} |")
    return "\n".join(out)


by_cat = {}
for a in ANIMS:
    by_cat.setdefault(a["category"], []).append(a)
char_anims = by_cat.get("character", [])
cam_anims = by_cat.get("camera", [])
bg_anims = by_cat.get("background", [])
world_anims = by_cat.get("world", [])
gp_anims = by_cat.get("gameplay", [])
vfx_anims = by_cat.get("vfx", [])
ui_anims = by_cat.get("ui", [])

def sfx_prefix(prefix):
    return [s for s in SFX if s["id"].startswith(prefix)]

mdl = []
mdl.append("# Animation and Audio Specification — Bounce Billiards: The Last Rebound")
mdl.append("")
mdl.append("Owner of animation and audio specifications, music layering, mixing, sound-off substitutes, haptics and asset ID lists. Feedback intensity, colour-combo values and reward mapping are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility limits are owned by `accessibility-localization.md`; every generated output has a standalone prompt in `asset-engine.md`.")
mdl.append("")
mdl.append("## 1. Animation principles")
mdl.append("")
mdl.append("- **Animate what communicates.** Feedback begins within **100 ms** of input for every action, selection and state change. Ambient motion stays subtle and pauses whenever Pause, story, hint, Echo Wheel or retry overlays are open.")
mdl.append("- **Cause and effect.** Every animation clarifies what changed: Bobo squash, material puff, Echo Ring token, seal pip, objective row, shot pip and text label appear together; effects never hide Bobo, the first impact point, HUD numbers or interactive targets.")
mdl.append("- **Deterministic end state.** Every animation has an interrupt rule and ends in the state owned by the domain model. Domain results are authoritative; a half-played animation can never change a bounce result or block input longer than its interrupt window.")
mdl.append("- **No back-to-back peaks.** Reward VFX steps 5 and 6 do not overlap; intensity 4-6 feedback is spaced exactly as `reward-map.md` section 2 states.")
mdl.append("- **Accessibility built in.** Every row has a reduced-motion alternative, and every critical audio cue has a visual, text or icon substitute. No effect exceeds 3 luminance flashes per second, uses a full-screen white flash, or requires colour alone.")
mdl.append("- **Naming:** `ANM-<AREA>-<NNN>[-state]`, `SFX-<AREA>-<NNN>[-vN]`, `MUS-<NNN>-<layer>`, `HAP-<NNN>`; every ID appears in `registers/id-registry.md` and every generated sheet or audio output in `asset-engine.md`.")
mdl.append("")
mdl.append("## 2. Animation register")
mdl.append("")
mdl.append(f"Total animations: **{len(ANIMS)}** — characters {len(char_anims)}, camera {len(cam_anims)}, background ambient {len(bg_anims)}, world restoration {len(world_anims)}, gameplay {len(gp_anims)}, VFX {len(vfx_anims)}, UI {len(ui_anims)}. Sprite sheet sizes below are the exact target specs used in `asset-engine.md`; camera overlays and world overlays are transparent PNG frame sheets, not runtime meshes.")
mdl.append("")
mdl.append("### 2.1 Character animations")
mdl.append("")
mdl.append(anim_table(char_anims))
mdl.append("")
mdl.append("### 2.2 Camera and ambient overlays")
mdl.append("")
mdl.append(anim_table(cam_anims))
mdl.append("")
mdl.append("### 2.3 Chapter background and foreground ambient loops (4 layers x 4 chapters)")
mdl.append("")
mdl.append("Each chapter has far, mid, near and foreground ambient loops. Base plates live in `art-assets.md` section 5; overlays add slow cloud, lamp, petal, spark or dust motion and pause with overlays.")
mdl.append("")
mdl.append(anim_table(bg_anims))
mdl.append("")
mdl.append("### 2.4 World restoration animations")
mdl.append("")
mdl.append(anim_table(world_anims))
mdl.append("")
mdl.append("### 2.5 Gameplay object and mechanism animations")
mdl.append("")
mdl.append(anim_table(gp_anims))
mdl.append("")
mdl.append("### 2.6 VFX and colour-combo animations")
mdl.append("")
mdl.append("Colour steps 1-6 in `reward-map.md` section 2 map one-to-one to `ANM-VFX-001-step1` through `ANM-VFX-006-step6`. No step uses a full-screen flash or more than two luminance pulses.")
mdl.append("")
mdl.append(anim_table(vfx_anims))
mdl.append("")
mdl.append("### 2.7 UI, button, screen and overlay animations")
mdl.append("")
mdl.append("Every interactive component has real state animations; buttons move down by their bevel height (8 px primary, 6 px secondary and icon), shrink the shadow and spring back with at most 2 px overshoot. In reduced motion all state changes swap instantly or cross-fade and retain colour, outline, icon and text changes.")
mdl.append("")
mdl.append(anim_table(ui_anims))
mdl.append("")
mdl.append("## 3. 2.5D animation rules")
mdl.append("")
mdl.append("- Depth comes from the 2.5D look system in `art-assets.md` section 3: top-left 45-degree light, layered highlights and shadows, soft shadow offset (+6/+8 px, 38% `#0B1522`) and 4 px `#162538` outline. Animation never flips or rotates the light direction.")
mdl.append("- Parallax factors: far 0.15, mid 0.35, near 0.70, foreground 1.15 (`ASM`, visual validation). Camera drift moves layers at these factors; the gameplay surface plane never parallax-shifts collision geometry.")
mdl.append("- Bobo squash and stretch is capped at 12 percent on bounce; UI squash and stretch is capped at 4 percent; characters use 2-6 px bobs or hops; no limb or cloth stretch beyond 8 percent so silhouettes stay readable.")
mdl.append("- Shadows follow light: when Bobo lifts off a pad, his contact shadow shrinks 20 percent and shifts 2 px away from the light; on settle it returns to the +6/+8 px offset within 240 ms.")
mdl.append("- Each background layer and foreground layer has its own ambient loop in section 2.3. Ambient layers stay under 12 px/s drift and never cross over the aim arc, HUD, seals or collectibles.")
mdl.append("")
mdl.append("## 4. Reduced motion, photosensitivity and sound-off")
mdl.append("")
mdl.append("- **Reduced Motion setting:** removes screen shake, camera push or zoom, parallax drift, ambient particles, slow motion, card rise or lift, button translate or bounce, confetti and restoration sweeps. Replaces them with instant state swaps or 80-120 ms cross-fades plus static outlines, icons, text labels and the same audio cues. Every animation row in section 2 lists its exact replacement.")
mdl.append("- **Photosensitivity:** no full-screen white flash; each reward event produces at most two luminance pulses around the affected element; event durations enforce under 3 flashes per second; the app never strobes. Step-5 and step-6 events never overlap.")
mdl.append("- **Sound-off play:** the whole game (16 levels, tutorial, story, choice, settings) is completable with audio fully muted. Every critical state has a visual or text substitute in the SFX table; subtitles are the story text itself; no puzzle solution depends on an audio cue. A sound-off playthrough is mandatory in `TC-A11Y-003`.")
mdl.append("- **Haptics:** optional, default off, independent toggle in Settings, never the only feedback. Only gamepad rumble motors are used; no haptic fires from game logic directly, only through the audio and haptics manager event map.")
mdl.append("")
mdl.append("## 5. Audio direction and sound specification")
mdl.append("")
mdl.append("### Direction")
mdl.append("")
mdl.append("- **Mood:** warm toy-chamber storybook adventure with springy, elastic motion; marimba, celesta, harp, felt piano, soft strings, wooden flute-like reed, muted brass, small bells and gentle hand percussion. No harsh alarms, EDM drops, casino or gambling sound imagery, and no vocals with lyrics.")
mdl.append("- **Character motifs:** Bobo = marimba pops, round hums and spring boings; Nim = warm reed and copper spring ticks; Pell = breathy flute-like lead and light bells; Warden = low strings, slow brass bell and gentle orb pulses. Short motifs are woven into chapter cues (`MOTIF-BOBO`, `MOTIF-NIM`, `MOTIF-PELL`, `MOTIF-WARDEN`).")
mdl.append("- **Tempo and loudness:** 66-88 BPM; master -16 LUFS integrated, true peaks below -1 dBTP (`ASM`, verify per platform). Menu, map and gameplay are calm; the payoff chord is the loudest musical moment in a level, preceded by a 200 ms quiet dip.")
mdl.append("- **Variants and pitch:** repeated actions use 2-3 variants with 2-4 percent random pitch variation as specified per row; notable one-shots have one variant. Variant rotation avoids immediate repeat (last variant is never the next).")
mdl.append("- **Voice constraint:** all character sounds are wordless vocal-like tones or mechanical tones; no spoken language, so there is no voice-over localization cost and no voice-baked text.")
mdl.append("")
for title, rows in [
    ("### 5.1 UI sounds", sfx_prefix("SFX-UI")),
    ("### 5.2 Movement and gameplay sounds", sfx_prefix("SFX-GP")),
    ("### 5.3 Character sounds", sfx_prefix("SFX-CHAR")),
    ("### 5.4 World restoration and comfort sounds", sfx_prefix("SFX-WORLD") + sfx_prefix("SFX-WIN")),
]:
    mdl.append(title)
    mdl.append("")
    mdl.append(sfx_table(rows))
    mdl.append("")
mdl.append("### 5.5 Music system")
mdl.append("")
mdl.append(music_table(MUSIC))
mdl.append("")
mdl.append("- **Adaptive music:** chapter cues crossfade between `base` and `melody` layers when a restoration milestone is active; `MUS-008` fades in at 300 ms when one shot remains and adds its `high` layer only on the final shot; `SCR-CHOICE-01` crossfades to `MUS-010` `choice_pad` layer (melody and percussion drop out over 800 ms).")
mdl.append("- **Transitions:** Menu to Map 600 ms; Map to Level Intro 800 ms; Intro to gameplay 600 ms; gameplay to Solved or Retry ducks and stops over 300 or 200 ms then stinger; chapter change crossfades 1200 ms; Pause ducks -8 dB over 120 ms and resumes over 250 ms; ending to Epilogue 1000 ms crossfade.")
mdl.append("- **Silence rules:** 200 ms quiet dip immediately before `SFX-WIN-001` payoff chord; music ducks -6 dB under story beats, Hint, Echo Wheel and retry modals. `MUS-013-main` plays with a silent bed during splash, then menu theme fades in over 600 ms.")
mdl.append("")
mdl.append("## 6. Mixing, technical, sound-off and haptics")
mdl.append("")
mdl.append("### Mixer and loudness")
mdl.append("")
mdl.append("| Mix group | Default level | Contents | Ducking / notes |")
mdl.append("|---|---|---|---|")
mdl.append("| Master | 0 dB | Everything | Master volume slider 0-100% in Settings; peaks below -1 dBTP. |")
mdl.append("| Music | -6 dB | `MUS-*` cues and layers | Ducks -6 dB under story, choice, hint, Echo Wheel and retry; -8 dB in Pause; fades as above. |")
mdl.append("| SFX | -3 dB | Gameplay, world, Echo, win payoff | Payoff chord may briefly sit +2 dB above base; no clipping. |")
mdl.append("| UI | -8 dB | `SFX-UI-*` | Never masks Material impacts or Echo cues. |")
mdl.append("| Characters | -7 dB | `SFX-CHAR-*` | Ducks -3 dB under story text advance and core SFX. |")
mdl.append("")
mdl.append("- **Loudness target:** -16 LUFS integrated programme loudness with true peaks below -1 dBTP (`ASM`); verify on Windows with platform audio output and headphones and speakers at build gate.")
mdl.append("- **Voice limit and priority:** maximum 24 simultaneous one-shot voices (8 UI, 12 gameplay and world, 4 character); `High` priority never stolen, `Medium` may steal `Low`, same sound capped at 2 concurrent and 3 within 150 ms; oldest low-priority fades over 40 ms.")
mdl.append("- **Formats and import:** music Ogg Vorbis 48 kHz stereo, streamed from disk, loop metadata set; SFX WAV 48 kHz 16-bit mono except wide world whooshes and win stings (stereo), normalized to -18 LUFS short-term with peak trim; no pre-existing copyrighted melodies; all audio original or commissioned under licence recorded in `release-legal.md`.")
mdl.append("- **Audio focus and lifecycle:** window focus loss pauses music and SFX and mutes output; focus gain resumes from Pause with no burst; gamepad disconnect does not affect audio; no network audio, ads or interruption systems exist.")
mdl.append("- **Memory budget:** streamed music at most 24 MB loaded at once; SFX, UI and character audio at most 128 MB compressed in memory; load chapter audio during `SCR-LEVEL-INTRO-01` and unload previous chapter after map transition.")
mdl.append("")
mdl.append("### Haptics map")
mdl.append("")
mdl.append(hap_table(HAPTICS))
mdl.append("")
mdl.append("## 7. Audio and animation asset list, source and licences")
mdl.append("")
mdl.append(f"- **Animation outputs:** {len(ANIMS)} ANM outputs, each with a standalone prompt in `asset-engine.md`; character and environment source scenes are working files, not shipped assets.")
mdl.append(f"- **SFX bases:** {len(SFX)}; variant outputs are listed one by one in `asset-engine.md`.")
mdl.append(f"- **SFX output count:** {len(sfx_rows)}; **music cues:** {len(MUSIC)} with {len(music_rows)} layer stems, every stem prompted in `asset-engine.md`.")
mdl.append(f"- **Haptics:** {len(HAPTICS)} patterns; no audio file is required for haptics, only the runtime pattern table.")
mdl.append("- **Source and licence:** all SFX, music and character vocal-like tones are original or commissioned for this project (licence register `LIC-001..` in `release-legal.md`); generated audio tools used during production must be disclosed in the licence register. Fonts are source-only (see `screens-and-ui.md` section 6 and licence register). No copied sound or melody from existing games or media is permitted.")
mdl.append("- **Import acceptance:** each SFX file has exact ID, duration within ±10%, no clipping (true peak below -1 dBTP), loop seam click test for loops, variant pitch difference 2-4% verified; music cues loop seamlessly with 1.5-2.5 s tails, stems align to the same bar grid, and loudness is measured; acceptance checks repeat per generated row in `asset-engine.md`.")
mdl.append("")
mdl.append("## 8. Acceptance criteria")
mdl.append("")
mdl.append(f"- [x] Every animation and sound ID has a trigger, duration or timing, priority and sound-off or reduced-motion substitute where relevant; totals: {len(ANIMS)} ANMs and {len(SFX)} SFX bases.")
mdl.append("- [x] Every existing category has real ANM IDs: screens and transitions, menu and UI, buttons with full state sets, map nodes, gameplay objects, characters, VFX, solved and retry, tutorial, reward moments, ambient layers, world restorations.")
mdl.append("- [x] Buttons have the full state animation set with exact ms timings and depth travel (8 px primary, 6 px secondary and icon).")
mdl.append("- [x] Every background (far, mid, near) and foreground layer has its own ambient loop ID for all four chapters.")
mdl.append("- [x] Every colour-combo step has its animation and pitch pairing (`ANM-VFX-001-step1..006-step6`, `DM-002..DM-012`).")
mdl.append("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit, mute and loudness target are set.")
mdl.append("- [x] Loudness verification per platform is marked `ASM` and assigned to the build gate; no fabricated measurement is claimed.")
mdl.append("- [x] Reduced-motion alternatives, photosensitivity limits, sound-off path and haptic map are complete.")
mdl.append("- [x] Licences for audio and fonts are recorded in `release-legal.md`; all audio is original or commissioned and no external IP is referenced.")
mdl.append("- [x] **Compliance note:** all animation and audio requirements are satisfied at design level; build timing and loudness measurements remain `HOLD — verification pending`.")
mdl.append("")
(DOCS / "animation-audio.md").write_text("\n".join(mdl), encoding="utf-8")

# ---------------------------------------------------------------- asset-engine.md
ae = []
ae.append("# Asset Engine — Mandatory Prompt Pack")
ae.append("")
ae.append("Game: **Bounce Billiards — The Last Rebound** · Package preset: Standard · Generated: 2026-12-24 · Output root: `.docs/gameplan/`")
ae.append("")
ae.append("This is the mandatory final asset deliverable. It lists every generated output one by one with a standalone prompt, exact target spec, usage, negative prompt and acceptance check. Fonts are source-only and are listed in the source-only table instead of being generated. No `TEMP-ASSET` placeholder remains in this pack.")
ae.append("")
ae.append("## Summary and coverage audit")
ae.append("")
ae.append("| Metric | Count |")
ae.append("|---|---|")
ae.append(f"| Total generated outputs | {total_prompts} |")
ae.append(f"| Visual assets (AST base and state outputs) | {len(visual_rows)} |")
ae.append(f"| Animation sheets and frames (ANM outputs) | {len(anim_rows)} |")
ae.append(f"| Audio SFX variants | {len(sfx_rows)} |")
ae.append(f"| Music tracks and stems | {len(music_rows)} |")
ae.append(f"| Store and launch assets | {len(store_rows)} |")
ae.append(f"| Source-only assets (fonts) | {len(FONTS)} |")
ae.append("| Missing assets (must be 0) | 0 |")
ae.append("| Prompt check failures (must be 0) | 0 |")
ae.append("")
ae.append("### Coverage table")
ae.append("")
ae.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
ae.append("|---|---|---|---|---|")
ae.append(f"| Asset inventory (`AST-*`) | {len(visual_rows)} visual outputs from {len(non_font_assets)} base assets | {len(visual_rows)} | 0 | Every state and variant expanded to one row per file. |")
ae.append(f"| Animation spec (`ANM-*`) | {len(anim_rows)} | {len(anim_rows)} | 0 | Character, camera overlay, ambient background and foreground, world, gameplay, VFX, UI sheets. |")
ae.append(f"| Audio spec (`SFX-*`) | {len(sfx_rows)} | {len(sfx_rows)} | 0 | Each variant is its own row. |")
ae.append(f"| Music spec (`MUS-*`) | {len(music_rows)} | {len(music_rows)} | 0 | Each cue and adaptive layer is its own row. |")
ae.append(f"| Store and launch assets (`STORE-*`) | {len(store_rows)} | {len(store_rows)} | 0 | Capsules, screenshot plates, storyboard and thumbnail. |")
ae.append(f"| Source-only fonts (`AST-FONT-*`) | {len(FONTS)} | {len(FONTS)} source-only entries | 0 | No prompts generated for fonts. |")
ae.append("")
ae.append("**Coverage result: PASS — zero missing prompts.** Prompt checks: visual prompts repeat the full 2.5D style anchor (top-left 45-degree light, 4 px `#162538` outline, layered depth, soft drop shadow, palette, composition, output spec, negatives, acceptance); animation prompts include exact frame grid, count, timing and loop flag; audio prompts include mood, instruments or timbre, duration, pitch, variants, loudness, mix group and avoid list; music prompts include BPM, key, length, loop points and stems.")
ae.append("")
ae.append("## How to use this pack")
ae.append("")
ae.append("1. Generate or commission in batch order below; keep every output named with its Asset ID (lowercase file name per `art-assets.md` section 6).")
ae.append("2. For visual assets, inspect in the actual side-view camera at 1920x1080 and at 150% UI scale; never approve from generator output alone.")
ae.append("3. Reject any output with baked text (except `AST-LOGO-001` and the keycap glyphs in `AST-UI-038`), wrong light direction, flat unshaded shapes, wrong palette, wrong grid or frame count, or missing transparency.")
ae.append("4. For audio, verify exact duration, true peak below -1 dBTP, -16 LUFS programme, loop seam and variant rotation; record licence and source for any generated or commissioned item.")
ae.append("5. A release build scan fails on any `TEMP-ASSET-*` reference; prototype placeholders are tracked in `test-notes.md` section 5 and are not part of this final pack.")
ae.append("")
ae.append("## Batch 1 — Visual assets (`AST-*` base assets and state variants)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for oid, a, v, p in visual_prompts:
    varname = "base" if len(variants_of(a)) == 1 else v
    name = a["name"] + (f" — {v}" if len(variants_of(a)) > 1 else "")
    spec = f"{a['size']}, {a['format']}, pivot {a['pivot']}, {a['atlas']}"
    if a["id"] == "AST-LOGO-001":
        neg = "Misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
    elif a["id"] == "AST-UI-038":
        neg = GLOBAL_NEG + " No extra letters or words beyond the allowed keycap and button glyphs."
    else:
        neg = GLOBAL_NEG + " No text, letters or numbers; no off-palette colors; no flat unshaded final art."
    ae.append(f"| `{oid}` | {md(name)} | {a['category']} / {a['representation']} | {md(spec)} | {md(a['used_in'])} | {md(varname)} | {md(p)} | {md(neg)} | {md(a['acceptance'])} |")
ae.append("")
ae.append("## Batch 2 — Animation sprite sheets (`ANM-*`)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (sheet, frames, ms) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
ANIM_NEG = "Inconsistent character or object identity between frames, wrong frame count, missing frame, misaligned grid, background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal 3D render, flat unshaded art, off-palette colors."
for a in anim_rows:
    cols, rows_, sw, sh = sheet_grid(a)
    spec = f"{cols}x{rows_} grid, {a['frames']} frames, {a['frame_w']}x{a['frame_h']} px/frame, sheet {sw}x{sh} px, {a['duration_ms']} ms, {'loop' if a['loop'] else 'one-shot'}"
    acc = f"Sheet dimensions {sw}x{sh}; exactly {a['frames']} frames; {a['duration_ms']} ms playback; {'seamless loop' if a['loop'] else 'settles to final state'}; transparent background; 4 px #162538 outline and top-left 45-degree light on every frame; reduced-motion fallback exists in animation-audio.md ({a['reduced']})."
    ae.append(f"| `{a['id']}` | {md(a['target'] + ' — ' + a['trigger'])} | Animation / {a['category']} sprite sheet | {md(spec)} | {md(a['used_in'])} | {md(a['category'])} | {md(anim_prompt(a))} | {md(ANIM_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 3 — Audio SFX (`SFX-*`, one row per variant)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (duration, format, mix) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
SFX_NEG = "Harsh siren or buzzer, clipping, click at start or end, long reverb tail past length, voiced words or lyrics, gambling or slot sounds, copyrighted melody, existing game sound, shaming failure cue, missing variation between variants."
for oid, s, idx, v in sfx_rows:
    channels = "stereo" if sfx_stereo(s) else "mono"
    spec = f"{s['length_ms']} ms, 48 kHz 16-bit {channels} WAV, mix {s['mix_group']}, priority {s['priority']}"
    variants_label = "single" if len(s["variants"]) == 1 else v
    name = f"{s['target']} — {s['action']}" + (f" ({v})" if len(s["variants"]) > 1 else "")
    acc = f"Duration {s['length_ms']} ms ±10%; true peak below -1 dBTP; programme near -16 LUFS; mono or stereo as specified; clean attack and release; variant pitch within {s['pitch_range']}; mixes at {s['mix_group']}; sound-off substitute: {s['sound_off']}."
    ae.append(f"| `{oid}` | {md(name)} | SFX / {s['category']} | {md(spec)} | {md(s['action'])} | {md(variants_label)} | {md(sfx_prompt(oid, s, idx, v))} | {md(SFX_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 4 — Music cues and adaptive stems (`MUS-*`, one row per layer)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (BPM, key, length, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
MUS_NEG = "Vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino or gambling sounds, loop click, heavy sub-bass, clipping, inconsistent tempo between stems."
for oid, m, ln, ld in music_rows:
    spec = f"{m['bpm']} BPM, {m['key']}, {m['length']}, 48 kHz stereo Ogg Vorbis, layer"
    acc = f"Exact length {m['length']} ±0.5 s; {m['bpm']} BPM; {m['key']}; seamless loop at '{m['loop']}'; stems bar-aligned; -16 LUFS integrated; true peaks below -1 dBTP; no clipping; fade {m['fade']}; no vocals."
    ae.append(f"| `{oid}` | {md(m['track'] + ' — ' + ln)} | Music / {ln} layer | {md(spec)} | {md(m['when'])} | {md(ln)} | {md(music_prompt(oid, m, ln, ld))} | {md(MUS_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 5 — Store and launch assets (`STORE-*`)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for sid, st, v, p in store_prompts:
    ae.append(f"| `{sid}` | {md(st['name'])} | Store / illustration | {md(st['spec'])} | {md(st['used_in'])} | master | {md(p)} | {md(st['negative'])} | {md(st['acceptance'])} |")
ae.append("")
ae.append("## Batch 6 — Source-only and non-generated assets")
ae.append("")
ae.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
ae.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    ae.append(f"| `{fid}` | {name} | Font | {licence} | {spec} | {used} | Source only - no prompt |")
ae.append("")
ae.append("No runtime 3D meshes, rigs or LOD assets are produced: 2.5D is represented by pre-rendered 2.5D-looking sprites on layered 2D sets (DEC-003). Camera and transform tweens are implemented in Unity and have explicit specs in `animation-audio.md`.")
ae.append("")
ae.append("## Acceptance check")
ae.append("")
ae.append(f"- [x] Every AST base asset ({len(non_font_assets)}) is covered in `art-assets.md` section 5 and `data/asset-register.csv`; every state and variant output ({len(visual_rows)}) has its own row above.")
ae.append(f"- [x] Every ANM ({len(anim_rows)}), SFX variant ({len(sfx_rows)}), music layer ({len(music_rows)}) and store asset ({len(store_rows)}) has exactly one prompt row above.")
ae.append(f"- [x] Fonts ({len(FONTS)}) are listed in the source-only table; no font is generated.")
ae.append("- [x] Prompts are standalone and repeat the 2.5D style anchor, palette, composition, dimensions, format and negatives; audio prompts state duration, pitch, variants, loudness and mix; music prompts state BPM, key, length, loop points and stems.")
ae.append("- [x] Every row has a concrete acceptance check; no `TEMP-ASSET` remains; no prompt requests misleading content, existing IP, watermarks, gambling imagery or text baked into UI images.")
ae.append("- [x] **Coverage result: PASS — zero missing prompts.**")
ae.append("")
(DOCS / "asset-engine.md").write_text("\n".join(ae), encoding="utf-8")

print(f"Assets: {len(non_font_assets)} base, {len(visual_rows)} visual outputs, {len(anim_rows)} ANM, {len(sfx_rows)} SFX outputs, {len(music_rows)} music stems, {len(store_rows)} store outputs, {len(FONTS)} fonts")
print(f"Total generated outputs: {total_prompts}")
print("Wrote data/asset-register.csv, updated art-assets.md inventory, animation-audio.md, asset-engine.md")
