"""Base visual, font and store asset specifications for Bounce Billiards — The Last Rebound."""

UI_IMPORT = "Sprite (2D and UI), PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
BG_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps on, sRGB on, max size 2048 (source 2560x1440)"
GP_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
VFX_IMPORT = "Sprite sheet, PPU 100, Bilinear, BC7, mipmaps off, sRGB on, alpha on, max size 1024"
STORE_IMPORT = "N/A (store upload asset, sRGB PNG, no Unity import)"

ORIGINAL = "Original - project-owned"
GLOBAL_PAL = "warm cream #F6EBD8, deep navy #102033, teal #0F766E, coral #D65A3A, sun gold #FFD36A, ink #162538"
CHAPTER_NAMES = {"C1": "Kinetic Station", "C2": "Driftfall Canyon", "C3": "The Switchyard", "C4": "The First Table"}


def AST(id, name, category, purpose, representation, format, size, pivot, import_settings, variants,
        licence, source, acceptance, used_in, desc, palette, composition, atlas="Standalone texture",
        negative="No text, lettering, watermark, signature, existing IP characters, duplicate objects, off-palette colors, blur or JPEG artifacts."):
    return {
        "id": id, "name": name, "category": category, "purpose": purpose, "representation": representation,
        "format": format, "size": size, "pivot": pivot, "import_settings": import_settings,
        "variants": variants, "licence": licence, "source": source, "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition,
        "atlas": atlas, "negative": negative,
    }


ASSETS = []

# ------------------------------------------------------------------ brand
ASSETS += [
    AST("AST-LOGO-001", "Bounce Billiards logo and wordmark", "Brand", "Splash, main menu, store header and credits logo.", "ui", "PNG with alpha", "1280x420 px", "center", UI_IMPORT,
        ["main"], ORIGINAL, "AST logo", "Emblem reads clearly at 640x210 and 320x105; exact spelling 'BOUNCE BILLIARDS' and subtitle 'The Last Rebound'; transparent corners; top-left 45-degree light.",
        "SCR-SPLASH-01, SCR-MENU-01, STORE-001..005",
        "A round living-comet emblem with a glowing gold core and curved rebound arc, beside the exact wordmark 'BOUNCE BILLIARDS' in chunky cream storybook lettering and subtitle 'The Last Rebound' in smaller cream type; enamel-toy finish and soft shadow.",
        GLOBAL_PAL, "Horizontal lockup, round comet emblem left occupying 30% width, wordmark and subtitle centered-right, 28 px clear margin; text allowed only for this logo."),
    AST("AST-ICON-001", "App icon master", "Brand", "Launcher, shortcut and store icon.", "sprite", "PNG", "512x512 px", "center", UI_IMPORT,
        ["master"], ORIGINAL, "AST icon", "Readable at 64x64 and 256x256: comet ball, curved rebound arrow and elastic ring silhouette identifiable; no text; 48 px rounded-square safe area.",
        "Store/launcher, STORE-001..005",
        "A rounded-square app icon showing Bobo, a glossy round living comet with two bright eyes and a short ribbon tail, rebounding off a curved coral elastic rail; a gold trajectory arc loops behind him against deep navy and teal.",
        "deep navy #102033, teal #0F766E, mint #5FD1B4, coral #D65A3A, gold #FFD36A, cream #F6EBD8", "Centered emblem within 76% safe circle; strong silhouette; no text."),
    AST("AST-SPLASH-001", "Splash key art", "Brand", "Boot splash background behind logo.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
        ["master"], ORIGINAL, "AST splash", "Logo remains readable over centre; no text baked in; full-bleed 16:9 with safe crop for 21:9.",
        "SCR-SPLASH-01",
        "Bobo the living comet bounces between two curved floating-island rails above a sea of soft dawn clouds; giant elastic rings and a distant golden billiard-like energy table frame the horizon; warm top-left light, calm and wondrous.",
        GLOBAL_PAL + ", dawn rose #F19A7B, sky #8ED8F8", "Side-view wide vista, Bobo at lower-centre-left with a gold arc leading to the right, open sky upper-centre for logo overlay; full bleed."),
]

# ------------------------------------------------------------------ backgrounds
BG_DESCS = {
    "C1": {
        "FAR": ("Kinetic Station far background plate: warm twilight teal sky, distant floating workshop towers in soft haze, three cream cloud bands and a faint glowing energy line across the horizon.",
                "teal #1A4A57 to cream #F6EBD8, haze #A8B8BF, brass accent #D9A23B, cloud #FFF3DF"),
        "MID": ("Kinetic Station mid background plate: layered brass-and-teal workshop terraces, curved elastic arches, hanging lamps with amber glass, a calm dormant energy station with tall round windows.",
                "teal #0F766E, slate #25445A, cream #F6EBD8, brass #C98B3C, amber #FFD36A"),
        "NEAR": ("Kinetic Station playable-architecture plate: hand-worn teal-and-cream station terraces, rubber bumpers, riveted launch rails, warm lamp niches and clean ledges for characters; background only, no characters, seals or interactive objects.",
                "teal #0F766E, cream #F6EBD8, rubber #D65A3A, brass #C98B3C, navy #102033"),
        "FG": ("Kinetic Station foreground overlay: blurred elastic cables and drifting golden dust motes framing the upper corners; transparent centre and clean HUD-safe edges.",
                "teal #155E63, gold #FFD36A, cream #F6EBD8, deep edge #102033, alpha 70% edges"),
    },
    "C2": {
        "FAR": ("Driftfall Canyon far background plate: luminous turquoise sky, floating coral-stone islands drifting in a wide canyon, soft waterfall ribbons of light and puffy cream cloud streams.",
                "turquoise #2C9DA6 to cream #F6EBD8, coral #E9896A, cloud #FFF3DF, leaf #5FA777"),
        "MID": ("Driftfall Canyon mid background plate: giant elastic vine bridges, rounded canyon arches, sleeping moss-backed creature silhouettes, floating garden plots and warm sunbeams.",
                "turquoise #2C9DA6, moss #5B9A6B, coral #D97A5E, sand #E8C990, leaf #5FA777"),
        "NEAR": ("Driftfall Canyon playable-architecture plate: coral-sand ledges wrapped in soft elastic vines, rounded stone pillars, mossy launch pads and wide canyon gaps; background only, no characters, seals or interactive objects.",
                "coral #D97A5E, sand #E8C990, moss #5B9A6B, sky #8ED8F8, navy #102033"),
        "FG": ("Driftfall Canyon foreground overlay: blurred leaf sprigs and drifting cream petals at the lower corners; transparent centre and clean HUD-safe edges.",
                "leaf #5FA777, coral #E9896A, cream #F6EBD8, alpha 68% edges, deep edge #102033"),
    },
    "C3": {
        "FAR": ("The Switchyard far background plate: deep indigo vault with colossal circular billiard-like rails fading into soft shadow, thin mint energy lines and calm drifting dust haze.",
                "indigo #182846 to slate #2D3F60, faint brass #8C6F45, mint glow #5FD1B4 at 22%"),
        "MID": ("The Switchyard mid background plate: interlocking copper loop rails, great governor rings, dial posts with soft mint indicators, glass conduits and warm copper highlights.",
                "indigo #22345A, copper #C87445, mint #5FD1B4, gold #FFD36A, slate #3B4D6E"),
        "NEAR": ("The Switchyard playable-architecture plate: riveted copper-and-indigo platforms, curved elastic membranes, calibration posts, glass-tube lamps and clean ledges for play; background only, no characters, seals or interactive objects.",
                "copper #C87445, indigo #22345A, mint #5FD1B4, cream #F6EBD8, ink #162538"),
        "FG": ("The Switchyard foreground overlay: blurred copper rail arcs and slow mint sparks framing left and right edges; transparent centre, subdued mood.",
                "copper #9E5A35, mint #5FD1B4, indigo #141F38, alpha 65% edges"),
    },
    "C4": {
        "FAR": ("The First Table far background plate: pre-dawn ocean of clouds in soft lavender and rose, a pale gold horizon, four floating island silhouettes in a gentle arc and a few morning stars.",
                "pre-dawn #3A4B7A to rose #F19A7B, cream #F6EBD8, gold #FFD36A, indigo #102033"),
        "MID": ("The First Table mid background plate: the colossal First Table, an open circular elastic billiard table in the sky with golden rebound rings, ivory memory threads and thin cloud ribbons.",
                "gold #E8B54A, bright gold #FFD36A, ivory #FFF3DF, rose #F19A7B, teal #0F766E"),
        "NEAR": ("The First Table playable-architecture plate: observatory terrace of cream stone and brass, curved membrane rails, dawn braziers, floating ivory petals and an open view of the First Table; background only, no characters, seals or interactive objects.",
                "cream #F6EBD8, brass #C98B3C, coral #D65A3A, gold #FFD36A, slate #31485C"),
        "FG": ("The First Table foreground overlay: blurred ivory petals and thin golden arc ribbons at the corners; transparent centre and clean HUD-safe edges.",
                "ivory #FFF3DF, gold #FFD36A, rose #F19A7B, alpha 60% edges"),
    },
}
for c, layers in BG_DESCS.items():
    for layer, (desc, pal) in layers.items():
        is_fg = layer == "FG"
        fmt = "PNG with alpha (transparent centre)" if is_fg else "PNG (full bleed)"
        purpose = f"Chapter {c[-1]} ({CHAPTER_NAMES[c]}) {layer} environment layer."
        if is_fg:
            acceptance = "Full-bleed 2560x1440, transparent centre, foreground covers under 10% of screen edges, no opaque central occlusion; 4 px ink outline and 45-degree top-left light on silhouettes; no text."
        else:
            acceptance = "Full-bleed 2560x1440; horizon at 58-62% height; readable 16:9 and 21:9 safe crop; architecture follows top-left 45-degree light, 4 px ink outline, 2-3 stop gradients; no characters, seals, UI or text."
        ASSETS.append(AST(f"AST-BG-{c}-{layer}", f"{CHAPTER_NAMES[c]} {layer} layer", "Background", purpose,
                          "background", fmt, "2560x1440 px", "center", BG_IMPORT, ["base"], ORIGINAL,
                          "AST background art", acceptance, f"CHAP-{c[-1]}, SCR-MAP-01, SCR-GAME-01",
                          desc, pal, f"Orthographic side-view 16:9 full-bleed plate; clear play band at lower third for Bobo and surfaces; {layer} depth in four-layer stack; no text, UI or characters."))

# ------------------------------------------------------------------ maps
MAP_DESC = {
    "000": ("Rebound Archipelago world map: a warm storybook chart of four floating regions linked by a golden bouncing trajectory, tiny landmark icons for Kinetic Station, Driftfall Canyon, The Switchyard and The First Table, soft cloud sea below.",
            "deep navy #102033, teal #0F766E, coral #D65A3A, gold #FFD36A, cream #F6EBD8"),
    "001": ("Kinetic Station chapter map: cutaway of a cozy brass-and-teal energy station on a floating island, four medallion stops along a curved launch rail, warm lamps waiting to be restored.",
            "teal #0F766E, cream #F6EBD8, coral #D65A3A, brass #C98B3C, gold #FFD36A"),
    "002": ("Driftfall Canyon chapter map: wide turquoise canyon with floating coral islands, elastic vine bridges and four medallion stops along a gold arc; a sleeping giant shape in the distance.",
            "turquoise #2C9DA6, coral #D97A5E, sand #E8C990, leaf #5FA777, gold #FFD36A"),
    "003": ("The Switchyard chapter map: cutaway of a grand indigo-and-copper engine hall with looping rails, a great governor ring and four medallion stops along a mint path.",
            "indigo #22345A, copper #C87445, mint #5FD1B4, gold #FFD36A, cream #F6EBD8"),
    "004": ("The First Table chapter map: dawn observatory above a cloud sea with the colossal circular First Table, golden rebound rings and four medallion stops along a rising arc.",
            "pre-dawn #3A4B7A, rose #F19A7B, gold #FFD36A, cream #F6EBD8, teal #0F766E"),
}
for k, (desc, pal) in MAP_DESC.items():
    if k == "000":
        name, purpose, size, used = "Rebound Archipelago world map", "SCR-MAP-01 chapter-select world map backdrop.", "1920x1080 px", "SCR-MAP-01"
    else:
        name, purpose, size, used = f"Chapter {int(k)} map backdrop", f"Illustrated chapter-select backdrop for CHAP-0{k}.", "1920x1080 px", f"SCR-MAP-01, CHAP-0{k}"
    ASSETS.append(AST(f"AST-MAP-{k}", name, "Map", purpose, "background", "PNG", size, "center", BG_IMPORT,
                      ["base"], ORIGINAL, "AST map art",
                      "Four medallion node positions align along the golden rail with 96 px medallions and clear label space; no baked UI text or numbers; top-left 45-degree light; 4 px ink outlines on architecture.",
                      used, desc, pal, "Side-on scenic overview with medallion stops left-to-right along a clearly readable gold path; clear space above each node for UI; no baked UI, text or characters."))

# ------------------------------------------------------------------ world restorations
WORLD_DESC = [
    ("AST-WORLD-001", "RESTORE-01 station lamps warm", "Warm station lamp overlay after LVL-01-02.", "Kinetic station lamp overlay", "A row of six warm amber station lamps along a brass rail, glowing softly with tiny gold motes.", "amber #FFD36A, brass #C98B3C, teal #0F766E", "RESTORE-01"),
    ("AST-WORLD-002", "RESTORE-02 heart lamp and launch rail", "Heart lamp lit, launch rail glowing and station beacon awake after LVL-01-04.", "Kinetic station heart overlay", "A large round station heart lamp glowing gold at the centre of a teal chamber, curved launch rail lit coral and a small beacon shining above.", "gold #FFD36A, coral #D65A3A, teal #0F766E, cream #F6EBD8", "RESTORE-02"),
    ("AST-WORLD-003", "RESTORE-03 canyon bridge blooms", "Elastic vine bridge flowering across the canyon after LVL-02-02.", "Driftfall bridge overlay", "A living bridge of braided mint vines and coral blossoms spanning a canyon gap, glowing softly with bounce-motes.", "mint #5FD1B4, coral #E9896A, leaf #5FA777, sand #E8C990", "RESTORE-03"),
    ("AST-WORLD-004", "RESTORE-04 sleeping grove wakes", "Floating garden platforms bob and warm lanterns light after LVL-02-04.", "Driftfall grove overlay", "Rounded floating garden platforms bobbing at different heights with warm lanterns, tall soft leaves and drifting petals.", "leaf #5FA777, coral #E9896A, amber #FFD36A, sky #8ED8F8", "RESTORE-04"),
    ("AST-WORLD-005", "RESTORE-05 switchyard rails align", "Copper loop rails settle into line and mint indicators glow after LVL-03-02.", "Switchyard rails overlay", "Two large copper loop rails aligned into perfect arcs with small mint indicator lights and soft glass reflections.", "copper #C87445, mint #5FD1B4, indigo #22345A, gold #FFD36A", "RESTORE-05"),
    ("AST-WORLD-006", "RESTORE-06 governor ring lit", "Great governor ring turns with a bounded mint-gold pulse after LVL-03-04.", "Switchyard governor overlay", "A huge brass-and-copper governor ring with evenly spaced mint and gold lights, a thin circular pulse path and small tick marks around its rim.", "gold #FFD36A, mint #5FD1B4, copper #C87445, indigo #22345A", "RESTORE-06"),
    ("AST-WORLD-007", "RESTORE-07 First Table outer rings bloom", "Colossal outer rings bloom from pale gold to bright gold after LVL-04-02.", "First Table rings overlay", "Colossal concentric elastic rings above the clouds blooming in warm gold and rose, with drifting ivory petals catching the dawn light.", "gold #FFD36A, rose #F19A7B, ivory #FFF3DF, cream #F6EBD8", "RESTORE-07"),
    ("AST-WORLD-008", "RESTORE-08 islands gather and full dawn", "Four island silhouettes gather around the First Table at full dawn after LVL-04-04.", "First Table dawn overlay", "Four floating islands gathered in a gentle ring around the glowing First Table, full rose-gold dawn sky, soft cloud ribbons and ivory petals drifting upward.", "rose #F19A7B, gold #FFD36A, cream #F6EBD8, lavender #7B6FA8", "RESTORE-08"),
]
for id, name, purpose, short, desc, pal, restore in WORLD_DESC:
    ASSETS.append(AST(id, name, "Restoration", purpose, "rendered_sprite", "PNG with alpha", "2560x1440 px", "center", BG_IMPORT,
                      ["restored-overlay"], ORIGINAL, "AST restoration art",
                      "Overlay aligns to the matching chapter plate at 2560x1440; transparent outside changed area; light direction top-left; no text or characters; before/after swap readable at 1080p.",
                      "SCR-MAP-01, SCR-GAME-01", desc, pal, "Full-frame transparent overlay registered to the same camera and horizon as the matching AST-BG chapter layer; only changed landmark and sky elements visible."))

# ------------------------------------------------------------------ endings
EPI_DESC = [
    ("AST-EPI-001", "Ending 1 — The Open Pulse", "Every island glowing bright as the Pulse floods back at full strength; Bobo, Nim, Pell and the Warden stand together before the First Table; joyful, bright, slightly windswept.",
     "rose #F19A7B, gold #FFD36A, sky #8ED8F8, teal #0F766E, cream #F6EBD8"),
    ("AST-EPI-002", "Ending 2 — The Bounded Pulse", "Every island connected by an even rolling golden rhythm; Bobo sets a small governor ring while Nim, Pell and the Warden watch; calm, warm, steady dawn.",
     "gold #FFD36A, cream #F6EBD8, teal #0F766E, coral #D65A3A, dawn rose #F19A7B"),
]
for id, name, desc, pal in EPI_DESC:
    ASSETS.append(AST(id, name, "Epilogue", f"Final illustration for {name}.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
                      ["master"], ORIGINAL, "AST epilogue art",
                      "Readable at 1920x1080; lower-left clear for a two-line text panel; no baked text; both endings share warm dawn palette and equal visual dignity; no best-ending ranking.",
                      "SCR-EPILOGUE-01, SCR-ECHO-LOG-01", desc, pal, "Wide cinematic side-view tableau, horizon upper third, main figures mid-frame, open lower-left for epilogue text panel; top-left 45-degree light."))

# ------------------------------------------------------------------ characters and portraits
CHAR_DESC = {
    "001": ("Bobo", "A small living comet the size of a beach ball: round glossy deep-teal shell with a warm glowing gold core, two bright cream eyes, mint-green freckles, a short ribbon tail with three glowing beads and a faint golden orbit ring.",
            "deep teal #1D5A63, mint #5FD1B4, gold #FFD36A, coral #D65A3A, cream #F6EBD8, ink #162538"),
    "002": ("Nim", "A spring-tailed tinkerer, 1.4 m tall, warm brown skin, dark cropped hair, oversized brass goggles pushed up, ochre utility jumpsuit, teal scarf, copper coil tail and a tool satchel of spare elastic bands; kind and practical.",
            "ochre #D9A23B, teal #0F766E, copper #C87445, warm skin #C98E6A, cream #F6EBD8, ink #162538"),
    "003": ("Pell", "A small round Springling child, 0.9 m tall, elastic mint-green body, long ribbon-like ears with coral tips, sky-blue patched jumper, tiny coral satchel and a bright smile.",
            "mint #5FD1B4, coral #D65A3A, sky #8ED8F8, cream #F6EBD8, ink #162538"),
    "004": ("The Pulse Warden", "A tall gentle guardian, 2.6 m, cream-and-brass crescent head with soft gold eyes, a glass orb chest holding a slow golden pulse, vine-like copper cables draped like a cloak and moss at one shoulder.",
            "cream #F6EBD8, brass #C98B3C, gold #FFD36A, copper #C87445, moss #5FA777, ink #162538"),
}
for k, (name, desc, pal) in CHAR_DESC.items():
    ASSETS.append(AST(f"AST-CHAR-{k}", f"{name} character render sheet", "Character", f"Master 2.5D character sprite sheet for {name}; all animation frames derive from this identity.", "rendered_sprite", "PNG with alpha", "1024x1024 px", "bottom-centre", GP_IMPORT,
                      ["base-pose"], ORIGINAL, "AST character art",
                      f"{name} identity matches all ANM-CH-{k} rows (silhouette, palette, props); 4 px ink outline, top-left highlight, soft contact shadow; transparent corners; no text; readable at 150 px height.",
                      f"SCR-GAME-01, SCR-STORY-01, ANM-CH-{k}-*",
                      f"Full-body three-quarter side-view character render of {desc} Neutral standing pose, facing slightly right, centered with 48 px clear margin.", pal,
                      "Single character centered, full body visible, feet at bottom-centre pivot, three-quarter side view facing right, transparent background; 4 px ink outline; soft contact shadow."))
    ASSETS.append(AST(f"AST-PORTRAIT-{k}", f"{name} story portrait", "Portrait", f"Story overlay and Echo Log portrait for {name}.", "portrait", "PNG with alpha", "600x720 px", "bottom-centre", UI_IMPORT,
                      ["neutral"], ORIGINAL, "AST portrait art",
                      f"{name} matches AST-CHAR-{k}; head and shoulders readable inside 300x360 display; transparent background; 4 px ink outline; no text; 45-degree top-left light.",
                      "SCR-STORY-01, SCR-ECHO-LOG-01",
                      f"Head-and-shoulders story portrait of {desc} with a gentle approachable expression, three-quarter view, warm rim light.", pal,
                      "Upper-body portrait centered, shoulders cropped at bottom edge, eyes on upper third, transparent background."))

# ------------------------------------------------------------------ gameplay objects
GP_LIST = [
    ("AST-GP-001", "Rubber surface segment", "Rubber surface", "Coral rubber bounce surface used for stretches, curved walls and round bumpers.",
     ["straight", "curve", "bumper"], "512x256 px", "center pivot at contact face",
     "Coral-red rubber tile with rounded corners and a raised double-chevron pattern in cream, glossy top-left highlight, bevel 8 px, ink outline; transparent background; no text. Curve variant wraps 90 degrees; bumper variant is a round 256 px cap with the same chevrons.",
     "SCR-GAME-01, OBJ-002, LVL-01-01", "A cheerful coral rubber rail segment with raised double-chevron markings, soft rounded edges and a glossy toy-like finish.", "coral #D65A3A, highlight #FF9C7A, cream #F6EBD8, ink #162538"),
    ("AST-GP-002", "Stone surface segment", "Stone surface", "Slate stone bounce surface used for tougher walls, bumpers and cracked targets.",
     ["straight", "curve", "bumper"], "512x256 px", "center pivot at contact face",
     "Blue-grey stone tile with bevelled hexagonal inlay in cream, matte grain, chipped edges, 4 px ink outline; transparent background; no text. Curve variant wraps 90 degrees; bumper variant is a round 256 px stone cap with a hexagon inlay.",
     "SCR-GAME-01, OBJ-003, LVL-01-02", "A solid slate-blue stone rail segment with a cream hexagon inlay, softly worn corners and matte stone grain.", "slate #7C8794, light #C7D2DC, cream #F6EBD8, ink #162538"),
    ("AST-GP-003", "Ice surface segment", "Ice surface", "Pale sky-blue ice surface with diamond pattern for sliding bounces and curved guide walls.",
     ["straight", "curve", "bumper"], "512x256 px", "center pivot at contact face",
     "Translucent pale sky-blue ice tile with a cream diamond lattice and bright specular streak, rounded icy edges, 4 px ink outline; transparent background; no text. Curve variant wraps 90 degrees; bumper variant is a round 256 px ice cap.",
     "SCR-GAME-01, OBJ-004, LVL-01-03", "A glossy pale-blue ice rail segment with a cream diamond lattice pattern and a soft internal frost glow.", "sky #8ED8F8, ice #C9F0FF, cream #F6EBD8, ink #162538"),
    ("AST-GP-004", "Membrane surface segment", "Membrane surface", "Elastic mint membrane surface with wave pattern that adds a small bounce boost.",
     ["straight", "curve", "bumper"], "512x256 px", "center pivot at contact face",
     "Stretchy mint-green membrane panel on a brass rim with a cream wave pattern, soft translucent sheen and tiny gold tension rivets, 4 px ink outline; transparent background; no text. Curve variant stretches around 90 degrees; bumper variant is a round 256 px membrane cap.",
     "SCR-GAME-01, OBJ-005, LVL-01-04", "A stretchy mint membrane panel stretched over a rounded brass frame with a cream wave pattern and tiny gold rivets.", "mint #5FD1B4, bright #9AF0D9, brass #C98B3C, gold #FFD36A, ink #162538"),
    ("AST-GP-005", "Perch / launch pad", "Rest pad", "Stable rounded pad where Bobo can rest and launch again.",
     ["idle", "active"], "256x128 px", "bottom-centre",
     "Round cream-and-teal launch pad with a brass ring and a coral arrow inlay, soft glow when active; transparent background; no text.", "SCR-GAME-01, OBJ-016, LVL-01-01",
     "A friendly round launch pad with a cream cushion, brass rim, teal base and coral arrow marking the launch direction.", "cream #F6EBD8, teal #0F766E, brass #C98B3C, coral #D65A3A, ink #162538"),
    ("AST-GP-006", "Pulse Seal", "Objective", "Dormant or lit seal that Bobo activates by impact; two-hit seals show two pips.",
     ["dormant", "lit1", "lit2"], "256x256 px", "center",
     "Round glass-and-brass seal medallion with one or two cream pips; dormant is slate-blue and dim, lit1 shows one gold pip, lit2 shows both pips bright gold with a soft halo; transparent background; no text.", "SCR-GAME-01, OBJ-006, LVL-01-01",
     "A round pulse seal medallion with a thick brass rim, frosted glass centre and two small pip sockets; dormant looks calm and unlit.", "slate #526782, brass #C98B3C, gold #FFD36A, cream #F6EBD8, ink #162538"),
    ("AST-GP-007", "Echo Source — Mossback", "Echo source", "Sleeping giant canyon creature that holds a Launch Echo of its last leap.",
     ["dormant", "captured", "drained"], "512x384 px", "bottom-centre",
     "Round moss-backed giant creature with closed eyes, coral shell plates, little springy feet and a soft golden echo spiral above its back when dormant; captured shows open eyes and spiral rising; drained shows relaxed sleeping smile and dim spiral; transparent background; no text.", "SCR-GAME-01, OBJ-007, LVL-02-01",
     "A gentle moss-covered giant creature shaped like a rounded hill, with coral shell plates, small elastic feet and closed sleepy eyes, a faint golden spiral above its back.", "moss #5B9A6B, coral #D97A5E, sand #E8C990, gold #FFD36A, ink #162538"),
    ("AST-GP-008", "Echo Source — Broken Rotor", "Echo source", "Broken machine rotor that holds a Mechanism Echo of its last rotation.",
     ["dormant", "captured", "drained"], "384x384 px", "center",
     "Rounded copper-and-brass three-blade rotor on a wall bracket with a mint echo spiral in its hub when dormant; captured shows glowing hub; drained shows still rotor with dim spiral; transparent background; no text.", "SCR-GAME-01, OBJ-008, LVL-02-03",
     "A friendly chunky three-blade copper rotor mounted on a brass wall bracket, with a soft mint spiral in its hub and rounded safe edges.", "copper #C87445, brass #C98B3C, mint #5FD1B4, indigo #22345A, ink #162538"),
    ("AST-GP-009", "Echo Source — Impact Pillar", "Echo source", "Ancient pillar etched with the memory of a powerful launch impact.",
     ["dormant", "captured", "drained"], "256x384 px", "bottom-centre",
     "Rounded cream stone pillar with a brass cap, coral and gold impact rings carved into its face and a faint golden echo spiral when dormant; captured shows rings glowing; drained shows dim rings; transparent background; no text.", "SCR-GAME-01, OBJ-007, LVL-03-01",
     "A rounded cream stone pillar with a brass cap and carved coral-and-gold concentric impact rings, standing steady and ancient.", "cream #F6EBD8, brass #C98B3C, coral #D65A3A, gold #FFD36A, ink #162538"),
    ("AST-GP-010", "Echo Cradle", "Echo interaction", "Curved cradle where a stored Launch Echo can be replayed.",
     ["idle", "active", "replay"], "320x192 px", "bottom-centre",
     "Cupped brass-and-teal cradle with a soft golden spiral seat; idle dim, active glows with a spiral arrow, replay shows a bright ring and small sparks; transparent background; no text.", "SCR-GAME-01, OBJ-009, LVL-02-01",
     "A curved cradle shaped like a cupped hand made of brass and teal enamel, holding a glowing golden spiral where a comet can rest.", "brass #C98B3C, teal #0F766E, gold #FFD36A, cream #F6EBD8, ink #162538"),
    ("AST-GP-011", "Echo Socket", "Echo interaction", "Round socket where a Mechanism Echo replays a machine rotation.",
     ["idle", "active", "replay"], "256x256 px", "center",
     "Round indigo-and-copper socket with a mint spiral keyhole and three small pins; active glows mint; replay shows rotating ring lines; transparent background; no text.", "SCR-GAME-01, OBJ-010, LVL-02-03",
     "A round mechanical socket with an indigo face, copper rim, three soft pins and a mint spiral keyhole.", "indigo #22345A, copper #C87445, mint #5FD1B4, cream #F6EBD8, ink #162538"),
    ("AST-GP-012", "Rotor Gate", "Environment mechanism", "Large rotating gate blade that opens a path when turned by impact or Mechanism Echo.",
     ["angle0", "angle90", "angle180", "angle270"], "512x512 px", "bottom-centre",
     "Chunky copper-and-cream rotating gate with three rounded arms and mint indicator lights; four rotation angles shown as separate sprites; transparent background; no text.", "SCR-GAME-01, OBJ-011, LVL-01-04",
     "A large friendly rotating gate made of rounded copper arms around a cream hub, with mint indicator lights and no sharp blades.", "copper #C87445, cream #F6EBD8, mint #5FD1B4, indigo #22345A, ink #162538"),
    ("AST-GP-013", "Spring Bridge", "Environment mechanism", "Elastic bridge that extends when its linked rotor opens.",
     ["retracted", "extended"], "1024x256 px", "bottom-centre",
     "Braided mint-vine and brass bridge; retracted shows a compact coil, extended shows a level elastic walkway with coral flowers; transparent background; no text.", "SCR-GAME-01, OBJ-012, LVL-02-03",
     "A stretchy bridge woven from mint vines and brass rails, compact like a spring when retracted and wide and flat when extended, with tiny coral blossoms.", "mint #5FD1B4, leaf #5FA777, brass #C98B3C, coral #D65A3A, ink #162538"),
    ("AST-GP-014", "Goal Well", "Objective", "Resonance Well that completes a level once all required seals are lit.",
     ["dormant", "active"], "384x256 px", "bottom-centre",
     "Round well of teal glass in a brass rim with a coral comet-tail motif; dormant dim, active bright gold and mint with a gentle upward glow; transparent background; no text.", "SCR-GAME-01, OBJ-013, LVL-01-01",
     "A welcoming round resonance well with teal glass, a thick brass rim and a coral comet-tail motif around its edge, glowing softly from within.", "teal #0F766E, brass #C98B3C, gold #FFD36A, coral #D65A3A, ink #162538"),
    ("AST-GP-015", "Memory Mote", "Collectible", "Optional glowing echo mote that grants an Echo Log vignette when collected.",
     ["idle", "collected"], "128x128 px", "center",
     "Small golden spiral orb with two tiny cream petal wings and a soft halo; collected shows an open ring with sparkles; transparent background; no text.", "SCR-GAME-01, OBJ-014, MEM-01..MEM-12",
     "A tiny golden spiral mote with two cream petal wings and a soft warm halo, floating like a friendly firefly.", "gold #FFD36A, cream #F6EBD8, coral #D65A3A, ink #162538"),
]
for (id, name, cat, purpose, variants, size, piv, desc, used, objdesc, pal) in GP_LIST:
    ASSETS.append(AST(id, name, cat, purpose, "rendered_sprite", "PNG with alpha", size, piv, GP_IMPORT, variants, ORIGINAL, "AST object art",
                      "Silhouette unique among all objects; variant states differ by icon/pattern plus colour; 4 px ink outline; top-left highlight; transparent background; readable at 96 px; no text.",
                      used, objdesc, pal, "Single object centered, full silhouette visible, transparent background, 4 px ink outline, soft contact shadow for grounded objects."))

# ------------------------------------------------------------------ VFX
VFX_LIST = [
    ("AST-VFX-001", "Colour step 1 spark ring", "256x256 px", ["base"], "Four tiny amber rings (#FFD27A / #FFF0B8) in a soft radial spark shape, transparent background.", "amber #FFD27A, glow #FFF0B8", "SCR-GAME-01, DM-002, DM-004"),
    ("AST-VFX-002", "Colour step 2 skip ring", "256x256 px", ["base"], "Double concentric gold-orange ring with a small chevron notch and eight sparks (#FFB85C / #FFE0A0), transparent background.", "orange-gold #FFB85C, glow #FFE0A0", "SCR-GAME-01, DM-003, DM-005"),
    ("AST-VFX-003", "Colour step 3 chain petals", "256x256 px", ["base"], "Twelve tangerine petal sparks in a soft spiral (#FF9A55 / #FFD08A), transparent background.", "tangerine #FF9A55, glow #FFD08A", "SCR-GAME-01, DM-006, DM-007, DM-014"),
    ("AST-VFX-004", "Colour step 4 echo bloom", "256x256 px", ["base"], "Coral spiral ribbon with a ring of warm petals (#F27863 / #FFC2A0), transparent background.", "coral-rose #F27863, glow #FFC2A0", "SCR-GAME-01, DM-008, DM-009, DM-010"),
    ("AST-VFX-005", "Colour step 5 full payoff burst", "512x512 px", ["base"], "Rose-magenta full ring burst with 24 petals and check-medallion halo (#E85575 / #FFF0C2), no white flash, transparent background.", "rose-magenta #E85575, glow #FFF0C2", "SCR-SOLVED-01, DM-011"),
    ("AST-VFX-006", "Colour step 6 dawn halo", "512x512 px", ["base"], "Warm dawn-gold concentric halo with 32 drifting motes (#FFD36A / #FFF8DC), transparent background.", "gold #FFD36A, glow #FFF8DC", "SCR-GAME-01, SCR-MAP-01, DM-012, DM-018"),
    ("AST-VFX-007", "Echo capture ribbon", "512x512 px", ["base"], "A curling golden spiral ribbon with mint accents and small comet-tail beads, transparent background.", "gold #FFD36A, mint #5FD1B4, cream #F6EBD8", "SCR-GAME-01, DM-008"),
    ("AST-VFX-008", "Echo replay ring", "512x512 px", ["base"], "A bright thin golden ring with an outward chevron and short speed lines, transparent background.", "gold #FFD36A, coral #D65A3A, cream #F6EBD8", "SCR-GAME-01, DM-009"),
    ("AST-VFX-009", "Void recall swirl", "512x512 px", ["base"], "A soft teal-and-cream spiral swirl pulling inward, friendly and calm, transparent background.", "teal #0F766E, sky #8ED8F8, cream #F6EBD8", "SCR-GAME-01, DM-016"),
    ("AST-VFX-010", "Memory mote sparkle", "256x256 px", ["base"], "A tiny four-point golden star with two cream petals and a small spiral core, transparent background.", "gold #FFD36A, cream #F6EBD8, coral #D65A3A", "SCR-GAME-01, DM-013"),
    ("AST-VFX-011", "Material impact puff", "256x256 px", ["rubber", "stone", "ice", "membrane"], "A small soft radial impact puff whose shape and pattern match a material: rubber = chevron arcs in coral; stone = hex chips in slate; ice = diamond shards in sky blue; membrane = expanding mint rings; transparent background.", "rubber #D65A3A, stone #7C8794, ice #8ED8F8, membrane #5FD1B4, cream #F6EBD8", "SCR-GAME-01, DM-002..DM-005"),
]
for id, name, size, variants, desc, pal, used in VFX_LIST:
    ASSETS.append(AST(id, name, "VFX", f"Reward and feedback sprite for {used}.", "vfx", "PNG with alpha", size, "center", VFX_IMPORT,
                      variants, ORIGINAL, "AST VFX art",
                      "Transparent background; palette hex matches the named step; no more than two luminance pulses and no full-screen flash; readable at 128 px; non-colour shape backup included; no text.",
                      used, desc, pal, "Centered symmetrical burst or marker with 16 px clear margin, designed to overlay the world or medallion without covering UI text."))

# ------------------------------------------------------------------ UI components
UI_COMPONENTS = [
    ("AST-UI-001", "Primary button", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 48 px",
     ["default", "hover", "focus", "pressed", "disabled", "success"],
     "Warm teal primary button plate with bevel 8 px (ELEV-2), dark outline 4 px, top-left cream highlight, bottom lip and subtle enamel grain; rounded 16 px corners.",
     "teal #0F766E, highlight #2FA79C, deep #102033, cream #FFF8EC, ink #162538",
     "Wide rounded button plate centered, 48 px 9-slice border, centre tile clear for text overlay.",
     "Cream text overlay on teal 5.18:1; pressed shifts face down 8 px; focus adds double ring #7FD3FF + #FFF8EC; disabled desaturated with lock glyph space; success check badge space; no text baked in."),
    ("AST-UI-002", "Secondary button", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 48 px",
     ["default", "hover", "focus", "pressed", "disabled", "success"],
     "Warm coral secondary button plate with bevel 6 px (ELEV-1), dark outline 4 px, top-left highlight, rounded 14 px corners and subtle clay texture.",
     "coral #B9472F, light #E26F52, cream #FFF8EC, ink #162538",
     "Wide rounded button plate, 48 px border, centre tile empty for cream text overlay.",
     "Cream text overlay on coral 4.97:1; pressed shifts down 6 px; focus double ring; disabled desaturated with lock glyph space; success check badge space; no text baked in."),
    ("AST-UI-003", "Icon button", "9-slice UI sprite", "256x256 px PNG with alpha, 9-slice border 40 px",
     ["default", "hover", "focus", "pressed", "disabled"],
     "Circular cream medallion button with bevel 6 px (ELEV-1), 4 px ink outline, inner teal ring, top-left highlight and soft shadow.",
     "cream #F6EBD8, teal #0F766E, gold #FFD36A, ink #162538",
     "Circular medallion centered with 20 px clear margin; centre open for 32 px icon overlay.",
     "Displayed at 64 px and readable; focus double ring; pressed shifts down 6 px; disabled desaturated with lock glyph space; no icon or text baked in."),
    ("AST-UI-004", "Card / list row", "9-slice UI sprite", "768x192 px PNG with alpha, 9-slice border 40 px",
     ["default", "focus", "selected", "disabled", "completed"],
     "Cream-and-navy card plate with bevel 6 px (ELEV-1), teal edge trim, 20 px rounded corners, subtle paper grain and a left icon recess.",
     "navy #17324A, cream #F6EBD8, teal #0F766E, coral #D65A3A, ink #162538",
     "Horizontal card centered, icon recess on left 80 px, content area centre/right, 40 px 9-slice border.",
     "Cream text on navy 12.5:1; selected lifts 3 px with gold underline; focus double ring; completed check badge recess; no text baked in."),
    ("AST-UI-005", "Modal / panel frame", "9-slice UI sprite", "1024x1024 px PNG with alpha, 9-slice border 64 px",
     ["panel", "modal", "toast", "solved-accent", "retry-accent"],
     "Rounded cream-rimmed navy panel with bevel 12 px (ELEV-3), 5 px ink outline, inner teal line, soft corner arcs and thick shadow; solved uses gold rim, retry uses coral rim.",
     "navy #17324A, cream #F6EBD8, teal #0F766E, gold #FFD36A, coral #D65A3A, ink #162538",
     "Large rectangular panel centered, 64 px rounded border, clear centre tile and safe padding, corner filigree inside border only.",
     "Interior supports cream text at 12.5:1; 9-slice preserves corners at all sizes; panel, modal, solved and retry variants distinct by icon/label and border; no text baked in."),
    ("AST-UI-006", "Tab and story frame", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 40 px",
     ["tab-default", "tab-focus", "tab-selected", "story-frame"],
     "Teal-trimmed navy tab with bevel 6 px and rounded top corners, plus a wider story letterbox frame with cream inner border and soft shadow.",
     "navy #17324A, teal #0F766E, cream #F6EBD8, gold #FFD36A, ink #162538",
     "Tab variants: 4:1 tab plate; story-frame variant: wide 6:1 panel with 40 px border and generous clear interior.",
     "Selected tab raised 4 px with gold underline; focus double ring; story-frame interior contrast at least 12.5:1 for cream text; no text baked in."),
    ("AST-UI-007", "Toggle switch", "2-layer sprite", "176x88 px PNG with alpha",
     ["off", "on", "focus", "disabled"],
     "Rounded pill track with inset knob, teal rim and cream knob, bevel 4 px, top-left highlight, ink outline; knob carries raised check (on) or cross (off) glyph.",
     "teal #0F766E, cream #F6EBD8, navy #17324A, coral #B9472F, ink #162538",
     "Horizontal pill track centered with 36 px knob at left (off) or right (on), 8 px inner padding.",
     "On/off differ by knob position, check/cross glyph and track colour; focus double ring; disabled desaturated with lock; no text baked in."),
    ("AST-UI-008", "Slider track and thumb", "2-layer sprite", "720x80 px PNG with alpha",
     ["track", "thumb-default", "thumb-focus", "thumb-disabled"],
     "Slim teal-and-navy slider track with 5% tick grooves and a round cream-and-gold thumb with bevel and top-left highlight.",
     "navy #17324A, teal #0F766E, cream #F6EBD8, gold #FFD36A, ink #162538",
     "Track horizontal 720x32 px centered; thumb 40x40 px circular, centered on value position; variants supplied as separate sprites.",
     "Track visible at 3:1 against panel; thumb states distinct by ring/glow and glyph; focus double ring; no text or numbers baked in."),
    ("AST-UI-009", "Progress and star bar", "2D sprite", "480x64 px and 360x20 px PNG",
     ["empty", "partial", "full", "star-empty", "star-filled"],
     "Teal-rimmed progress bar with cream-to-gold fill; star icons have a rounded five-point shape, empty star shows an outline with a small dot, filled star glows warm gold with a check notch.",
     "teal #0F766E, gold #FFD36A, cream #F6EBD8, navy #17324A, ink #162538",
     "Progress bar horizontal with rounded ends; stars centered on 64 px canvas; numeric labels added in UI and not baked in.",
     "Empty/partial/full differ by fill width plus numeric label; filled star has check notch and shape, not colour alone; contrast at least 3:1; no text baked in."),
    ("AST-UI-010", "Echo Ring HUD", "2D sprite", "320x160 px PNG",
     ["empty", "one", "full", "compound-ready"],
     "Two-slot ring frame around a small glowing comet core: empty shows two dashed slots, one shows one gold token and one dashed slot, full shows two gold tokens, compound-ready shows linked rings around both tokens.",
     "gold #FFD36A, mint #5FD1B4, navy #17324A, cream #F6EBD8, ink #162538",
     "Horizontal twin-slot ring centered on 320x160 canvas, with a 48 px icon recess below for the Echo Wheel prompt.",
     "Slot count readable by filled/dashed shapes plus numeric count; compound-ready linked-ring icon; contrast at least 3:1; no text baked in."),
    ("AST-UI-011", "Echo token chip", "9-slice sprite", "240x80 px PNG with alpha, 9-slice border 24 px",
     ["launch", "mechanism", "compound", "empty-slot"],
     "Compact tag plate with left icon recess and pattern band: launch = spiral + solid gold band; mechanism = gear spiral + mint hatch; compound = linked rings + coral double band; empty = dashed outline and dot.",
     "gold #FFD36A, mint #5FD1B4, coral #D65A3A, navy #17324A, cream #F6EBD8, ink #162538",
     "Horizontal rounded chip with icon recess left 48 px and value text area right; 24 px 9-slice border.",
     "Each type has unique icon and pattern; values readable in cream or ink at 4.5:1; no text or numbers baked in."),
    ("AST-UI-012", "Level node medallion", "2D sprite", "192x192 px PNG",
     ["locked", "available", "current", "completed", "gold-star"],
     "Squash-perspective cream-and-teal medallion with a brass rim; locked shows closed lock, available shows an open bounce-arc, current shows a glowing beacon, completed shows a check, gold-star shows a check with a small star and gold ring.",
     "teal #0F766E, cream #F6EBD8, gold #FFD36A, coral #D65A3A, navy #102033, ink #162538",
     "Circular-squash medallion centered on transparent 192x192 canvas, displayed at 96 px; each state distinct by icon and ring pattern.",
     "Readable at 64 px; states differ by lock, arc, beacon, check and star icons plus ring pattern, not colour alone; no text or numbers baked in."),
    ("AST-UI-013", "Hint panel frame", "9-slice UI sprite", "560x600 px PNG with alpha, 9-slice border 48 px",
     ["tier1", "tier2", "tier3", "unavailable"],
     "Navy hint panel with teal rim, bevel 8 px (ELEV-2), top header medallion with hint-spark icon, three small tier pills at top-right, clear body area and soft shadow.",
     "navy #17324A, teal #0F766E, cream #F6EBD8, gold #FFD36A, ink #162538",
     "Vertical panel 560x600 px with rounded 48 px border; header strip top, body clear, two button areas bottom; no text baked in.",
     "Cream body text on navy 12.5:1; tier pills differ by count and icon; unavailable shows crossed hint icon plus text; no text baked in."),
    ("AST-UI-014", "Echo Wheel frame", "9-slice UI sprite", "640x480 px PNG with alpha, 9-slice border 48 px",
     ["idle", "selecting", "fuse-valid", "fuse-invalid"],
     "Round-corner navy wheel panel with brass orbit rings, two token bays at left and right, centre fuse recess with linked-ring icon and bottom action area; selecting adds a gold halo, fuse-valid adds a mint ring and check, fuse-invalid adds a coral ring and cross.",
     "navy #17324A, brass #C98B3C, gold #FFD36A, mint #5FD1B4, coral #D65A3A, cream #F6EBD8, ink #162538",
     "Wide panel 640x480 px with two circular token bays, clear centre fuse recess and bottom action strip; no text baked in.",
     "Token bays and fuse states differ by icon, ring pattern and text label; valid vs invalid uses check/cross not colour alone; no text baked in."),
    ("AST-UI-015", "Story banner frame", "9-slice UI sprite", "1024x320 px PNG with alpha, 9-slice border 48 px",
     ["story", "chapter", "ending"],
     "Wide navy letterbox banner with cream inner border and soft shadow; chapter variant adds a small gold corner ribbon; ending variant adds a dawn-rose inner glow.",
     "navy #17324A, cream #F6EBD8, gold #FFD36A, rose #F19A7B, teal #0F766E, ink #162538",
     "Wide 1024x320 px banner with 48 px border, portrait recess at left 240 px and clear text area right; no text baked in.",
     "Cream text on navy 12.5:1; variants differ by ribbon/glow and label, not colour alone; portrait recess supports 300x360 crop; no text baked in."),
    ("AST-UI-016", "Toast", "9-slice UI sprite", "384x96 px PNG with alpha, 9-slice border 24 px",
     ["default", "error"],
     "Small rounded navy toast plate with teal rim and left icon recess; error uses coral rim and warning icon recess, not harsh red fill.",
     "navy #17324A, teal #0F766E, coral #C4506A, cream #F6EBD8, ink #162538",
     "Compact horizontal toast with 24 px 9-slice border and 40 px icon recess left; no text baked in.",
     "Cream text contrast at least 12.5:1; error identifiable by icon plus label, not colour alone; no text baked in."),
    ("AST-UI-017", "Solved card frame", "9-slice UI sprite", "768x768 px PNG with alpha, 9-slice border 64 px",
     ["solved"],
     "Celebratory navy card with thick gold rim, bevel 12 px (ELEV-3), star-medallion recess at top, clear stats area and two button bays at bottom.",
     "navy #17324A, gold #FFD36A, cream #F6EBD8, teal #0F766E, ink #162538",
     "Vertical-square card 768x768 px with rounded 64 px border, top medallion recess, centre stat area and bottom button row; no text baked in.",
     "Cream text on navy 12.5:1; star medallion recess and stats area clear; no confetti baked in; no text baked in."),
    ("AST-UI-018", "Retry card frame", "9-slice UI sprite", "640x512 px PNG with alpha, 9-slice border 64 px",
     ["retry"],
     "Kind navy card with soft coral rim, bevel 10 px (ELEV-3), small comet-pause icon recess at top, clear comforting text area and two button bays at bottom.",
     "navy #17324A, coral #D65A3A, cream #F6EBD8, teal #0F766E, ink #162538",
     "Landscape card 640x512 px with rounded 64 px border, top icon recess, centre text area and bottom button row; no text baked in.",
     "Cream text on navy 12.5:1; no red alert wash or shattered imagery; Retry button bay receives primary focus; no text baked in."),
    ("AST-UI-019", "Trajectory reticle and aim arc", "2D sprite", "512x256 px PNG with alpha",
     ["aim", "valid", "blocked", "extended"],
     "Dotted gold trajectory line with a round comet-tip reticle and a small power ring; aim is cream-gold, valid adds a mint check at first impact, blocked adds a coral cross, extended shows up to three dotted segments and a second-impact ring.",
     "gold #FFD36A, mint #5FD1B4, coral #D65A3A, cream #F6EBD8, navy #102033, ink #162538",
     "Layered sprite set: 64 px reticle at tip, 384 px dotted aim line, 64 px impact marker; all centered on 512x256 canvas with transparent background.",
     "Readable over all four chapter palettes; valid/blocked differentiated by check/cross icon; extended preview uses dotted segments; no text baked in."),
]
for (id, name, rep, size, variants, desc, pal, comp, acc) in UI_COMPONENTS:
    ASSETS.append(AST(id, name, "UI", f"{name} component states used across screens.", rep, "PNG with alpha" + (" (9-slice)" if "9-slice" in rep else ""), size, "center", UI_IMPORT, variants,
                      ORIGINAL, "AST UI art", acc,
                      "SCR-MENU-01, SCR-GAME-01, SCR-SETTINGS-01, SCR-ECHO-01, SCR-ECHO-LOG-01, SCR-SOLVED-01, modals",
                      desc, pal, comp, atlas="ATL_UI_01 (4096x4096, 8 px padding)"))

# ------------------------------------------------------------------ icons and tutorial pieces
ICONS = [
    ("020", "Hint icon", "A small golden hint spark inside a teal ring with rounded rays."),
    ("021", "Reset icon", "A curved cream arrow circling back over a tiny coral comet dot."),
    ("022", "Pause icon", "Two rounded cream pause bars inside a soft teal medallion."),
    ("023", "Settings icon", "A rounded teal gear with a cream keyhole centre."),
    ("024", "Echo Log icon", "An open storybook with a glowing golden spiral rising from its pages."),
    ("025", "Close icon", "A rounded cream cross inside a small coral circle."),
    ("026", "Lock icon", "A rounded brass padlock with a cream keyhole and soft highlight."),
    ("027", "Check icon", "A thick rounded mint-and-cream check mark with a subtle ink outline."),
    ("028", "Echo capture icon", "A golden spiral curling inward toward a small comet bead."),
    ("029", "Echo replay icon", "A golden spiral arrow leaving a small cradle shape."),
    ("030", "Compound Echo icon", "Two linked golden rings joined by a short mint bridge."),
    ("031", "Star icon", "A rounded five-point cream-and-gold star with a small bounce-arc notch."),
    ("032", "Void warning icon", "A soft coral ring with three small inward arrows, no skull or sharp hazard symbol."),
    ("033", "Audio icon", "A rounded cream speaker with two teal sound arcs."),
    ("034", "Music icon", "A rounded cream musical note with a coral dot."),
    ("035", "Reduced motion icon", "A still cream leaf resting on a calm teal curve."),
    ("036", "Text scale icon", "A chunky cream capital A with a smaller lowercase a beside it."),
    ("037", "High contrast icon", "A circle split into cream and navy halves with a bold outline."),
]
for num, name, desc in ICONS:
    ASSETS.append(AST(f"AST-UI-{num}", name, "Icon", f"{name} used in HUD, menus and accessibility labels.", "ui", "PNG with alpha", "64x64 px", "center", UI_IMPORT,
                      ["base"], ORIGINAL, "AST icon art",
                      "Readable at 32 px and 64 px; shape differs from every other icon; 4 px ink outline on 64 px canvas; no text; top-left highlight; transparent background.",
                      "SCR-GAME-01, SCR-MENU-01, SCR-SETTINGS-01, SCR-ECHO-LOG-01, SCR-SOLVED-01",
                      desc + " 2D illustrated icon with soft 3D-like depth, 4 px ink outline, warm top-left highlight and small contact shadow.",
                      "cream #F6EBD8, teal #0F766E, gold #FFD36A, coral #D65A3A, ink #162538", "Centered icon with 6 px safe margin on 64x64 canvas, transparent background, single readable silhouette."))

ASSETS += [
    AST("AST-UI-038", "Input prompt glyph sheet", "UI", "Keyboard and gamepad prompt glyphs used on HUD, tutorials and menus.", "ui", "PNG with alpha", "960x256 px", "center", UI_IMPORT,
        ["sheet"], ORIGINAL, "AST prompt glyphs",
        "Grid of glyphs in 10x4 cells of 96x64 px; allowed glyphs only: A, D, W, S, C, H, Q, R, E, Space, Shift, Tab, Esc, Enter and gamepad A, B, X, Y, LB, RB, LT, RT, D-pad, Start, View; no other text; glyphs are symbols, not localized prose.",
        "Tutorials, HUD prompts, Settings controls", "A clean sheet of rounded cream-and-teal keycap glyphs and small gamepad button symbols with one D-pad cross glyph; remaining cells empty transparent.",
        "cream #F6EBD8, teal #0F766E, navy #17324A, ink #162538", "10 columns x 4 rows of 96x64 px cells on 960x256 px sheet, each glyph centered with 8 px margin; allowed key and button symbols only; no other text.", atlas="ATL_UI_01"),
    AST("AST-UI-039", "Tutorial hand pointer", "UI", "Tutorial pointing hand and arrow prompt.", "ui", "PNG with alpha", "192x192 px", "top-left", UI_IMPORT,
        ["idle", "tap", "drag"], ORIGINAL, "AST tutorial art",
        "Stylised cream glove with teal cuff and gold arrow tip, distinct from mouse cursor; idle, tap and drag states differ by finger pose; readable at 64 px; transparent background; no text.",
        "SCR-GAME-01 tutorial overlays, LVL-01-01..LVL-02-04",
        "A friendly stylised cream-gloved hand with a teal cuff and a small golden arrow tip, rounded shapes and soft shadow; tap shows downward press ticks, drag shows a dotted trail.",
        "cream #F6EBD8, teal #0F766E, gold #FFD36A, ink #162538", "Hand and arrow centered on 192x192 transparent canvas, pointing toward target; 24 px clear margin."),
    AST("AST-UI-040", "Tutorial highlight ring", "UI", "Tutorial target highlight and wrong-input cross nudge.", "ui", "PNG with alpha", "192x192 px", "center", UI_IMPORT,
        ["ring", "cross"], ORIGINAL, "AST tutorial art",
        "Double outlined ring with a dashed gold band and corner ticks; cross variant adds a cream badge with a rounded cross; readable over any background; no text.",
        "SCR-GAME-01 tutorial overlays, SCR-HINT-01",
        "A double-outlined circular ring with a dashed gold band and small corner ticks; cross variant adds a small cream badge with a rounded cross.",
        "gold #FFD36A, cream #F6EBD8, navy #102033, ink #162538", "Circular ring centered with 128 px diameter on 192x192 transparent canvas; cross badge at lower-right."),
    AST("AST-UI-041", "Focus reticle and cursor", "UI", "Mouse cursor and gamepad focus reticle.", "ui", "PNG with alpha", "128x128 px", "top-left", UI_IMPORT,
        ["default", "valid", "invalid"], ORIGINAL, "AST reticle art",
        "Pointer tip at top-left pivot; reticle ring 64 px; valid adds small check, invalid adds small cross; high contrast over world; no text.",
        "SCR-GAME-01 aiming, SCR-SETTINGS-01",
        "A slim cream-and-gold focus reticle ring with four outward ticks and a small pointer tip at upper-left; valid and invalid badge variants.",
        "cream #F6EBD8, gold #FFD36A, mint #5FD1B4, coral #D65A3A, ink #162538", "Reticle ring centered, pointer tip at top-left 8 px margin on 128x128 transparent canvas."),
    AST("AST-UI-042", "Perch and return marker", "UI", "Marker for the last safe perch and recall destination.", "ui", "PNG with alpha", "128x128 px", "bottom-centre", UI_IMPORT,
        ["perch", "return"], ORIGINAL, "AST marker art",
        "Cream-and-teal pin with a small comet spiral; perch variant shows a stable ring, return variant shows a curved arrow; distinct from trajectory reticle; no text.",
        "SCR-GAME-01, LVL-01-01..LVL-04-04",
        "A small friendly map-pin marker with a round cream head, teal body and golden comet spiral; return variant adds a curved inward arrow.",
        "cream #F6EBD8, teal #0F766E, gold #FFD36A, ink #162538", "Pin centered above bottom pivot on 128x128 transparent canvas with 12 px clear margin."),
]

# ------------------------------------------------------------------ Echo Log vignettes
ECHO_DATA = [
    ("AST-ECHO-001", "Memory 1 — The First Laugh", "MEM-01 · LVL-01-02 optional echo", "A cozy comet nursery inside the Kinetic Station, a tiny round Bobo bouncing between two soft rubber cushions while warm lamp light catches a floating golden mote.", "teal #0F766E, gold #FFD36A, coral #D65A3A, cream #F6EBD8"),
    ("AST-ECHO-002", "Memory 2 — Nim's First Switch", "MEM-02 · LVL-01-04 optional echo", "A young Nim at a small brass switchboard, carefully connecting glowing elastic lines while a friendly shadow watches from a warm doorway; gentle and proud.", "ochre #D9A23B, teal #0F766E, copper #C87445, gold #FFD36A"),
    ("AST-ECHO-003", "Memory 3 — Pell's Highest Leap", "MEM-03 · LVL-02-02 optional echo", "Pell Springling at the top of a joyful leap across a turquoise canyon, ribbon ears streaming, coral satchel bouncing, cream petals trailing behind.", "mint #5FD1B4, coral #D65A3A, turquoise #2C9DA6, sky #8ED8F8"),
    ("AST-ECHO-004", "Memory 4 — Mossback's Garden", "MEM-04 · LVL-02-03 optional echo", "The giant Mossback creature gently watering a floating garden with a tiny brass can, mossy back dotted with cream flowers, sunset clouds behind.", "moss #5B9A6B, coral #D97A5E, sand #E8C990, gold #FFD36A"),
    ("AST-ECHO-005", "Memory 5 — The Quiet Relay", "MEM-05 · LVL-02-04 optional echo", "A circle of ancient keepers holding hands around a small glowing relay, golden motion lines flowing from one lantern to the next; calm and communal.", "indigo #22345A, gold #FFD36A, cream #F6EBD8, mint #5FD1B4"),
    ("AST-ECHO-006", "Memory 6 — Two Trajectories", "MEM-06 · LVL-03-02 optional echo", "Two bright comets crossing in a graceful X-shaped bounce above a miniature billiard ring, gold and mint trails weaving together.", "indigo #22345A, gold #FFD36A, mint #5FD1B4, coral #D65A3A"),
    ("AST-ECHO-007", "Memory 7 — The Governor's Lullaby", "MEM-07 · LVL-03-03 optional echo", "A close view of the switchyard governor ring turning slowly, evenly spaced mint lights marking a gentle rhythm, soft copper reflections.", "copper #C87445, mint #5FD1B4, indigo #22345A, gold #FFD36A"),
    ("AST-ECHO-008", "Memory 8 — Nim Closes the Gate", "MEM-08 · LVL-03-04 optional echo", "Nim standing before a huge switch with both hands on the lever, teal scarf hanging still, one small lamp glowing beside her; brave and worried, not villainous.", "teal #0F766E, ochre #D9A23B, copper #C87445, navy #102033"),
    ("AST-ECHO-009", "Memory 9 — Dawn Calibration", "MEM-09 · LVL-04-01 optional echo", "The First Table at sunrise seen from the observatory terrace, concentric rings catching rose-gold light, a single golden trajectory arc drawn across the sky.", "rose #F19A7B, gold #FFD36A, cream #F6EBD8, slate #31485C"),
    ("AST-ECHO-010", "Memory 10 — Comet Ring", "MEM-10 · LVL-04-02 optional echo", "A playful ring of small round living comets orbiting the First Table, each one leaving a short gold-and-mint trail; joyful and weightless.", "gold #FFD36A, mint #5FD1B4, rose #F19A7B, cream #F6EBD8"),
    ("AST-ECHO-011", "Memory 11 — The Warden Waits", "MEM-11 · LVL-04-03 optional echo", "The tall gentle Pulse Warden standing at a dawn window, glass orb chest glowing softly, crescent head bowed as if listening to a distant bounce.", "cream #F6EBD8, brass #C98B3C, gold #FFD36A, moss #5FA777"),
    ("AST-ECHO-012", "Memory 12 — The Last Rebound", "MEM-12 · LVL-04-04 optional echo", "Bobo, Nim and Pell gathered around the First Table as a bounded golden pulse leaves the table in a perfect loop, the Warden watching warmly from behind.", "rose #F19A7B, gold #FFD36A, cream #F6EBD8, teal #0F766E"),
]
for id, name, purpose, desc, pal in ECHO_DATA:
    ASSETS.append(AST(id, name, "Echo Log", purpose, "background", "PNG", "480x270 px", "center", UI_IMPORT,
                      ["master"], ORIGINAL, "AST echo vignette",
                      "Readable at 240x135; warm memory vignette with no readable text; calm and age-appropriate; top-left light; 4 px ink outline on main objects; fits 16:9 card.",
                      "SCR-ECHO-LOG-01", desc, pal, "16:9 illustrative vignette, single focal moment, soft edges and warm rim light; characters follow established designs; no text."))

# ------------------------------------------------------------------ fonts (source-only)
FONTS = [
    ("AST-FONT-001", "Fredoka", "Display sans for titles, headings and buttons", "SIL Open Font License 1.1 (verify licence file from source before download)", "TTF/OTF weights 500/600/700; Latin Extended coverage", "Titles, headings, logo typesetting source, buttons", "Source only - no prompt"),
    ("AST-FONT-002", "Atkinson Hyperlegible", "Body sans for UI, story and captions", "SIL Open Font License 1.1 (verify licence file from source before download)", "TTF/OTF regular 400 and bold 700; Latin Extended and punctuation", "Body, captions, hint text, numbers, settings", "Source only - no prompt"),
]

# ------------------------------------------------------------------ store assets
STORE = []


def ST(id, name, spec, purpose, desc, pal, comp, acc, negative="No text baked in; text and captions are composited from final store copy. No fake gameplay, no extra characters, no watermark."):
    return {"id": id, "name": name, "category": "Store", "spec": spec, "purpose": purpose, "desc": desc, "palette": pal, "composition": comp, "acceptance": acc, "negative": negative, "used_in": "Store and launch assets (release-legal.md section 3)"}


STORE += [
    ST("STORE-001", "Header capsule 920x430", "920x430 px PNG, sRGB, no alpha, 16-bit source", "Primary store header image",
       "Bobo rebounding between two curved coral and mint rails above a dawn cloud sea; the First Table rings glow in the distance, Nim and Pell tiny silhouettes on a floating island below.",
       "deep navy #102033, teal #0F766E, coral #D65A3A, gold #FFD36A, cream #F6EBD8", "Wide side-view composition, Bobo slightly left of centre at the top of a gold arc, the First Table at right, logo-safe area top-left 38%; logo added from AST-LOGO-001.", "Readable at 460x215; gameplay elements truthful (Bobo, rails, bounce arc, floating islands); logo safe area; no text baked in."),
    ST("STORE-002", "Small capsule 462x174", "462x174 px PNG, sRGB", "Small store capsule and thumbnail",
       "Tight emblem crop of Bobo's round glowing face bouncing off a curved coral rubber rail with three small star motes trailing behind against deep teal.",
       "teal #0F766E, coral #D65A3A, gold #FFD36A, cream #F6EBD8", "Centered Bobo and rail, large simple shapes, readable at 231x87, no tiny details.", "Readable at 231x87 and 462x174; unique silhouette; no text baked in."),
    ST("STORE-003", "Main capsule 1232x706", "1232x706 px PNG, sRGB", "Store main capsule",
       "Cinematic key art: Bobo launching along a looping golden trajectory through all four regions — Kinetic Station, Driftfall Canyon, The Switchyard and The First Table — with Nim and Pell watching from a floating ledge and dawn clouds below.",
       "deep navy #102033, teal #0F766E, coral #D65A3A, turquoise #2C9DA6, gold #FFD36A, rose #F19A7B", "Wide 16:9 cinematic, strong S-curve gold path from lower-left to upper-right, logo area top-left, characters and four landmarks readable.", "Readable at 616x353; matches game palette and 2.5D look; no combat or misleading genre elements; no text baked in."),
    ST("STORE-004", "Library capsule 600x900", "600x900 px PNG, sRGB", "Vertical store library capsule",
       "Vertical key art: Bobo curled in a joyful bounce above a curving elastic rail that spirals up through floating islands toward the First Table at the top.",
       "deep navy #102033, teal #0F766E, gold #FFD36A, coral #D65A3A, cream #F6EBD8", "Vertical 2:3 composition, Bobo mid-frame, spiral rail leading the eye upward, clear logo-safe band at the bottom.", "Readable at 300x450; focal character and bounce path clear; no text baked in."),
    ST("STORE-005", "Library hero 3840x1240", "3840x1240 px PNG, sRGB", "Store library hero banner",
       "Ultra-wide dawn panorama of Rebound: four floating chapters linked by a single golden elastic trajectory, Bobo and Pell tiny at centre-right in mid-bounce, clouds running along the bottom.",
       "deep navy #102033, teal #0F766E, turquoise #2C9DA6, indigo #22345A, rose #F19A7B, gold #FFD36A", "Ultra-wide 3840x1240, central focal cluster inside safe 16:9 crop, four regions readable across the span, no logo baked in.", "Smooth at 1920x620 crop; all four chapters recognizable; no text baked in."),
    ST("STORE-006", "Screenshot 1 — Aim the bounce", "Background plate 1920x1080 px PNG (composite with real gameplay UI captures)", "Store screenshot 1",
       "Representative Kinetic Station gameplay plate: Bobo resting on a launch pad with a dotted gold aim arc toward a coral rubber wall, a dormant Pulse Seal below; HUD area kept clean for real UI overlay.",
       "teal #0F766E, coral #D65A3A, cream #F6EBD8, gold #FFD36A", "1600x900 safe gameplay frame inside 1920x1080; Bobo and aim arc centered, seal readable; no invented UI baked in.", "Composite must use actual in-engine capture and UI; plate supplies world art only; caption added from store copy; no text baked in plate."),
    ST("STORE-007", "Screenshot 2 — Every surface answers", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 2",
       "Split-focus Kinetic Station plate showing four material rails — coral rubber, slate stone, pale ice and mint membrane — arranged around Bobo with surface pattern icons visible; clean HUD strip at top.",
       "coral #D65A3A, slate #7C8794, ice #8ED8F8, mint #5FD1B4, cream #F6EBD8", "Bobo centre, four material rails in a diamond around him, clear top strip for HUD overlay and bottom-left for caption.", "Shows materials and pattern language honestly; composite with real HUD and caption; no text baked in plate."),
    ST("STORE-008", "Screenshot 3 — Catch an echo and leap", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 3",
       "Driftfall Canyon plate: the sleeping giant Mossback on a ledge with a golden echo spiral rising, Bobo at an Echo Cradle with a launch arc crossing toward distant seals and Pell watching from a vine bridge.",
       "turquoise #2C9DA6, moss #5B9A6B, coral #D97A5E, gold #FFD36A, sky #8ED8F8", "Mossback left third, Echo Cradle and Bobo centre, canyon leap arc leading right, clear top-left for Echo Ring HUD overlay.", "Shows Echo capture and replay honestly; composite with real Echo Ring UI and caption; no text baked in plate."),
    ST("STORE-009", "Screenshot 4 — Two echoes, one bounce", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 4",
       "The Switchyard plate: giant copper loop rails and governor ring, two golden Echo tokens orbiting a central fuse recess where Bobo prepares a compound launch across a gap.",
       "indigo #22345A, copper #C87445, mint #5FD1B4, gold #FFD36A", "Governor ring upper-centre, twinned echoes at centre-left, compound trajectory arcing right, clean lower strip for Echo Wheel UI overlay.", "Shows Compound Echo honestly; composite with real Echo Wheel UI and caption; no text baked in plate."),
    ST("STORE-010", "Screenshot 5 — The First Table at dawn", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 5",
       "The First Table vista at dawn: colossal concentric elastic rings, four floating islands gathering, Bobo and the Warden small on the observatory terrace, Nim and Pell beside them.",
       "rose #F19A7B, gold #FFD36A, cream #F6EBD8, slate #31485C, teal #0F766E", "Wide vista, rings upper-centre, characters lower-left third, open sky right for caption overlay.", "Awe and scale; all details match chapter art; composite caption only; no text baked in plate."),
    ST("STORE-011", "Preview video storyboard sheet", "1920x1080 px PNG, 6 panels (3x2 grid, each 640x360)", "15-30 second store trailer storyboard and thumbnail source",
       "Six storyboard panels: (1) Bobo wakes in the quiet Kinetic Station, (2) aim arc and rubber bounce, (3) four materials answer, (4) Mossback echo captured and canyon leap, (5) two echoes fuse in the Switchyard, (6) First Table dawn with two gentle choice cards.",
       "deep navy #102033, teal #0F766E, coral #D65A3A, gold #FFD36A, indigo #22345A, rose #F19A7B", "3x2 grid of 640x360 panels on 1920x1080, 12 px cream gutters, no text; each panel reads as one clear beat.", "All six panels match gameplay truth; no fake combat or action; no text baked in panels; captions and timing in release-legal.md."),
    ST("STORE-012", "Preview video thumbnail", "1280x720 px PNG, sRGB", "Trailer thumbnail",
       "Single iconic frame: Bobo grinning at the top of a golden bounce arc, two glowing Echo tokens orbiting around him, the First Table rings blooming at dawn behind; clear left third for title lockup.",
       "gold #FFD36A, teal #0F766E, coral #D65A3A, rose #F19A7B, cream #F6EBD8", "16:9 frame, Bobo right-of-centre, gold arc through frame, clear left third for logo; no text baked in.", "Readable at 320x180; core twist visible (Bobo, bounce arc, echoes, dawn world); no text baked in; matches palette."),
]

if __name__ == "__main__":
    print(len(ASSETS), "AST assets;", len(STORE), "store assets;", len(FONTS), "fonts")
