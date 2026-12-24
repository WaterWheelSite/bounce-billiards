"""Narrative specification data for Bounce Billiards — The Last Rebound."""

CAST = [
    {"id": "CH-01", "name": "Bobo", "role": "Protagonist / living comet",
     "want": "Bobo wants to set Rebound bouncing again, but does not yet know how to share a load.",
     "flaw": "Rushes to fix everything alone and treats every problem as a shot to take.",
     "change": "Learns to pause, listen to older motions and let Nim and Pell carry part of the next bounce.",
     "personality": "Curious, brave, bouncy, kind, a little impulsive.",
     "visual": "Round glossy deep-teal living comet with a warm gold core, bright cream eyes, mint freckles, ribbon tail with three beads and a faint golden orbit ring.",
     "behaviour": "Hops when happy, squashes on every bounce, leans toward what interests him, curls tail when unsure.",
     "sound": "Marimba pops, round hums, spring boings, bright two-note chirps."},
    {"id": "CH-02", "name": "Nim", "role": "Guide / switchyard tinkerer",
     "want": "Nim wants everyone to stay safe, but believes she must control the network to do it.",
     "flaw": "Confuses caution with control and made the huge decision to shut down the Pulse alone.",
     "change": "Admits what she did, shares the choice with Bobo and helps design a bounded rhythm instead of a locked switch.",
     "personality": "Practical, warm, dryly funny, protective, quietly guilt-prone.",
     "visual": "1.4 m tinkerer with warm brown skin, cropped dark hair, brass goggles, ochre jumpsuit, teal scarf and a copper coil tail.",
     "behaviour": "Adjusts goggles, taps her satchel, points out mechanisms, tail springs when relaxed.",
     "sound": "Warm reed-like hums, copper spring ticks, short wordless phrase."},
    {"id": "CH-03", "name": "Pell", "role": "Springling child / canyon friend",
     "want": "Pell wants to leap the canyon again and bring movement back to Driftfall, but freezes after one miss.",
     "flaw": "Thinks a failed jump means they have forgotten how to bounce forever.",
     "change": "Learns that a missed bounce is information, not failure, and takes a joyful leap at the canyon's waking.",
     "personality": "Bright, hopeful, a little impatient, openly affectionate.",
     "visual": "0.9 m round Springling child with mint elastic body, long coral-tipped ribbon ears, sky-blue patched jumper and coral satchel.",
     "behaviour": "Bounces on elastic feet, ears lift when excited, sits low then looks up when unsure, cheers with both arms raised.",
     "sound": "Breathy flute-like tones, light bells, short wordless giggle, tiny foot pats."},
    {"id": "CH-04", "name": "The Pulse Warden", "role": "Ancient guardian of the First Table",
     "want": "The Warden wants the world to stay safe, but treats the old Last Rebound rule as sacred even after the world changed.",
     "flaw": "Believes care means keeping the key away from everyone, including itself.",
     "change": "Asks Bobo and Nim what they choose, then accepts a shared rhythm and stays awake as a living governor.",
     "personality": "Gentle, formal, patient, curious, quietly lonely.",
     "visual": "2.6 m guardian with cream-and-brass crescent head, soft gold eyes, glass orb chest, copper cable cloak and moss at one shoulder.",
     "behaviour": "Orb pulses once per phrase, long brass hand opens toward choices, crescent head bows when listening.",
     "sound": "Deep soft orb hum, slow brass bell-tone phrases, warm rising tone when waking."},
]

BEATS = [
    {"id": "STB-001", "location": "SCR-STORY-01 before LVL-01-01", "speaker": "Nim", "line1": "Bobo wakes in the quiet station. No hum. No bounce.", "line2": "A small voice calls out: 'Careful, the floor forgot how to move.'", "purpose": "Hook and mystery plant", "pair": "Tutorial setup", "beat": "Hook"},
    {"id": "STB-002", "location": "SCR-STORY-01 after LVL-01-01", "speaker": "Nim", "line1": "Not bad, little comet. One hit, one answer.", "line2": "The Pulse used to travel like that, everywhere at once.", "purpose": "Name the Pulse and link bounce to the world", "pair": "Tutorial afterglow", "beat": "Rising action"},
    {"id": "STB-003", "location": "SCR-STORY-01 after LVL-01-02", "speaker": "Nim", "line1": "This station remembers. That is the problem.", "line2": "Every bounce leaves a trace. Some traces are still awake.", "purpose": "Plant the memory theme and Nim's discomfort", "pair": "RESTORE-01 afterglow", "beat": "Rising action"},
    {"id": "STB-004", "location": "SCR-STORY-01 before LVL-01-04", "speaker": "Nim", "line1": "The heart lamp is cold. Tap the membrane and wake it.", "line2": "If the station breathes, the islands might hear.", "purpose": "Motivate the station heart and rotor", "pair": "Pre-story setup", "beat": "Rising action"},
    {"id": "STB-005", "location": "SCR-STORY-01 after LVL-01-04", "speaker": "Bobo / Nim", "line1": "The line is humming again!", "line2": "Nim: Only here. The rest of Rebound is holding its breath.", "purpose": "Chapter 1 closure and wider stakes", "pair": "Chapter-end beat", "beat": "Chapter close"},
    {"id": "STB-006", "location": "SCR-STORY-01 before LVL-02-01", "speaker": "Pell / Nim", "line1": "I used to jump that gap. Now my feet forget.", "line2": "Nim: Bobo can carry a motion that someone else left behind.", "purpose": "Introduce Pell and the Echo mechanic", "pair": "Chapter 2 opening", "beat": "Rising action"},
    {"id": "STB-007", "location": "SCR-STORY-01 after LVL-02-01", "speaker": "Pell / Bobo", "line1": "You crossed! How did you know the way?", "line2": "Bobo: The canyon remembered. I just listened.", "purpose": "Reinforce listening over forcing", "pair": "First echo afterglow", "beat": "Rising action"},
    {"id": "STB-008", "location": "SCR-STORY-01 after LVL-02-02", "speaker": "Nim / Pell", "line1": "Two echoes, two choices. Do not spend them both at once.", "line2": "Pell: Or do! Then we will see what happens!", "purpose": "Playful choice framing and voice contrast", "pair": "RESTORE-03 afterglow", "beat": "Rising action"},
    {"id": "STB-009", "location": "SCR-STORY-01 after LVL-02-03", "speaker": "Pell / Nim", "line1": "The old rotor turned! It has not moved since I was small.", "line2": "Nim: Machines keep their last job. Sometimes that is enough.", "purpose": "Show mechanism echoes restore the world", "pair": "Mechanism afterglow", "beat": "Rising action"},
    {"id": "STB-010", "location": "SCR-STORY-01 before LVL-02-04", "speaker": "Pell / Bobo", "line1": "If the canyon wakes, maybe everyone remembers how to move.", "line2": "Bobo: Then let us give it a good reason to try.", "purpose": "Hope before the chapter climax", "pair": "Pre-story setup", "beat": "Rising action"},
    {"id": "STB-011", "location": "SCR-STORY-01 after LVL-02-04", "speaker": "Pell / Nim", "line1": "I jumped! I really jumped!", "line2": "Nim: The network is waking. And it is wider than I told you.", "purpose": "Joy plus first clear hint of Nim's secret", "pair": "Chapter-end beat", "beat": "Chapter close"},
    {"id": "STB-012", "location": "SCR-STORY-01 on entering CHAP-03", "speaker": "Nim / Bobo", "line1": "I know why the Pulse stopped. I was the one who switched it off.", "line2": "Bobo: You stopped the whole world?", "purpose": "Midpoint reveal: Nim disconnected the network", "pair": "Reframes Chapter 1-2", "beat": "Midpoint twist"},
    {"id": "STB-013", "location": "SCR-STORY-01 before LVL-03-01", "speaker": "Nim / Bobo", "line1": "A leap is a vector. Two echoes can add up to a new one.", "line2": "Bobo: Two memories, one bounce. I like it.", "purpose": "Teach the Compound Echo idea in story", "pair": "Chapter 3 opening", "beat": "Rising action"},
    {"id": "STB-014", "location": "SCR-STORY-01 after LVL-03-01", "speaker": "Nim / Bobo", "line1": "At full flow, the old network looped back on itself.", "line2": "Bobo: Like a ball that never stops bouncing.", "purpose": "Explain the Endless Rebound simply", "pair": "Compound afterglow", "beat": "Rising action"},
    {"id": "STB-015", "location": "SCR-STORY-01 after LVL-03-02", "speaker": "Nim / Bobo", "line1": "Every lap grew stronger. I could not find a safe place to stop it.", "line2": "Bobo: So you stopped everything instead.", "purpose": "Humanise Nim without absolving or shaming her", "pair": "RESTORE-05 afterglow", "beat": "Rising action"},
    {"id": "STB-016", "location": "SCR-STORY-01 after LVL-03-03", "speaker": "Nim / Bobo", "line1": "The Switchyard was built to set a limit.", "line2": "Bobo: Then let us set a better one, together.", "purpose": "Reframe the goal from restart to bounded restart", "pair": "Mechanism afterglow", "beat": "Rising action"},
    {"id": "STB-017", "location": "SCR-STORY-01 before LVL-03-04", "speaker": "Nim / Bobo", "line1": "If I am wrong, the Endless Rebound starts again.", "line2": "Bobo: Then we decide together what the last bounce should be.", "purpose": "Stakes and shared agency before the climax", "pair": "Pre-story setup", "beat": "Rising action"},
    {"id": "STB-018", "location": "SCR-STORY-01 after LVL-03-04", "speaker": "Warden echo / Nim", "line1": "Warden's echo: The table waits for hands that share the weight.", "line2": "Nim: That is our cue. The First Table is above the clouds.", "purpose": "Chapter 3 closure and invitation to the finale", "pair": "RESTORE-06 afterglow", "beat": "Chapter close"},
    {"id": "STB-019", "location": "SCR-STORY-01 before LVL-04-01", "speaker": "Warden / Bobo", "line1": "You carry many motions, little comet.", "line2": "Bobo: And I am learning who to share them with.", "purpose": "Chapter 4 opening and relationship warmth", "pair": "Pre-story setup", "beat": "Rising action"},
    {"id": "STB-020", "location": "SCR-STORY-01 after LVL-04-01", "speaker": "Warden / Nim", "line1": "Full Pulse restores every island. It also wakes the old loop.", "line2": "Nim: So we do not guess. We measure.", "purpose": "State both outcomes honestly without doom", "pair": "Calibration afterglow", "beat": "Rising action"},
    {"id": "STB-021", "location": "SCR-STORY-01 after LVL-04-02", "speaker": "Pell / Bobo", "line1": "The rings are singing! Can you hear them?", "line2": "Bobo: Yes. They sound like a heartbeat.", "purpose": "Awe and warmth before the final mastery test", "pair": "RESTORE-07 afterglow", "beat": "Rising action"},
    {"id": "STB-022", "location": "SCR-STORY-01 before LVL-04-03", "speaker": "Warden / Bobo", "line1": "I kept the Last Rebound because I feared what I could not control.", "line2": "Bobo: Maybe care matters more than control.", "purpose": "Warden's flaw and change begin", "pair": "Pre-story setup", "beat": "Rising action"},
    {"id": "STB-023", "location": "SCR-STORY-01 after LVL-04-03", "speaker": "Warden / Nim", "line1": "One final shot will set the table's rule.", "line2": "Nim: Whatever you choose, we choose it together.", "purpose": "Set up the final choice as shared", "pair": "Expert afterglow", "beat": "Climax setup"},
    {"id": "STB-024", "location": "SCR-STORY-01 before LVL-04-04 and SCR-CHOICE-01", "speaker": "Warden / Bobo", "line1": "Open the Pulse, or set the Bounded Pulse.", "line2": "Bobo: Whatever bounces next, nobody carries it alone.", "purpose": "Open the final choice with dignity for both options", "pair": "Finale opening", "beat": "Climax"},
]

EPILOGUES = [
    {"id": "EPI-001", "ending": "ENDING-01", "title": "The Open Pulse", "choice": "Open the Pulse",
     "line1": "The Pulse floods every island at once. Rebound sings at full tilt.",
     "line2": "The Warden stays awake as its living governor, watching the first dawn.",
     "art": "AST-EPI-001", "summary": "All islands reconnect at full flow; the Warden remains awake as a living governor; Nim, Pell and Bobo watch a bright, windswept dawn."},
    {"id": "EPI-002", "ending": "ENDING-02", "title": "The Bounded Pulse", "choice": "Set the Bounded Pulse",
     "line1": "Bobo sets a rhythm the whole world can hold. Islands bounce back.",
     "line2": "The Last Rebound becomes a shared promise, not a locked door.",
     "art": "AST-EPI-002", "summary": "Bobo and Nim set a sustainable rhythm at the First Table; every island reconnects under a shared governor; the group watches a calm, golden dawn."},
]

MYSTERY_BOXES = [
    {"world": "CHAP-01 Kinetic Station", "question": "What stopped the Pulse?", "planted": "STB-001, STB-003", "recalled": "STB-005, STB-011", "answered": "STB-012"},
    {"world": "CHAP-02 Driftfall Canyon", "question": "Who is Nim, really?", "planted": "STB-006", "recalled": "STB-011", "answered": "STB-012, STB-016"},
    {"world": "CHAP-03 The Switchyard", "question": "Can the rebound be bounded?", "planted": "STB-013", "recalled": "STB-018", "answered": "STB-023, ENDING-01, ENDING-02"},
    {"world": "CHAP-04 The First Table", "question": "What will Bobo choose?", "planted": "STB-019", "recalled": "STB-023", "answered": "STB-024, EPI-001, EPI-002"},
]

RESTORATIONS = [
    {"id": "RESTORE-01", "after": "LVL-01-02", "chapter": "CHAP-01", "change": "Six station rail lamps warm from grey to amber; soft gold motes rise in Kinetic Station.", "art": "AST-WORLD-001", "anim": "ANM-WORLD-001", "sound": "SFX-WORLD-001"},
    {"id": "RESTORE-02", "after": "LVL-01-04", "chapter": "CHAP-01", "change": "The station heart lamp blooms gold, the launch rail glows coral and the beacon wakes; the CHAP-01 map is fully restored.", "art": "AST-WORLD-002", "anim": "ANM-WORLD-002", "sound": "SFX-WORLD-002"},
    {"id": "RESTORE-03", "after": "LVL-02-02", "chapter": "CHAP-02", "change": "A living bridge of mint vines and coral blossoms spans the canyon; Pell bounces again.", "art": "AST-WORLD-003", "anim": "ANM-WORLD-003", "sound": "SFX-WORLD-003"},
    {"id": "RESTORE-04", "after": "LVL-02-04", "chapter": "CHAP-02", "change": "Floating garden platforms bob awake, lanterns light and petals lift; the CHAP-02 map is fully restored.", "art": "AST-WORLD-004", "anim": "ANM-WORLD-004", "sound": "SFX-WORLD-004"},
    {"id": "RESTORE-05", "after": "LVL-03-02", "chapter": "CHAP-03", "change": "Copper loop rails slide into perfect arcs and mint indicator lights run in sequence.", "art": "AST-WORLD-005", "anim": "ANM-WORLD-005", "sound": "SFX-WORLD-005"},
    {"id": "RESTORE-06", "after": "LVL-03-04", "chapter": "CHAP-03", "change": "The great governor ring turns a quarter-step and its mint-gold lights bloom; the CHAP-03 map is fully restored.", "art": "AST-WORLD-006", "anim": "ANM-WORLD-006", "sound": "SFX-WORLD-006"},
    {"id": "RESTORE-07", "after": "LVL-04-02", "chapter": "CHAP-04", "change": "The colossal First Table outer rings bloom from pale gold to bright dawn gold; ivory petals drift across the sky.", "art": "AST-WORLD-007", "anim": "ANM-WORLD-007", "sound": "SFX-WORLD-007"},
    {"id": "RESTORE-08", "after": "LVL-04-04", "chapter": "CHAP-04", "change": "Four floating islands gather around the First Table and the sky opens to full rose-gold dawn; the CHAP-04 map is fully restored.", "art": "AST-WORLD-008", "anim": "ANM-WORLD-008", "sound": "SFX-WORLD-008"},
]

CHOICE_OPTIONS = [
    {"ending": "ENDING-01", "title": "Open the Pulse", "preview": "Restore every island at full flow. The Warden stays awake as a living governor.", "risk_note": "The table hums loudly; the old loop must be watched with care.", "epilogue": "EPI-001", "art": "AST-EPI-001"},
    {"ending": "ENDING-02", "title": "Set the Bounded Pulse", "preview": "Restore every island at a steady shared rhythm. The Last Rebound becomes a governor.", "risk_note": "The table hums gently; no island is left behind.", "epilogue": "EPI-002", "art": "AST-EPI-002"},
]

BEAT_BY_ID = {b["id"]: b for b in BEATS}
EPI_BY_ID = {e["id"]: e for e in EPILOGUES}
RESTORE_BY_ID = {r["id"]: r for r in RESTORATIONS}

if __name__ == "__main__":
    print(len(CAST), "cast;", len(BEATS), "beats;", len(EPILOGUES), "epilogues;", len(RESTORATIONS), "restorations")
    for b in BEATS:
        for k in ("line1", "line2"):
            if len(b[k]) > 72:
                print("TOO LONG", b["id"], k, len(b[k]), b[k])
    for e in EPILOGUES:
        for k in ("line1", "line2"):
            if len(e[k]) > 72:
                print("TOO LONG", e["id"], k, len(e[k]), e[k])
