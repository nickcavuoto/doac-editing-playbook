"""QA hooks for archive-window (R-GFX-44 tier B one clip; R-GFX-35 blur-resolve; R-GFX-41 bridge; R-LOOK-07)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; span = p.get("exitT", o["end"] - o["start"]); dur = p.get("duration", span)
    w = p.get("winW", 920); h = p.get("winH", 672); cx = p.get("cx", 0.5)
    # window shape: about 920 x 672 (ratio 1.37, "4:3-ish")
    ratio = w / h
    if ratio < 1.0 or ratio > 2.0: out.append(f("FAIL", "R-GFX-44", f"window {w}x{h} (ratio {ratio:.2f}) is not 4:3-ish: measured about 920x672 (1.37:1)"))
    elif not 1.2 <= ratio <= 1.5: out.append(f("WARN", "R-GFX-44", f"window ratio {ratio:.2f}; measured about 1.37:1 (4:3-ish)"))
    if abs(cx - 0.5) < 0.05 and (not 800 <= w <= 1040 or not 600 <= h <= 700):
        out.append(f("WARN", "R-GFX-44", f"centred window {w}x{h} px at 720p; measured about 920x672 (a smaller window beside the guest is a craft default, set cx)"))
    # soft edge, dust and gate marks
    if p.get("feather", 46) < 20: out.append(f("WARN", "R-GFX-44", "feather under 20 px at 720p: the measured window edge is soft"))
    if p.get("dust", True) is False and p.get("gate", True) is False: out.append(f("WARN", "R-GFX-44", "no dust and no gate marks: the window reads as a plain crop (R-GFX-44 wants both)"))
    elif p.get("dust", True) is False or p.get("gate", True) is False: out.append(f("WARN", "R-GFX-44", "dust and gate marks go together in the measured window"))
    # hold: measured 48.68-52.8 s = 4.12 s (one clip); archive window pulses elsewhere are shorter
    if dur < 1.0 or dur > 8.0: out.append(f("FAIL", "R-GFX-44", f"window held {dur:.2f} s: measured 4.12 s (Hart 48.68-52.8)"))
    elif not 2.0 <= dur <= 6.5: out.append(f("WARN", "R-GFX-44", f"window held {dur:.2f} s; measured 4.12 s (one clip)"))
    # blur-resolve entry: 4-12 frames, 15-20 for a quiet opener
    if p.get("entry", "blur-resolve") == "blur-resolve":
        bf = p.get("blurFrames", 8)
        if bf < 4 or bf > 20: out.append(f("FAIL", "R-GFX-35", f"blurFrames {bf}: blur-resolve takes 4-12 frames (15-20 only for a quiet opener)"))
        elif bf > 12: out.append(f("WARN", "R-GFX-35", f"blurFrames {bf}: above 12 only for a quiet opener"))
    # bridge with a rewind or glitch
    if p.get("bridge", "rewind") == "none": out.append(f("WARN", "R-GFX-44", "no bridge: bridge to the window with a rewind or glitch (add glitch-rewind for the REWIND text and warp)"))
    bd = p.get("bridgeDur", 0.28)
    if bd > 1.0: out.append(f("WARN", "R-GFX-44", f"bridge {bd} s is long; a bridge is a flash of tears (craft default 0.28 s)"))
    if "exitT" not in p: out.append(f("WARN", "R-CAP-38", "set exitT to the end of the clip so the window is removed on the cut"))
    # the window carries archive: do not frame the guest's own interview footage in it
    for s in ctx.get("shots", []):
        if s["start"] < o["end"] and s["end"] > o["start"] and s.get("type") in ("guest", "host"):
            out.append(f("WARN", "R-LOOK-07", f"the window sits on a {s['type']} shot ({s['start']}-{s['end']} s): the gate window frames old or degraded archive, not interview footage")); break
    return out
