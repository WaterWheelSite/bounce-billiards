"""Animation specification data for Bounce Billiards — The Last Rebound."""

DEFAULT_REDUCED = "Instant state swap or 120 ms cross-fade; retain colour, outline, icon and text change; no translation, scale, bounce, shake, parallax or particles."


def A(id, category, target, trigger, desc, duration_ms, easing, loop, layers, interrupt, reduced, sound, haptic, priority, frame_w, frame_h, frames, cols, used_in):
    return {
        "id": id, "category": category, "target": target, "trigger": trigger, "desc": desc,
        "duration_ms": duration_ms, "easing": easing, "loop": loop, "layers": layers,
        "interrupt": interrupt, "reduced": reduced, "sound": sound, "haptic": haptic,
        "priority": priority, "frame_w": frame_w, "frame_h": frame_h, "frames": frames,
        "cols": cols, "used_in": used_in,
    }


ANIMS = []


def add(*rows):
    ANIMS.extend(rows)


def char_rows(prefix, target, fw, fh, frames, cols, used_in, specs):
    for suffix, trigger, desc, dur, loop, sound, haptic, reduced in specs:
        add(A(f"{prefix}-{suffix}", "character", target, trigger, desc, dur, "ease-in-out sine", loop,
              "sprite", "Cancel on state change; blend from current frame to idle within 120 ms.",
              reduced, sound, haptic, "P1", fw, fh, frames, cols, used_in))


# ------------------------------------------------------------------ characters
char_rows("ANM-CH-001", "Bobo", 256, 256, 8, 4, "SCR-GAME-01, SCR-STORY-01, SCR-ECHO-LOG-01", [
    ("idle", "Resting on a pad or solid surface", "Bobo breathes with a gentle 3 px bob; core glows softly; ribbon tail sways; one blink.", 1600, True, "SFX-CHAR-001-idle", "None", "Static resting pose with core glow; no bob or tail sway."),
    ("aim", "Player begins aiming", "Bobo leans 4 px opposite the aim direction; orbit ring brightens; eyes follow the reticle.", 280, True, "SFX-GP-001", "None", "Static aimed pose with steady ring; no lean."),
    ("charge", "Power held above 60 percent", "Bobo compresses 6 percent and glows brighter as power rises; tail curls closer.", 900, True, "SFX-GP-002", "None", "Static charged pose with power ring; no compression."),
    ("launch", "Player releases a launch", "Bobo stretches 8 percent along the launch vector, tail snaps straight and eyes widen with delight.", 220, False, "SFX-GP-003", "HAP-001", "Static launch pose; no stretch or tail snap."),
    ("bounce", "Any solid bounce", "Bobo squashes 12 percent on contact, then springs back with a happy blink; tail whips behind.", 180, False, "SFX-CHAR-001-bounce", "HAP-001", "Static squash-contact pose and instant return to flight pose; no spring."),
    ("settle", "Speed falls below rest threshold on a surface", "Bobo wobbles twice with decreasing amplitude and settles with a soft glow.", 300, False, "SFX-GP-023", "None", "Instant resting pose; no wobble."),
    ("happy", "Seal lit, echo captured or level solved", "Eyes curve into happy arcs and Bobo does a small 6 px hop with a spiral tail flick.", 520, False, "SFX-CHAR-001-happy", "HAP-002", "Static happy pose with happy-eye glyph; no hop."),
    ("softsad", "Gentle story beat or retry comfort", "Bobo lowers 4 px and eyes soften; core dims 10 percent; tail curls near the body.", 600, False, "SFX-CHAR-001-softsad", "None", "Static soft-eyed pose; no lowering."),
    ("surprised", "New area, twist or unexpected bounce", "Bobo pops up 6 px, eyes widen and orbit ring tilts once.", 380, False, "SFX-CHAR-001-surprised", "None", "Static wide-eye pose; no pop."),
    ("echo-absorb", "Echo captured into the Echo Ring", "Bobo's core blooms gold; a spiral ribbon curls from the source into the orbit ring.", 520, False, "SFX-GP-011", "HAP-002", "Static gold-core pose and instant Echo Ring token; no ribbon."),
    ("celebrate", "Level solved or chapter milestone", "Bobo spins once in place, hops 10 px and throws a burst of tiny star motes.", 900, False, "SFX-WIN-001", "HAP-003", "Static celebrate pose with star glyph; no spin, hop or motes."),
])

char_rows("ANM-CH-002", "Nim", 320, 384, 6, 3, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Nim present at a station or story beat", "Nim adjusts her goggles, copper coil tail swaying, scarf lifting in a faint breeze.", 1800, True, "SFX-CHAR-002-idle", "None", "Static Nim pose with no sway."),
    ("speak", "Speaking a story line", "Nim gestures with one hand toward the world, coil tail ticking gently.", 1100, True, "SFX-CHAR-002-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Directing Bobo to an echo or lever", "Nim points with a warm grin and taps her satchel once.", 800, False, "SFX-CHAR-002-point", "None", "Static pointing pose."),
    ("happy", "Pell jumps or plan works", "Nim claps once and her coil tail springs into a loose spiral.", 700, False, "SFX-CHAR-002-happy", "None", "Static happy pose."),
    ("softsad", "Confession about the switch", "Nim's shoulders lower, hands hold her scarf, eyes gentle and worried.", 1000, False, "SFX-CHAR-002-softsad", "None", "Static soft expression."),
    ("surprised", "Warden speaks or unexpected event", "Nim's goggles glint as she looks up, tail snapping upright.", 520, False, "SFX-CHAR-002-surprised", "None", "Static surprised pose."),
])

char_rows("ANM-CH-003", "Pell", 256, 256, 8, 4, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Pell waiting or watching", "Pell bounces lightly on elastic feet, ribbon ears swaying, satchel bouncing.", 1400, True, "SFX-CHAR-003-idle", "None", "Static Pell pose with no bounce."),
    ("speak", "Speaking a story line", "Pell gestures with both hands, ears lifting with excitement.", 1000, True, "SFX-CHAR-003-speak", "None", "Static speaking pose; text carries content."),
    ("hop-happy", "Pell remembers a bounce", "Pell springs 16 px into the air, ears streaming, landing with a tiny squash.", 620, False, "SFX-CHAR-003-giggle", "HAP-002", "Static happy hop pose; no vertical motion."),
    ("softsad", "Pell misses a jump or feels unsure", "Pell sits low, ears drooping, then looks up with hope.", 900, False, "SFX-CHAR-003-softsad", "None", "Static low pose with soft eyes."),
    ("cheer", "Canyon wakes or Bobo succeeds", "Pell throws both arms up and does two quick happy bounces.", 850, False, "SFX-CHAR-003-cheer", "HAP-002", "Static cheer pose with raised arms."),
    ("point", "Pointing out a route", "Pell points toward a ledge, ears perking forward.", 700, False, "SFX-CHAR-003-speak", "None", "Static pointing pose."),
])

char_rows("ANM-CH-004", "The Pulse Warden", 384, 512, 6, 3, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Warden in the First Table chamber", "The glass orb chest pulses slowly; crescent head tilts a degree; copper cables drift.", 2400, True, "SFX-CHAR-004-idle", "None", "Static Warden pose with steady orb glow."),
    ("awake", "Warden notices Bobo", "Orb brightens, crescent eyes open fully, cable cloak lifts slightly.", 1600, False, "SFX-CHAR-004-awake", "None", "Static bright-eye pose."),
    ("speak", "Speaking a story line", "The orb pulses once per phrase; one long brass hand rises gently.", 1500, True, "SFX-CHAR-004-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Presenting the final choice", "One long arm opens toward the two choice cards while the orb glows evenly.", 1100, False, "SFX-CHAR-004-speak", "None", "Static open-hand pose."),
    ("rest", "After the final choice", "Shoulders relax, orb settles to a steady soft glow, cables come to rest.", 2000, True, "SFX-CHAR-004-rest", "None", "Static rest pose with steady orb."),
    ("listen", "Listening to Bobo or Nim", "Crescent head bows slightly and the orb dims to attentive amber.", 1800, True, "SFX-CHAR-004-idle", "None", "Static listening pose."),
])

# ------------------------------------------------------------------ camera
add(
    A("ANM-CAM-001-aim-focus", "camera", "Aim framing", "Player enters Aim state", "Camera eases 3 percent toward Bobo and reveals a soft vignette so the aim arc reads clearly; never crops the first impact point.", 280, "ease-out cubic", False, "UI/overlay", "Cancel returns to Explore framing in 200 ms; end state always full Explore frame.", "Instant cut to aim framing with static vignette.", "None", "None", "P1", 1024, 576, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-002-intro-push", "camera", "Level intro card", "Level intro opens", "A gentle 4 percent push-in on the level landmark behind the goal card; returns to play framing when card closes.", 600, "ease-in-out sine", False, "camera/overlay", "Skip or close cuts to play framing in 120 ms.", "Static background plate; no push-in.", "None", "None", "P2", 1024, 576, 4, 2, "SCR-LEVEL-INTRO-01"),
    A("ANM-CAM-003-parallax-drift", "camera", "Ambient dust overlay", "Gameplay active with motion enabled", "Sparse gold dust motes drift diagonally up-right at 6 px/s across the screen and loop seamlessly.", 14000, "linear", True, "overlay/particles", "Pause with Pause, story, hint or Echo Wheel; resume from same phase.", "Hide motes; no drift.", "None", "None", "P2", 1024, 576, 4, 2, "SCR-GAME-01, SCR-MAP-01"),
)

# ------------------------------------------------------------------ background ambient loops
BG_META = {
    "C1": {
        "FAR": ("Kinetic Station far sky with cream cloud bands and distant island silhouettes.", "cloud bands drift right at 4 px/s; distant islands bob 2 px.", 16000),
        "MID": ("Kinetic Station workshop arches, hanging lamps and soft warm window glow.", "lamp glow breathes 2 percent; hanging lamps sway 2 degrees.", 14000),
        "NEAR": ("Kinetic Station teal-and-cream terraces and elastic cables.", "cables sway 1 degree; tiny dust motes drift down.", 12000),
        "FG": ("Kinetic Station foreground elastic cables and golden motes at the corners.", "motes drift slowly; cables sway 1 degree; covers under 10 percent of edges.", 13000),
    },
    "C2": {
        "FAR": ("Driftfall Canyon turquoise sky, floating coral islands and light-waterfall ribbons.", "clouds drift 5 px/s; light ribbons shimmer gently.", 15000),
        "MID": ("Driftfall Canyon elastic vine bridges, canyon arches and sleeping grove silhouettes.", "vines sway 2 degrees; petals drift; small lanterns bob.", 13000),
        "NEAR": ("Driftfall Canyon coral-sand ledges, mossy pillars and elastic pads.", "soft leaves sway 2 degrees; moss glints pulse slowly.", 11000),
        "FG": ("Driftfall Canyon foreground leaf sprigs and cream petals at lower corners.", "petals drift up-left; sprigs sway 2 degrees; covers under 10 percent of edges.", 12000),
    },
    "C3": {
        "FAR": ("The Switchyard indigo vault, distant circular rails and thin mint energy lines.", "mint lines pulse slowly; dust haze drifts.", 18000),
        "MID": ("The Switchyard copper loop rails, governor rings and glass conduits.", "rings turn 1 degree per loop; conduit glow breathes 3 percent.", 15000),
        "NEAR": ("The Switchyard copper-and-indigo platforms, calibration posts and elastic membranes.", "indicator lights pulse gently; suspended cables sway 1 degree.", 13000),
        "FG": ("The Switchyard foreground copper arcs and slow mint sparks at the edges.", "sparks drift upward slowly; arcs stay static; covers under 10 percent of edges.", 16000),
    },
    "C4": {
        "FAR": ("The First Table pre-dawn cloud sea, four floating island silhouettes and morning stars.", "cloud sea drifts 4 px/s; stars twinkle gently; islands bob 1 px.", 18000),
        "MID": ("The First Table concentric rebound rings, ivory memory threads and cloud ribbons.", "rings turn very slowly; threads sway; cloud ribbons drift.", 16000),
        "NEAR": ("The First Table observatory terrace, brass rails, dawn braziers and ivory petals.", "brazier glow flickers softly; petals drift upward.", 13000),
        "FG": ("The First Table foreground ivory petals and thin gold arcs at the corners.", "petals drift upward slowly; arcs sway 1 degree; covers under 10 percent of edges.", 14000),
    },
}
for chapter, layers in BG_META.items():
    for layer, (desc, motion, dur) in layers.items():
        add(A(f"ANM-BG-{chapter}-{layer}-LOOP", "background", f"{chapter} {layer} ambient overlay", "Chapter active with motion enabled",
              f"Ambient overlay for {layer} layer: {desc} Motion: {motion}", dur, "linear", True, "parallax",
              "Pause on Pause, story, hint or Echo Wheel; resume from same phase; unload when leaving chapter.",
              "Hide motion overlay; base plate remains static.", "None", "None", "P2", 1024, 576, 4, 2, f"SCR-MAP-01, CHAP-{chapter[-2:]} levels"))

# ------------------------------------------------------------------ world restorations
WORLD_SPECS = [
    ("ANM-WORLD-001", "RESTORE-01 station lamps warm", "Six amber lamps light left to right along the station rail; soft motes rise.", 1200, "SFX-WORLD-001"),
    ("ANM-WORLD-002", "RESTORE-02 heart lamp and launch rail", "The round heart lamp blooms gold; the launch rail glows coral; the station beacon turns on and pulses once.", 2200, "SFX-WORLD-002"),
    ("ANM-WORLD-003", "RESTORE-03 canyon bridge blooms", "Mint vines braid across the canyon gap; coral flowers open in sequence; the bridge bounces once.", 2200, "SFX-WORLD-003"),
    ("ANM-WORLD-004", "RESTORE-04 sleeping grove wakes", "Floating garden platforms bob awake; warm lanterns light; leaves and petals lift.", 2400, "SFX-WORLD-004"),
    ("ANM-WORLD-005", "RESTORE-05 switchyard rails align", "Copper loop rails slide into perfect arcs; mint indicator lights run in sequence.", 2400, "SFX-WORLD-005"),
    ("ANM-WORLD-006", "RESTORE-06 governor ring lit", "The great governor ring turns a quarter-step; mint and gold lights bloom around its rim.", 2600, "SFX-WORLD-006"),
    ("ANM-WORLD-007", "RESTORE-07 First Table outer rings bloom", "Colossal gold rings bloom outward with a warm halo; ivory petals drift across the sky.", 2800, "SFX-WORLD-007"),
    ("ANM-WORLD-008", "RESTORE-08 islands gather and full dawn", "Four floating islands drift gently inward around the First Table; the sky opens to full rose-gold dawn.", 3200, "SFX-WORLD-008"),
]
for id, name, desc, dur, sound in WORLD_SPECS:
    add(A(id, "world", name, "Milestone triggered after the mapped level closes", desc, dur, "ease-in-out sine", False,
          "background/overlay + particles + UI", "If skipped, snap to final restored overlay; milestone state is saved before animation.",
          "Static before/after overlay swap with caption 'Restored'; no petals, sweep or halo growth.", sound,
          "HAP-003" if id in ("ANM-WORLD-002", "ANM-WORLD-004", "ANM-WORLD-006", "ANM-WORLD-008") else "None",
          "P1", 960, 540, 6, 3, "SCR-MAP-01, SCR-GAME-01, SCR-EPILOGUE-01"))

# ------------------------------------------------------------------ gameplay object animations
GP_SPECS = [
    ("ANM-GP-001-rubber-idle", "Rubber surface", "Always while on screen", "Coral chevrons breathe 2 percent in brightness; surface does not move.", 2400, True, "None", "None", "P2", 256, 128, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-002-stone-idle", "Stone surface", "Always while on screen", "Hexagon inlay catches a slow highlight drift; stone stays solid.", 3000, True, "None", "None", "P2", 256, 128, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-003-ice-idle", "Ice surface", "Always while on screen", "A pale specular streak slides 6 px along the ice and fades.", 2600, True, "None", "None", "P2", 256, 128, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-004-membrane-idle", "Membrane surface", "Always while on screen", "Mint membrane breathes 2 percent and its cream wave pattern travels one step.", 1800, True, "None", "None", "P2", 256, 128, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-005-pad-pulse", "Perch / launch pad", "Bobo rests on pad or hovers it", "Pad ring brightens, coral arrow nudges 2 px forward and settles.", 320, False, "SFX-GP-001", "HAP-001", "P1", 256, 128, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-006-seal-dormant", "Pulse Seal", "Dormant seal on screen", "Frosted glass pulses 1 percent; pips stay dim.", 2800, True, "None", "None", "P2", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-007-seal-lit", "Pulse Seal", "Seal receives a valid hit", "Seal squashes 6 percent, pip lights gold, brass rim flashes once and eight amber sparks pop.", 360, False, "SFX-GP-008", "HAP-002", "P0", 256, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-008-seal-complete", "Pulse Seal", "Final required pip lights", "Seal expands 4 percent with a gold-mint ring, both pips glow and a check notch appears.", 440, False, "SFX-GP-009", "HAP-002", "P0", 256, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-009-echo-source-idle", "Echo Source", "Dormant echo source on screen", "Golden echo spiral turns slowly; a soft ring breathes around the source.", 2600, True, "None", "None", "P2", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-010-echo-capture", "Echo Source and Bobo", "Echo captured on impact", "Source spiral lifts into a ribbon and curls into Bobo's orbit ring; source settles drained.", 520, False, "SFX-GP-011", "HAP-002", "P0", 512, 512, 10, 5, "SCR-GAME-01"),
    ("ANM-GP-011-echo-drained", "Echo Source", "Source already captured", "Source relaxes into a calm drained pose; spiral dims to a faint outline.", 280, False, "SFX-GP-023", "None", "P2", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-012-cradle-idle", "Echo Cradle", "Bobo near cradle with matching echo", "Cradle spiral brightens and a small arrow orbits once.", 1500, True, "None", "None", "P2", 320, 192, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-013-cradle-replay", "Echo Cradle", "Launch Echo replayed", "Cradle cups spring up 4 px, golden ring expands and Bobo launches on the stored vector.", 380, False, "SFX-GP-014", "HAP-002", "P0", 320, 192, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-014-socket-replay", "Echo Socket", "Mechanism Echo replayed", "Socket ring spins once; mint spiral travels along the cable to the linked rotor.", 500, False, "SFX-GP-016", "HAP-002", "P0", 512, 512, 10, 5, "SCR-GAME-01"),
    ("ANM-GP-015-rotor-turn", "Rotor Gate", "Rotor hit or mechanism replay", "Gate rotates 90 degrees with a soft spring overshoot and settles; mint indicators blink once.", 520, False, "SFX-GP-017", "HAP-002", "P0", 512, 512, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-016-bridge-extend", "Spring Bridge", "Linked rotor opens path", "Bridge coil stretches from retracted to extended with a gentle bounce; flowers pop open.", 700, False, "SFX-GP-018", "HAP-002", "P0", 1024, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-017-goal-idle", "Goal Well", "Seals still incomplete", "Well glow breathes slowly; comet-tail motif dim.", 2400, True, "None", "None", "P2", 384, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-018-goal-active", "Goal Well", "All required seals lit", "Well blooms gold and mint, a welcoming ring rises and a soft upward beam appears.", 620, False, "SFX-GP-020", "HAP-002", "P0", 384, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-019-mote-idle", "Memory Mote", "Optional mote not yet collected", "Mote bobs 3 px and its petal wings flutter slowly; halo breathes.", 1800, True, "None", "None", "P2", 128, 128, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-020-mote-collect", "Memory Mote", "Bobo passes through mote", "Mote opens into a four-point star and a golden spiral ribbon, then flies toward the Echo Log icon.", 460, False, "SFX-GP-019", "HAP-002", "P1", 256, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-021-compound-fuse", "Echo Cradle and Echo Ring", "Two launch echoes fused", "Two gold tokens orbit into each other, lock with a mint bridge and form one compound token.", 560, False, "SFX-GP-015", "HAP-002", "P0", 512, 512, 10, 5, "SCR-GAME-01, SCR-ECHO-01"),
    ("ANM-GP-022-void-recall", "Bobo and void edge", "Bobo leaves play bounds or exceeds 8 s flight", "A calm teal-cream swirl gathers Bobo and carries him back to the last perch; no harsh flash.", 420, False, "SFX-GP-021", "None", "P0", 512, 512, 8, 4, "SCR-GAME-01"),
]
for id, target, trigger, desc, dur, loop, sound, haptic, prio, fw, fh, frames, cols, used in GP_SPECS:
    add(A(id, "gameplay", target, trigger, desc, dur, "ease-in-out sine" if loop else "ease-out back", loop, "sprite/particles",
          "Retarget from current state; final pose always matches domain state; never blocks input longer than 120 ms.",
          "Static state swap plus icon/outline change; no motion, overshoot or particles.", sound, haptic, prio, fw, fh, frames, cols, used))

# ------------------------------------------------------------------ VFX and colour-combo animations
VFX_SPECS = [
    ("ANM-VFX-001-step1", "Colour-combo step 1 spark", "Valid hit, aim tick or first seal pip", "Four amber rings (#FFD27A / #FFF0B8) expand from the contact point in a 40 px radius.", 120, "SFX-GP-010", "HAP-001", "P1"),
    ("ANM-VFX-002-step2", "Colour-combo step 2 skip", "Seal lit or clean material bounce", "Double gold-orange ring (#FFB85C / #FFE0A0) with eight sparks appears at the seal or bounce.", 180, "SFX-GP-008", "HAP-001", "P1"),
    ("ANM-VFX-003-step3", "Colour-combo step 3 chain", "Two or more seals in one shot or multi-hit seal", "Twelve tangerine petals (#FF9A55 / #FFD08A) spiral once around Bobo and the last seal.", 240, "SFX-GP-009", "HAP-002", "P1"),
    ("ANM-VFX-004-step4", "Colour-combo step 4 echo bloom", "Echo capture, replay or compound fuse", "Coral-rose spiral ribbon with a ring of petals (#F27863 / #FFC2A0) blooms behind Bobo.", 320, "SFX-GP-011", "HAP-002", "P1"),
    ("ANM-VFX-005-step5", "Colour-combo step 5 payoff", "Level solved card appears", "Rose-magenta full ring burst with 24 petals and check-medallion halo (#E85575 / #FFF0C2); no full-screen flash.", 900, "SFX-WIN-001", "HAP-003", "P0"),
    ("ANM-VFX-006-step6", "Colour-combo step 6 dawn", "Restoration milestone or ending", "Dawn-gold motes (#FFD36A / #FFF8DC) and a concentric halo around the restored landmark or ending card.", 1400, "SFX-WORLD-001", "HAP-003", "P1"),
    ("ANM-VFX-007-echo-capture", "Echo capture ribbon", "Echo captured", "Gold spiral ribbon curls from the source into Bobo's orbit ring with six mint beads.", 480, "SFX-GP-011", "HAP-002", "P0"),
    ("ANM-VFX-008-echo-replay", "Echo replay ring", "Launch Echo replayed from a cradle", "Thin gold ring expands from the cradle with an outward chevron and short speed lines.", 360, "SFX-GP-014", "HAP-002", "P0"),
    ("ANM-VFX-009-mote", "Memory Mote sparkle", "Optional mote collected", "Four-point gold star and two cream petals burst, then spiral toward the Echo Log icon.", 300, "SFX-GP-019", "HAP-002", "P1"),
    ("ANM-VFX-010-void", "Void recall swirl", "Bobo recalled from void or 8 s flight", "Teal and cream swirl gathers gently at Bobo's position and fades into the perch marker.", 400, "SFX-GP-021", "None", "P1"),
    ("ANM-VFX-011-rubber-impact", "Rubber impact puff", "Bounce on rubber", "Coral chevron arcs pop outward from the contact normal, 8 tiny cream dots.", 160, "SFX-GP-004", "HAP-001", "P1"),
    ("ANM-VFX-012-stone-impact", "Stone impact puff", "Bounce on stone", "Slate hexagon chips and a cream dust puff spread softly from contact.", 180, "SFX-GP-005", "HAP-001", "P1"),
    ("ANM-VFX-013-ice-impact", "Ice impact puff", "Bounce on ice", "Pale sky-blue diamond shards skate along the surface tangent and fade.", 180, "SFX-GP-006", "HAP-001", "P1"),
    ("ANM-VFX-014-membrane-impact", "Membrane impact puff", "Bounce on membrane", "Two mint rings expand from the stretch point with a faint gold tension sparkle.", 190, "SFX-GP-007", "HAP-001", "P1"),
]
for id, target, trigger, desc, dur, sound, haptic, prio in VFX_SPECS:
    add(A(id, "vfx", target, trigger, desc, dur, "ease-out cubic", False, "VFX/particles",
          "Fade out in 120 ms on retarget; never blocks input; particle pool caps at 200.",
          "Static icon, outline or text feedback; hide particle burst, glow flash and scale pulse.",
          sound, haptic, prio, 256, 256, 8, 4, "SCR-GAME-01, SCR-SOLVED-01, SCR-MAP-01"))

# ------------------------------------------------------------------ UI
def ui_rows(prefix, target, fw, fh, frames, cols, specs, used_in="All screens"):
    for suffix, trigger, desc, dur, sound, reduced in specs:
        loop = suffix in {"idle", "node-idle", "focus-ring", "spinner", "breathe"}
        add(A(f"{prefix}-{suffix}", "ui", target, trigger, desc, dur, "ease-out cubic", loop, "UI sprite sheet",
              "Retarget from current state; final state always matches actual UI state.", reduced, sound, "None", "P1", fw, fh, frames, cols, used_in))


ui_rows("ANM-UI-001", "Primary button", 256, 128, 6, 3, [
    ("idle", "Button resting", "Subtle 2 px highlight drift on the top-left bevel; shadow static.", 2400, "None", "No drift; static raised button."),
    ("hover", "Mouse hover", "Button lifts 2 px and highlight brightens 8 percent; shadow grows 1 px.", 160, "SFX-UI-001", "Static hover fill and border change only."),
    ("focus", "Keyboard or gamepad focus", "4 px #7FD3FF outer ring plus 2 px cream inner ring; button lifts 2 px.", 160, "SFX-UI-001", "Static focus ring; no lift."),
    ("pressed", "Press down", "Face translates down 8 px, highlight dims 10 percent, shadow shrinks 50 percent.", 70, "SFX-UI-001", "Static pressed fill and 8 px down offset."),
    ("released", "Release and spring back", "Face returns up 8 px with 2 px overshoot and settles.", 180, "SFX-UI-001", "Instant return to idle or hover pose."),
    ("disabled", "Unavailable action", "Desaturated teal with lock glyph; no motion; clearly inactive.", 1, "SFX-UI-010", "Static disabled state."),
    ("success", "Action succeeded", "Cream top-bevel flash once and small check badge pops 2 px.", 240, "SFX-UI-004", "Static check badge, no pop or flash."),
], "SCR-MENU-01, SCR-SETTINGS-01, modals")

ui_rows("ANM-UI-002", "Secondary button", 256, 128, 6, 3, [
    ("idle", "Button resting", "Coral face with gentle inner highlight, raised 6 px.", 2600, "None", "Static raised button."),
    ("hover", "Mouse hover", "Lifts 2 px; highlight brightens 8 percent.", 160, "SFX-UI-002", "Static hover border and fill change."),
    ("focus", "Focus", "4 px focus ring and 2 px cream inner ring; lifts 2 px.", 160, "SFX-UI-002", "Static focus ring."),
    ("pressed", "Press down", "Face moves down 6 px; shadow shrinks; highlight dims.", 70, "SFX-UI-002", "Static pressed fill and offset."),
    ("released", "Release and spring back", "Face returns up 6 px with 2 px overshoot.", 170, "SFX-UI-002", "Instant return to idle."),
    ("disabled", "Disabled", "Desaturated coral with lock glyph.", 1, "SFX-UI-010", "Static disabled state."),
], "SCR-MENU-01, SCR-SETTINGS-01, modals")

ui_rows("ANM-UI-003", "Icon button", 128, 128, 6, 3, [
    ("idle", "Resting", "64 px cream medallion with subtle highlight; tooltip on hover.", 2600, "None", "Static raised icon."),
    ("hover", "Hover", "Lifts 2 px and brightens highlight; tooltip fades in 120 ms.", 150, "SFX-UI-001", "Static hover fill and tooltip."),
    ("focus", "Focus", "Double focus ring appears; tooltip shown.", 150, "SFX-UI-001", "Static focus ring."),
    ("pressed", "Pressed", "Moves down 6 px; shadow shrinks.", 70, "SFX-UI-001", "Static pressed offset."),
    ("disabled", "Disabled", "Desaturated with lock glyph.", 1, "SFX-UI-010", "Static disabled state."),
], "SCR-GAME-01 HUD, SCR-MENU-01")

ui_rows("ANM-UI-004", "Card / list row", 384, 192, 6, 3, [
    ("card-in", "Card appears", "Card rises 12 px and fades in with shadow settling.", 160, "SFX-UI-004", "Fade in 120 ms; no rise."),
    ("card-out", "Card closes", "Card fades and lowers 8 px over 140 ms.", 140, "SFX-UI-002", "Fade out 100 ms."),
    ("card-select", "Row or card selected", "Card lifts 3 px, gets focus border and check badge; content does not move.", 160, "SFX-UI-001", "Static border and check badge."),
], "SCR-ECHO-LOG-01, SCR-LEVEL-INTRO-01, SCR-GAME-01")

ui_rows("ANM-UI-005", "Modal / panel", 512, 512, 6, 3, [
    ("panel-in", "Side panel opens", "Panel slides in 24 px and fades with shadow settling.", 200, "SFX-UI-002", "Fade in; no slide."),
    ("panel-out", "Side panel closes", "Panel fades out over 140 ms.", 140, "SFX-UI-002", "Instant close."),
    ("modal-in", "Modal opens", "Modal scales 0.97 to 1.0 without bounce and fades over 220 ms; background dims to 60 percent.", 220, "SFX-UI-002", "Fade and dim; no scale."),
    ("modal-out", "Modal closes", "Modal fades over 140 ms and dim lifts.", 140, "SFX-UI-002", "Instant close."),
    ("toast-in", "Toast appears", "Toast slides down 12 px and fades in at top-right; does not block input.", 200, "SFX-UI-004", "Static toast appears for 4 s; no slide."),
    ("toast-out", "Toast dismisses", "Toast fades out over 160 ms.", 160, "SFX-UI-004", "Instant hide."),
], "SCR-LEVEL-INTRO-01, SCR-PAUSE-01, SCR-SETTINGS-01, SCR-SYSTEM-01, SCR-RETRY-01")

ui_rows("ANM-UI-006", "Tab", 256, 128, 6, 3, [
    ("tab-select", "Tab selected", "Selected underline slides to new tab over 160 ms; content cross-fades 120 ms.", 160, "SFX-UI-008", "Instant tab select and content swap."),
], "SCR-SETTINGS-01, SCR-ECHO-LOG-01")

ui_rows("ANM-UI-007", "Toggle", 256, 128, 6, 3, [
    ("toggle-on", "Toggle switched on", "Knob slides right 44 px over 120 ms; check glyph fades in; On label appears.", 120, "SFX-UI-006", "Instant on state."),
    ("toggle-off", "Toggle switched off", "Knob slides left 44 px; cross glyph fades in; Off label appears.", 120, "SFX-UI-006", "Instant off state."),
], "SCR-SETTINGS-01")

ui_rows("ANM-UI-008", "Slider", 256, 128, 6, 3, [
    ("slider-step", "Slider value changes", "Thumb moves to 5 percent step; track fills; tick snaps.", 80, "SFX-UI-007", "Instant value redraw."),
], "SCR-SETTINGS-01")

ui_rows("ANM-UI-009", "Map nodes and paths", 192, 192, 6, 3, [
    ("node-idle", "Available node resting", "Medallion highlight drifts gently; unlock condition text static.", 2600, "None", "Static node."),
    ("node-locked", "Locked node selected", "Lock glyph shown; one gentle horizontal nudge 2 px twice; no colour-only state.", 300, "SFX-UI-010", "Static lock glyph and text; no nudge."),
    ("node-unlock", "Node becomes available", "Medallion rises 6 px and icon swaps; eight gold sparks.", 420, "SFX-UI-004", "Instant state swap and check/arc icon."),
    ("path-draw", "Chapter path connects", "Gold rail path draws from previous node to next over 600 ms.", 600, "SFX-UI-008", "Path appears fully drawn instantly."),
    ("avatar-move", "Focus moves to node", "Small Bobo medallion hops along the rail to focused node.", 420, "SFX-UI-001", "Avatar appears at focused node instantly."),
], "SCR-MAP-01")

ui_rows("ANM-UI-010", "Echo Ring HUD", 320, 160, 6, 3, [
    ("token-in", "Echo token captured", "New token slides into the next dashed slot with a 3 px pop and gold ring.", 320, "SFX-GP-011", "Instant token appears; static slot count."),
    ("token-spend", "Echo token spent", "Token shrinks to a dot, ring closes and slot becomes dashed.", 260, "SFX-GP-014", "Instant token removed."),
    ("full-pulse", "Ring becomes full", "Both slots pulse once with a soft gold outline; no shake.", 300, "SFX-UI-004", "Static full ring and numeric 2/2."),
    ("compound-ready", "Two launch echoes held", "Mint linked-ring glyph fades in between the two tokens.", 320, "SFX-UI-005", "Static linked-ring glyph and label."),
], "SCR-GAME-01")

ui_rows("ANM-UI-011", "Echo Wheel", 640, 480, 6, 3, [
    ("wheel-open", "Echo Wheel opens", "Wheel fades in and tokens slide to bays; background dims to 65 percent; focus lands on first token.", 220, "SFX-GP-012", "Fade in and dim; no slide."),
    ("wheel-select", "Token selected", "Selected bay lifts 4 px with gold halo; detail text updates.", 160, "SFX-GP-013", "Static selected border and detail text."),
    ("fuse-valid", "Two compatible launch echoes selected", "Mint ring closes around both bays and a check appears at centre.", 220, "SFX-UI-005", "Static mint ring and check."),
    ("fuse-invalid", "Selection cannot fuse", "Coral ring appears at centre with cross; brief 2 px nudge; reason text shown.", 220, "SFX-GP-022", "Static cross and reason text; no nudge."),
    ("wheel-close", "Echo Wheel closes", "Wheel fades out over 140 ms and input returns to gameplay.", 140, "SFX-UI-002", "Instant close."),
], "SCR-ECHO-01")

ui_rows("ANM-UI-012", "Gameplay HUD", 384, 96, 6, 3, [
    ("shots-update", "Shot spent or restored on reset", "Shot pip changes state with a 2 px tick; numeric shots remaining updates.", 180, "SFX-UI-011", "Instant pip and number update."),
    ("star-fill", "Star condition reached on solved card", "Star fills from outline to gold over 260 ms with a small check notch.", 260, "SFX-UI-011", "Instant filled star."),
    ("objective-check", "Required seal completed", "Objective row check draws and row highlight fades.", 240, "SFX-GP-009", "Instant check and row state."),
], "SCR-GAME-01, SCR-SOLVED-01")

ui_rows("ANM-UI-013", "Hint panel", 512, 512, 6, 3, [
    ("hint-in", "Hint opens", "Panel slides in 24 px from right and fades; target ring starts simultaneously.", 180, "SFX-UI-003", "Fade or instant appear; no slide."),
    ("hint-out", "Hint closes", "Panel slides out 18 px and fades; target ring fades.", 140, "SFX-UI-002", "Instant close."),
    ("target-ring", "Hint target highlighted", "Double ring pulses between 92 and 100 percent scale over 900 ms; label beside it.", 900, "SFX-UI-003", "Static ring and label; no pulse."),
], "SCR-HINT-01")

ui_rows("ANM-UI-014", "Story overlay", 512, 192, 6, 3, [
    ("story-in", "Story beat starts", "Letterbox bars close over 180 ms; banner rises 16 px; portrait fades in.", 280, "SFX-UI-005", "Instant banner and fade; no rise."),
    ("story-out", "Story beat closes", "Bars open and text fades over 180 ms.", 180, "SFX-UI-002", "Instant close."),
    ("story-advance", "Advance line", "Current line fades 60 ms and next line fades in over 90 ms.", 150, "SFX-UI-005", "Instant text swap."),
    ("story-skip", "Skip story beat", "Banner fades out over 140 ms; beat marked seen.", 140, "SFX-UI-014", "Instant close."),
], "SCR-STORY-01")

ui_rows("ANM-UI-015", "Solved card", 512, 512, 8, 4, [
    ("solved-in", "Level solved", "Card rises 24 px and fades in; medallion check draws; stats count up; confetti VFX runs separately.", 420, "SFX-WIN-001", "Static card with final numbers and check medallion; no rise or confetti."),
    ("stars-count", "Star results reveal", "Stars fill one by one, 180 ms apart, each with a small check notch; numbers settle.", 540, "SFX-UI-011", "All stars appear at final state; no stagger."),
    ("count-up", "Stats count up", "Shots used and Memory Echoes count up visibly over 300 ms without flashing.", 300, "SFX-UI-011", "Numbers jump to final value."),
], "SCR-SOLVED-01")

ui_rows("ANM-UI-016", "Retry card", 512, 512, 6, 3, [
    ("retry-in", "Out of shots or recall ends attempt", "Card fades in over 240 ms; Bobo comet icon eases upright; no shake or red flash.", 240, "SFX-WIN-002", "Instant card and static upright icon."),
    ("retry-out", "Retry selected", "Card fades over 140 ms while level resets underneath.", 140, "SFX-UI-002", "Instant close."),
], "SCR-RETRY-01")

ui_rows("ANM-UI-017", "Tutorial overlay", 192, 192, 4, 2, [
    ("hand-point", "Tutorial points at a control", "Hand pointer floats 4 px toward target and back over 800 ms.", 800, "SFX-UI-003", "Static hand pointer and target ring."),
    ("arrow-bounce", "Tutorial shows launch direction", "Dotted gold arrow bounces 6 px along its shaft.", 600, "SFX-GP-001", "Static dotted arrow."),
    ("wrong-nudge", "Wrong tutorial input", "Hand nudges 6 px toward the correct control and returns; one soft hint tick.", 360, "SFX-UI-003", "Static arrow plus text hint."),
    ("focus-ring", "Tutorial highlight active", "Ring pulses between 92 and 100 percent scale over 900 ms; label beside it.", 900, "SFX-UI-005", "Static ring plus label; no pulse."),
], "SCR-GAME-01 tutorial overlays")

ui_rows("ANM-UI-018", "Chapter and restoration caption", 512, 192, 6, 3, [
    ("chapter-card", "Chapter card opens", "Chapter title card fades in with a 10 px rise and gold rule drawing left to right.", 420, "SFX-UI-012", "Static title card and rule."),
    ("restore-caption", "Restoration caption appears", "Small cream caption pill fades in at lower-left for 2.4 s; no blocking input.", 240, "SFX-UI-004", "Static caption for 2.4 s; no fade or slide."),
], "SCR-MAP-01, SCR-GAME-01, SCR-EPILOGUE-01")

ui_rows("ANM-UI-019", "Screen transitions", 512, 288, 6, 3, [
    ("logo-in", "Splash logo appears", "Logo rises 10 px and fades in over 400 ms with a soft gold glow sweep.", 400, "MUS-013-main", "Static logo fade-in."),
    ("fade-in", "Screen becomes active", "Screen fades from 0 to 100 percent over 300 ms.", 300, "SFX-UI-009", "Instant fade 100 ms."),
    ("fade-out", "Screen leaves", "Screen fades to background over 220 ms.", 220, "SFX-UI-009", "Instant cut or fade 80 ms."),
    ("spinner", "Loading", "Small golden comet orbit spinner turns 360 degrees over 1200 ms; caption static.", 1200, "SFX-UI-009", "Static orbit icon plus Loading text."),
    ("breathe", "Splash idle", "Soft cloud glow breathes in opacity 80 to 100 percent over 2400 ms loop.", 2400, "MUS-013-main", "Static splash background."),
], "SCR-SPLASH-01, screen transitions")

ui_rows("ANM-UI-020", "Choice card", 512, 640, 6, 3, [
    ("choice-in", "Choice screen opens", "Two cards rise staggered 60 ms apart and settle.", 320, "SFX-UI-012", "Fade in; no stagger or rise."),
    ("choice-select", "Card selected", "Selected card lifts 6 px, check badge pops 2 px and border glows.", 180, "SFX-UI-012", "Static selected border and check; no lift."),
    ("choice-confirm", "Choice confirmed", "Selected card settles 2 px and a gold check stamp appears.", 360, "SFX-UI-012", "Static stamp; no scale."),
], "SCR-CHOICE-01")

ui_rows("ANM-UI-021", "Pause panel", 512, 512, 6, 3, [
    ("pause-in", "Pause opens", "Panel slides in 24 px and fades; background dims to 55 percent; focus moves to Resume.", 200, "SFX-UI-013", "Fade panel; no slide."),
    ("pause-out", "Pause closes", "Panel fades over 160 ms; dim lifts; focus returns to prior control.", 160, "SFX-UI-002", "Instant close."),
], "SCR-PAUSE-01")

ui_rows("ANM-UI-022", "Settings controls", 256, 128, 6, 3, [
    ("setting-apply", "Setting changed", "Row check briefly pulses and value label updates; no full-screen effect.", 180, "SFX-UI-006", "Instant value update and check."),
], "SCR-SETTINGS-01")

if __name__ == "__main__":
    print(len(ANIMS), "animations")
