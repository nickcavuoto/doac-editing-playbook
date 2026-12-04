"""QA hooks for light-leak-flash (R-GFX-34, tier B, one 2022 clip; R-GFX-33 for the white-out length)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; span = o["end"] - o["start"]
    dur = p.get("duration", 0.38); wa = p.get("whiteAt", 0.24); wd = p.get("whiteDur", 0.08); cd = p.get("cyanDur", 0.3)
    # leak length: about 0.4 s (10 frames at 25 fps); measured file span 40.56-40.94 = 0.38 s
    if dur < 0.2 or dur > 0.8: out.append(f("FAIL", "R-GFX-34", f"leak lasts {dur} s: measured about 0.4 s (10 frames); a flash bridge, not a dissolve"))
    elif not 0.3 <= dur <= 0.5: out.append(f("WARN", "R-GFX-34", f"leak lasts {dur} s; measured about 0.4 s (0.38 s)"))
    # white-out 0.08 s (R-GFX-33 range 0.04-0.16 s)
    if wd < 0.04 - 1e-6 or wd > 0.16 + 1e-6: out.append(f("FAIL", "R-GFX-33", f"white-out {wd} s: a flash is 0.04-0.16 s"))
    elif abs(wd - 0.08) > 0.04: out.append(f("WARN", "R-GFX-34", f"white-out {wd} s; measured 0.08 s"))
    if wa + wd > dur + 1e-6: out.append(f("FAIL", "R-GFX-34", f"white-out ({wa}-{wa + wd} s) must end inside the leak ({dur} s)"))
    elif wa < 0.5 * dur: out.append(f("WARN", "R-GFX-34", "white-out falls early: measured, the warm sweep builds for about 60% of the leak (0.24 of 0.38 s) before the white-out"))
    if p.get("cyanEdge", True) is False: out.append(f("WARN", "R-GFX-34", "cyan edge is off: the measured leak ends with a cool cyan edge as the next card settles"))
    elif span < wa + wd + cd - 0.05: out.append(f("WARN", "R-GFX-34", f"overlay span {span:.2f} s cuts the cyan edge (needs {wa + wd + cd:.2f} s)"))
    # era: measured in one 2022 clip; none of the six 2024-26 openings carry a leak
    if ctx.get("era") == "current": out.append(f("WARN", "R-GFX-34", "light leaks were measured in one 2022 clip (Grover) and in none of the six 2024-26 openings: use one at most, to bridge a story into proof"))
    return out
