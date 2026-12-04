"""QA hooks for letterbox-bars (R-GFX-27..31). Performer-only: FAIL when ctx.performer is false (R-GFX-30)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "thesis")
    span = o["end"] - o["start"]; dur = p.get("duration", span)
    if not ctx.get("performer", False):
        out.append(f("FAIL", "R-GFX-30", "letterbox is for an actor or performer only (n = 2 actors in the measured set); a non-actor trailer carries no bars. Check crop readings against dark frames before calling a bar"))
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", "R-GFX-28", f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s"))
    if ctx.get("era") == "legacy" and v != "pulse":
        out.append(f("WARN", "R-GFX-27", "letterbox was measured in 2025 openings (an actor trailer); the 2022 openings carry only the pulse window"))
    if v == "thesis":
        r = p.get("ratio", 2.13)
        if abs(r - 2.13) > 0.1: out.append(f("FAIL", "R-GFX-28", f"thesis letterbox is 2.13:1 (60 px bars at 720p), not {r}:1; DOAC never measured 2.39:1"))
        c = p.get("closeDur", 1.3)
        if not 1.0 <= c <= 1.6: out.append(f("WARN", "R-GFX-28", f"closeDur {c} s; measured 1.3 s"))
        if p.get("reopen"): out.append(f("FAIL", "R-GFX-28", "the bars never return after opening"))
        oa = p.get("openAt"); od = p.get("openDur", 2.72)
        if oa is None: out.append(f("WARN", "R-GFX-28", "no openAt: the bars would hold to the end; measured: hold to the ident cut, then open over about 2.7 s"))
        else:
            if oa <= c: out.append(f("FAIL", "R-GFX-28", f"openAt {oa} must be after the close ({c} s): close, hold, then open"))
            if not 2.0 <= od <= 3.5: out.append(f("WARN", "R-GFX-28", f"openDur {od} s; measured 2.72 s (gradual, over about 2.7 s)"))
            if dur < oa + od - 0.05: out.append(f("WARN", "R-GFX-28", "overlay ends before the bars finish opening: they would pop off instead of opening"))
    elif v == "ident-window":
        r = p.get("ratio", 2.76)
        if not 2.4 <= r <= 2.8: out.append(f("FAIL", "R-GFX-29", f"window ratio {r}: use 2.76:1 for the ident and 2.4-2.8:1 only for text strips"))
        elif abs(r - 2.76) > 0.08 and not p.get("textStrip"): out.append(f("WARN", "R-GFX-29", f"{r}:1 is a text-strip ratio; the ident window is 2.76:1 (set textStrip: true if it only carries text)"))
        if not p.get("textStrip") and not 1.4 <= dur <= 3.7: out.append(f("WARN", "R-GFX-29", f"ident window held {dur:.2f} s; measured 2.64 s, inside the 1.4-3.7 s ident length (R-GFX-09)"))
    elif v == "pulse":
        ww, wh = p.get("windowW", 0.81), p.get("windowH", 0.64)
        if abs(ww - 0.81) > 0.05 or abs(wh - 0.64) > 0.05: out.append(f("WARN", "R-GFX-31", f"window {ww:.2f} x {wh:.2f}; measured about 81% x 64% (about 2.2:1)"))
        n = len(p.get("pulses", []))
        if dur > 0 and n / dur > 2.0: out.append(f("WARN", "R-GFX-31", f"{n} pulses in {dur:.1f} s; the measured montage pulsed roughly once per second"))
        for i, x in enumerate(p.get("pulses", [])):
            if x.get("d", 0.08) > 0.5: out.append(f("WARN", "R-GFX-31", f"pulse {i + 1} lasts {x['d']} s; pulses are single flashes of 1-3 frames"))
        if not p.get("pulses") and not p.get("holds"): out.append(f("WARN", "R-GFX-31", "no pulses or holds: nothing will draw"))
    else:
        out.append(f("FAIL", "schema", f"unknown variant {v}"))
    return out
