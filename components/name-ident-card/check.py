"""QA hooks for name-ident-card (R-GFX-09..13, 15, 16, 33; R-TRL-21, 22). Durations are enforced; flash and hit are WARNs."""
SINGLE = {"single-card", "flash-three", "cinemascope", "stage-outline", "portrait"}
FLASH_DEFAULT = {"flash-three": "white", "stage-outline": "white", "portrait": "whip", "single-card": "none", "cinemascope": "none", "credential-sequence": "none"}
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "single-card")
    span = o["end"] - o["start"]; dur = p.get("duration", span)
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", "R-GFX-09", f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s: make them equal so the hard cut lands on the cut"))
    # R-GFX-09: single card 1.4-3.7 s, credential sequence 5.5-12 s
    if v in SINGLE:
        lo = 1.3 if v == "stage-outline" else 1.4        # stage-outline is measured at 1.36 s
        if dur < lo or dur > 3.7: out.append(f("FAIL", "R-GFX-09", f"{v} lasts {dur:.2f} s; a single-card ident is 1.4-3.7 s"))
        elif dur < 1.4 and v != "stage-outline": out.append(f("WARN", "R-GFX-09", f"{dur:.2f} s is under 1.4 s"))
    elif v == "credential-sequence":
        if dur < 5.5 or dur > 12: out.append(f("FAIL", "R-GFX-09", f"credential sequence lasts {dur:.2f} s; hold it 5.5-12 s"))
        n = len(p.get("cards", [])); hold = p.get("nameHold", 1.4)
        if n and (dur - hold) / n < 1.0: out.append(f("WARN", "R-GFX-15", f"{(dur - hold) / n:.2f} s per credential card; measured cards held about 1.4 s"))
        if not 2 <= n <= 6: out.append(f("WARN", "R-GFX-15", f"{n} credential cards; measured sequence has 3 plus a name card"))
        if not 0.1 <= p.get("glitchDur", 0.2) <= 0.3: out.append(f("WARN", "R-GFX-15", "glitch out is measured at 0.2 s"))
        if ctx.get("era") == "current": out.append(f("WARN", "R-GFX-15", "credential-card sequence is measured in one 2022-format clip only (tier B); in 2024-26 openings the credentials arrive by voice-over with proof shots (R-TRL-20)"))
    else:
        out.append(f("FAIL", "schema", f"unknown variant {v}"))
    # R-GFX-16 / R-TRL-22: a 2024-26 guest trailer lands the card on a flash or whip AND a sound hit
    if ctx.get("era", "current") == "current" and v != "credential-sequence":
        fl = p.get("flash", FLASH_DEFAULT.get(v, "none"))
        if fl == "none": out.append(f("WARN", "R-GFX-16", "no flash or whip set: land a 2024-26 name card on a white flash (0.04-0.16 s, 0.6 s decay) or a whip, with a sound hit"))
        if not p.get("hit"): out.append(f("WARN", "R-GFX-16", "no sound hit flagged: mark the card with an audio hit after a drop in level (R-TRL-22)"))
    # R-TRL-21: the name is spoken within 2 s of the card
    ref = (dur - p.get("nameHold", 1.4)) if v == "credential-sequence" else 0.0     # the sequence's name card is its last card
    if "spokenAt" in p and abs(p["spokenAt"] - ref) > 2.0:
        out.append(f("FAIL", "R-TRL-21", f"the name is spoken {p['spokenAt'] - ref:+.1f} s from the name card; it must be within 2 s"))
    elif "spokenAt" not in p:
        out.append(f("WARN", "R-TRL-21", "set spokenAt: the host or voice-over says the name within 2 s of the card"))
    # variant-specific numbers
    if v == "flash-three":
        ft = p.get("flashTimes", [0.64, 1.32, 1.92])
        if len(ft) != 3: out.append(f("FAIL", "R-GFX-10", "flash-three takes exactly three flash cuts"))
        if any(b <= a for a, b in zip(ft, ft[1:])): out.append(f("FAIL", "R-GFX-10", "flashTimes must increase"))
        if ft and ft[-1] >= dur: out.append(f("FAIL", "R-GFX-10", "last flash falls after the card ends"))
        for a, b in zip(ft, ft[1:]):
            if not 0.3 <= b - a <= 1.2: out.append(f("WARN", "R-GFX-10", f"flashes {b - a:.2f} s apart; measured gaps are 0.6-0.7 s"))
    if v == "cinemascope":
        r = p.get("windowRatio", 2.76)
        if abs(r - 2.76) > 0.1: out.append(f("WARN", "R-GFX-29", f"window ratio {r}: DOAC measured 2.76:1 for the ident (never 2.39:1)"))
        if not 0.4 < p.get("splitT", 1.2) < dur - 0.4: out.append(f("WARN", "R-GFX-11", "hard cut between the words should fall mid-card"))
        if not ctx.get("performer", False) and not p.get("sample"): out.append(f("WARN", "R-GFX-30", "the 2.76:1 window was measured for an actor's ident only; letterbox is performer-only"))
    if v == "stage-outline":
        h = p.get("hold", 1.36)
        if abs(h - 1.36) > 0.5: out.append(f("WARN", "R-GFX-12", f"hold {h} s; measured 1.36 s"))
        m = p.get("montage", [])
        for i, d in enumerate(m):
            if not 0.04 <= d <= 0.48: out.append(f("FAIL", "R-GFX-12", f"montage clip {i + 1} is {d} s; clips run 0.04-0.48 s"))
        if m and not 5 <= len(m) <= 9: out.append(f("WARN", "R-GFX-12", f"{len(m)} montage clips; measured 7"))
    if v == "portrait":
        w = p.get("whipOut", 0.25)
        if p.get("flash", "whip") == "whip" and not 0.1 <= w <= 1.0: out.append(f("WARN", "R-GFX-37", "whips run 0.4-1.0 s end to end; the out-whip here is a tail of it"))
    if v == "single-card" and p.get("flash") == "whip" and not 0.4 <= p.get("whipDur", 0.5) <= 1.0:
        out.append(f("FAIL", "R-GFX-37", "whip length must be 0.4-1.0 s"))
    # a centred lower-middle card should not sit on the face (craft default)
    if v in ("single-card", "flash-three"):
        W, H = ctx["frame"]; y0, y1 = (0.69, 0.80) if v == "single-card" else (0.58, 0.70)
        for s in ctx.get("shots", []):
            fb = s.get("face")
            if fb and s["start"] < o["end"] and s["end"] > o["start"]:
                cx0, cx1 = 0.08, 0.92
                if fb[0] / W < cx1 and fb[2] / W > cx0 and fb[1] / H < y1 and fb[3] / H > y0:
                    out.append(f("WARN", "R-CAP-08", f"name type overlaps the face box in shot {s['start']}-{s['end']} s (craft default: keep names off the face)"))
    return out
