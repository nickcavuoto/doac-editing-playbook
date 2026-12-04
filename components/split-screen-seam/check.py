"""QA hooks for split-screen-seam (R-GFX-32; R-GFX-08 for the news lower third that may sit on a split)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []
    span = p.get("exitT", o["end"] - o["start"])
    # measured splits: Zele 0-1.3 s, Pear 11.28-12.6 s (1.3 s) and 77.0, Toml 17.5-21.16 s (3.7 s)
    if span < 0.5: out.append(f("WARN", "R-GFX-32", f"split held {span:.2f} s: measured splits run 1.3-3.7 s; a shorter split does not read as two simultaneous actions"))
    elif span > 4.0: out.append(f("WARN", "R-GFX-32", f"split held {span:.2f} s: the longest measured split is 3.7 s (Toml 17.5-21.16); cut to one shot or change the split content"))
    # thin, glowing, white
    sw = p.get("seamW", 2)
    if sw > 8: out.append(f("FAIL", "R-GFX-32", f"seam {sw} px at 720p is not thin: use 1-4 px"))
    elif sw > 4: out.append(f("WARN", "R-GFX-32", f"seam {sw} px at 720p: R-GFX-32 says thin (1-4 px is the craft default; the measured line is a hairline with glow)"))
    gl = p.get("glowPx", 14)
    if gl < 6: out.append(f("WARN", "R-GFX-32", f"glow {gl} px: the measured seam glows (Zele, Pear); keep at least 6 px at 720p"))
    sx = p.get("seamX", 0.5)
    if abs(sx - 0.5) > 0.1: out.append(f("WARN", "R-GFX-32", f"seamX {sx}: unequal halves are a craft default (C); the measured splits are shown as two side-by-side halves"))
    if p.get("demo"): out.append(f("WARN", "R-GFX-32", "demo draws placeholder halves for previews only: turn it off for renders"))
    if "exitT" not in p: out.append(f("WARN", "R-CAP-38", "set exitT to the end of the split so the seam is removed on the cut"))
    # the seam must not slice a face
    W, H = ctx.get("frame", [1920, 1080]); sxp = sx * W
    for s in ctx.get("shots", []):
        fb = s.get("face")
        if fb and s["start"] < o["end"] and s["end"] > o["start"] and fb[0] < sxp < fb[2]:
            out.append(f("WARN", "R-GFX-32", f"the seam crosses the face box in shot {s['start']}-{s['end']} s: re-crop each half so no face straddles the seam (craft default)"))
    # R-GFX-32 purpose: two people acting or reacting at once
    if ctx.get("format") == "9:16": out.append(f("WARN", "R-GFX-32", "in 9:16 stack the two halves top and bottom instead (craft default): a vertical seam leaves two 540 px strips"))
    return out
