#!/usr/bin/env python3
"""Verify every canonical level solution for Bounce Billiards at design-event level.

The check validates state transitions (echo ring, capture, replay, compound fuse, seals, bridges,
optional Memory Echoes, goal and par) against the bounce-level/1 data. Geometry is validated in
Unity physics tests during production (TC-LVL-004); this verifier proves the authored event plan
is internally consistent and reaches three-star conditions.
"""
from __future__ import annotations
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spec_levels import LEVELS, MEMORIES  # noqa: E402


def vector_mag(v):
    return math.hypot(v[0], v[1])


def compound_vector(v1, v2, vmax=16.0):
    vx = 0.5 * (v1[0] + v2[0])
    vy = 0.5 * (v1[1] + v2[1])
    mag = math.hypot(vx, vy)
    if mag > vmax:
        vx *= vmax / mag
        vy *= vmax / mag
    return [vx, vy]


def verify_level(level, memory_ids):
    errors = []
    lid = level["id"]
    nodes = set(level["nodes"])
    seals = {s["id"]: s for s in level["seals"]}
    sources = {s["id"]: s for s in level["sources"]}
    cradles = level["cradles"]
    sockets = {s["id"]: s for s in level["sockets"]}
    rotors = {r["id"]: r for r in level["rotors"]}
    bridges = {b["id"]: b["initiallyOpen"] for b in level["bridges"]}
    motes = {m["id"] for m in level["motes"]}
    shot_events = [e for e in level["canonicalSolution"] if e.get("action") != "replayMechanism"]

    if level["parShots"] != len(shot_events):
        errors.append(f"{lid}: parShots {level['parShots']} does not equal canonical shot count {len(shot_events)}")
    if level["shotLimit"] != level["parShots"] + 3:
        errors.append(f"{lid}: shotLimit must equal parShots + 3")
    if level["optionalEchoTotal"] != len(motes):
        errors.append(f"{lid}: optionalEchoTotal {level['optionalEchoTotal']} != mote count {len(motes)}")
    for m in motes:
        if m not in memory_ids:
            errors.append(f"{lid}: unknown Memory Echo {m}")
    if level["startNode"] not in nodes:
        errors.append(f"{lid}: startNode missing from nodes")
    if level["goalId"] not in nodes:
        errors.append(f"{lid}: goal node missing from nodes")
    if not seals:
        errors.append(f"{lid}: no seals")
    for s in seals.values():
        if s["hits"] not in (1, 2):
            errors.append(f"{lid}: seal {s['id']} hits must be 1 or 2")
        if s["material"] not in ("rubber", "stone", "ice", "membrane"):
            errors.append(f"{lid}: seal {s['id']} invalid material")
    for src in sources.values():
        if src["kind"] == "launch":
            v = src.get("vector")
            if not v or len(v) != 2:
                errors.append(f"{lid}: launch source {src['id']} missing vector")
            else:
                mag = vector_mag(v)
                if mag < 4.0 or mag > 16.0:
                    errors.append(f"{lid}: launch source {src['id']} vector magnitude {mag:.2f} outside [4,16]")
        elif src["kind"] != "mechanism":
            errors.append(f"{lid}: source {src['id']} unknown kind {src['kind']}")
    for c in cradles:
        if c["node"] not in nodes:
            errors.append(f"{lid}: cradle {c['id']} node {c['node']} unknown")
        if c["matches"] != "any" and c["matches"] not in sources:
            errors.append(f"{lid}: cradle {c['id']} matches unknown source {c['matches']}")
    for sock in sockets.values():
        if sock["node"] not in nodes:
            errors.append(f"{lid}: socket {sock['id']} node unknown")
        if sock["matches"] not in sources or sources[sock["matches"]]["kind"] != "mechanism":
            errors.append(f"{lid}: socket {sock['id']} must match a mechanism source")
        if sock["opens"] not in bridges:
            errors.append(f"{lid}: socket {sock['id']} opens unknown bridge {sock['opens']}")
    for r in rotors.values():
        if r["opens"] not in bridges:
            errors.append(f"{lid}: rotor {r['id']} opens unknown bridge {r['opens']}")

    ring = []
    drained = set()
    seal_hits = {sid: 0 for sid in seals}
    seal_done = set()
    collected = set()
    used_sockets = set()
    rotor_hit = set()
    goal_reached = False
    current = level["startNode"]
    shots = 0

    def capture(src_id, shot_no):
        if src_id not in sources:
            errors.append(f"{lid} shot {shot_no}: capture target {src_id} is not a source")
            return
        if src_id in drained:
            errors.append(f"{lid} shot {shot_no}: source {src_id} already drained")
            return
        if len(ring) >= 2:
            errors.append(f"{lid} shot {shot_no}: Echo Ring full, cannot capture {src_id}")
            return
        ring.append(src_id)
        drained.add(src_id)

    def open_bridge(bridge_id, shot_no):
        if bridge_id not in bridges:
            errors.append(f"{lid} shot {shot_no}: unknown bridge {bridge_id}")
            return
        bridges[bridge_id] = True

    for idx, ev in enumerate(level["canonicalSolution"], start=1):
        if ev.get("action") == "replayMechanism":
            sock_id = ev.get("at")
            echo_id = ev.get("echo")
            if goal_reached:
                errors.append(f"{lid}: mechanism replay after goal")
            if sock_id not in sockets:
                errors.append(f"{lid}: mechanism replay unknown socket {sock_id}")
                continue
            sock = sockets[sock_id]
            if current != sock["node"]:
                errors.append(f"{lid}: mechanism replay at {sock_id} requires current {sock['node']}, got {current}")
            if echo_id not in ring:
                errors.append(f"{lid}: mechanism replay echo {echo_id} not in ring {ring}")
                continue
            if sources.get(echo_id, {}).get("kind") != "mechanism":
                errors.append(f"{lid}: echo {echo_id} is not a mechanism echo")
            if sock["matches"] != echo_id:
                errors.append(f"{lid}: socket {sock_id} does not match echo {echo_id}")
            if sock_id in used_sockets:
                errors.append(f"{lid}: socket {sock_id} already used")
            ring.remove(echo_id)
            used_sockets.add(sock_id)
            open_bridge(sock["opens"], idx)
            continue

        shots += 1
        if goal_reached:
            errors.append(f"{lid} shot {shots}: shot after goal")
        if shots > level["shotLimit"]:
            errors.append(f"{lid} shot {shots}: exceeds shotLimit {level['shotLimit']}")
        frm = ev.get("from")
        if frm != current:
            errors.append(f"{lid} shot {shots}: launch from {frm} but Bobo rests at {current}")
        mode = ev.get("mode", "normal")
        if mode == "normal":
            if ev.get("echo") or ev.get("fuse"):
                errors.append(f"{lid} shot {shots}: normal shot must not carry echo or fuse")
            if not (0 <= ev.get("aimDeg", -1) <= 360):
                errors.append(f"{lid} shot {shots}: aimDeg out of range")
            if not (20 <= ev.get("powerPct", 0) <= 100):
                errors.append(f"{lid} shot {shots}: powerPct {ev.get('powerPct')} outside 20..100")
        elif mode == "echo":
            echo_id = ev.get("echo")
            if echo_id not in ring:
                errors.append(f"{lid} shot {shots}: echo {echo_id} not in ring {ring}")
            elif sources.get(echo_id, {}).get("kind") != "launch":
                errors.append(f"{lid} shot {shots}: echo {echo_id} is not a launch echo")
            elif not any(c["matches"] == echo_id and c["node"] == frm for c in cradles):
                errors.append(f"{lid} shot {shots}: no matching cradle for {echo_id} at {frm}")
            else:
                ring.remove(echo_id)
        elif mode == "compound":
            fuse = ev.get("fuse") or []
            if len(fuse) != 2 or fuse[0] == fuse[1]:
                errors.append(f"{lid} shot {shots}: compound requires two distinct echoes")
            else:
                for eid in fuse:
                    if eid not in ring:
                        errors.append(f"{lid} shot {shots}: fuse echo {eid} not in ring {ring}")
                    elif sources.get(eid, {}).get("kind") != "launch":
                        errors.append(f"{lid} shot {shots}: fuse echo {eid} is not a launch echo")
                if all(eid in ring for eid in fuse) and all(sources.get(eid, {}).get("kind") == "launch" for eid in fuse):
                    if not any(c["node"] == frm for c in cradles):
                        errors.append(f"{lid} shot {shots}: compound launch needs an Echo Cradle at {frm}")
                    cv = compound_vector(sources[fuse[0]]["vector"], sources[fuse[1]]["vector"])
                    mag = vector_mag(cv)
                    if mag < 4.0 or mag > 16.0:
                        errors.append(f"{lid} shot {shots}: compound vector {cv} magnitude {mag:.2f} outside [4,16]")
                    for eid in fuse:
                        ring.remove(eid)
        else:
            errors.append(f"{lid} shot {shots}: unknown mode {mode}")

        contacts = ev.get("contacts") or []
        if not contacts:
            errors.append(f"{lid} shot {shots}: canonical shot has no contacts")
        for cidx, con in enumerate(contacts):
            target = con.get("target")
            result = con.get("result")
            if result == "capture":
                capture(target, shots)
            elif result == "collect":
                if target not in motes:
                    errors.append(f"{lid} shot {shots}: collect target {target} is not a mote in this level")
                elif target in collected:
                    errors.append(f"{lid} shot {shots}: mote {target} collected twice")
                else:
                    collected.add(target)
            elif result == "hit":
                if target in seals:
                    seal_hits[target] += 1
                    if seal_hits[target] > seals[target]["hits"]:
                        errors.append(f"{lid} shot {shots}: seal {target} over-hit")
                    elif seal_hits[target] == seals[target]["hits"]:
                        seal_done.add(target)
                elif target in rotors:
                    rotor_hit.add(target)
                    open_bridge(rotors[target]["opens"], shots)
                else:
                    errors.append(f"{lid} shot {shots}: hit target {target} is neither seal nor rotor")
            elif result == "cross":
                if target not in bridges:
                    errors.append(f"{lid} shot {shots}: cross target {target} is not a bridge")
                elif not bridges[target]:
                    errors.append(f"{lid} shot {shots}: tried to cross closed bridge {target}")
            elif result == "goal":
                if target != level["goalId"]:
                    errors.append(f"{lid} shot {shots}: goal target {target} != {level['goalId']}")
                incomplete = [sid for sid in seals if sid not in seal_done]
                if incomplete:
                    errors.append(f"{lid} shot {shots}: goal reached before required seals complete: {incomplete}")
                if cidx != len(contacts) - 1:
                    errors.append(f"{lid} shot {shots}: goal must be the final contact")
                goal_reached = True
            else:
                errors.append(f"{lid} shot {shots}: unknown contact result {result}")

        rest = ev.get("restAt")
        if rest not in nodes:
            errors.append(f"{lid} shot {shots}: restAt {rest} not in nodes")
        else:
            current = rest
        if goal_reached and rest != level["goalId"]:
            errors.append(f"{lid} shot {shots}: goal shot must rest at goal node")

    if not goal_reached:
        errors.append(f"{lid}: canonical solution never reaches the Goal Well")
    missing_seals = [sid for sid in seals if sid not in seal_done]
    if missing_seals:
        errors.append(f"{lid}: canonical solution leaves seals incomplete: {missing_seals}")
    missing_motes = sorted(motes - collected)
    if missing_motes:
        errors.append(f"{lid}: canonical solution leaves optional motes uncollected (3-star unreachable): {missing_motes}")
    if shots != level["parShots"]:
        errors.append(f"{lid}: canonical shot count {shots} != par {level['parShots']}")

    return errors, {
        "id": lid, "shots": shots, "par": level["parShots"], "motes": sorted(collected),
        "seals": len(seal_done), "ring_left": ring[:],
    }


def verify_all():
    errors = []
    memory_ids = {m["id"] for m in MEMORIES}
    all_level_motes = []
    if len(LEVELS) != 16:
        errors.append(f"expected 16 levels, got {len(LEVELS)}")
    if len({l["id"] for l in LEVELS}) != len(LEVELS):
        errors.append("duplicate level IDs")
    for m in MEMORIES:
        if not any(m["id"] in l["optionalMoteIds"] for l in LEVELS):
            errors.append(f"memory {m['id']} is not placed in any level")
        for l in LEVELS:
            if m["id"] in l["optionalMoteIds"]:
                all_level_motes.append(m["id"])
                if m["level"] != l["id"]:
                    errors.append(f"memory {m['id']} metadata level {m['level']} != placement {l['id']}")
    if sorted(all_level_motes) != sorted(memory_ids):
        errors.append(f"optional mote placement mismatch: {sorted(all_level_motes)}")
    total_opt = sum(l["optionalEchoTotal"] for l in LEVELS)
    if total_opt != 12:
        errors.append(f"expected 12 optional echoes, got {total_opt}")
    samples = sum(1 for l in LEVELS if l["sample"])
    if not (5 <= samples <= 10):
        errors.append(f"Standard preset needs 5-10 full samples, got {samples}")
    summaries = []
    for level in LEVELS:
        errs, summary = verify_level(level, memory_ids)
        errors.extend(errs)
        summaries.append(summary)
    return errors, summaries


if __name__ == "__main__":
    errors, summaries = verify_all()
    print("Bounce Billiards canonical solution verification")
    for s in summaries:
        print(f"  {s['id']}: {s['shots']}/{s['par']} shots, seals {s['seals']}, motes {len(s['motes'])}, ring-left {s['ring_left']}")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:80]:
            print("  ERROR:", e)
        sys.exit(1)
    print(f"PASS: all {len(LEVELS)} canonical solutions reach goal with par shots, every seal lit and every optional echo collected")
