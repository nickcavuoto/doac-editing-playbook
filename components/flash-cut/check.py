"""QA hooks for flash-cut (R-GFX-33, R-GFX-16, R-GFX-34 white-out, R-TRL-22). Flash length is enforced; the sound hit is a WARN."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}
KINDS = {"name": (0.08, 0.6, 0.80), "pivot": (0.08, 0.3, 0.80), "white-out": (0.08, 0.12, 1.0), "white-frame": (0.04, 0.04, 1.0), "orange-cut": (0.16, 0.08, 0.95)}

def check(o, ctx):
    p = o.get("props", {}); out = []; kind = p.get("kind", "name"); fps = ctx.get("fps", 25)
    if kind not in KINDS:
        return [f("FAIL", "schema", f"unknown kind {kind}")]
    h0, d0, pk0 = KINDS[kind]
    hold = p.get("hold", h0); decay = p.get("decay", d0); peak = p.get("peak", pk0); times = p.get("times", [0.0])
    span = o["end"] - o["start"]
    # R-GFX-33: 0.04-0.16 s (1-4 frames at 25 fps); the measured orange flash cut ran 23.71-23.88 = 0.17 s
    top = 0.17 if kind == "orange-cut" else 0.16
    if hold < 0.04 - 1e-6 or hold > top + 1e-6: out.append(f("FAIL", "R-GFX-33", f"hold {hold} s: a flash is 0.04-0.16 s (1-4 frames at 25 fps)"))
    fr = hold * fps
    if abs(fr - round(fr)) > 0.25: out.append(f("WARN", "R-GFX-33", f"hold {hold} s is {fr:.1f} frames at {fps} fps: use a whole number of frames (the template rounds it)"))
    # 0.6 s decay for a name flash
    if kind == "name":
        if decay > 1.5 or decay < 0.2: out.append(f("FAIL", "R-GFX-33", f"decay {decay} s: a name flash decays over about 0.6 s"))
        elif not 0.45 <= decay <= 0.75: out.append(f("WARN", "R-GFX-33", f"decay {decay} s; the name flash is measured at about 0.6 s"))
    elif decay > 1.5: out.append(f("FAIL", "R-GFX-33", f"decay {decay} s is not a flash"))
    # luma: measured peaks 193-222 on footage of mean luma about 68 = alpha 0.67-0.82; white-out and white frame are full white
    if peak < 0.5: out.append(f("FAIL", "R-GFX-33", f"peak alpha {peak}: the flash would not read (measured luma 193-222 = alpha about 0.67-0.82 on mid-dark footage)"))
    elif peak < 0.65 and kind in ("name", "pivot"): out.append(f("WARN", "R-GFX-33", f"peak alpha {peak} gives luma about {68 + peak * 187:.0f}; measured name flashes peak at luma 211-222"))
    # times
    if not times: out.append(f("FAIL", "R-GFX-33", "no flash times"))
    if any(b <= a for a, b in zip(times, times[1:])): out.append(f("FAIL", "R-GFX-33", "times must increase"))
    if any(t < 0 or t >= span for t in times): out.append(f("WARN", "R-GFX-33", f"a flash time falls outside the overlay span 0-{span:.2f} s"))
    if kind == "name" and any(b - a < 0.4 for a, b in zip(times, times[1:])):
        out.append(f("WARN", "R-GFX-33", "name flashes closer than 0.4 s apart: measured gaps are 0.6-0.7 s (McCo) and 0.8-1.8 s (Toml)"))
    # photosensitive-viewer guideline (craft default, C): no more than three flashes in any one second
    for t in times:
        if sum(1 for x in times if t <= x < t + 1.0) > 3:
            out.append(f("WARN", "R-GFX-33", "more than three flashes inside one second: broadcast guidance for photosensitive viewers is three or fewer per second (craft default, C)")); break
    if span < max(times or [0]) + hold:
        out.append(f("WARN", "R-GFX-33", "overlay ends before the last flash has held: lengthen the overlay"))
    # R-GFX-16 / R-TRL-22: land a 2024-26 name card on a flash AND a sound hit
    if kind == "name" and not p.get("hit"):
        out.append(f("WARN", "R-GFX-16", "no sound hit flagged: a name flash lands with an audio hit after a drop in level (R-TRL-22)"))
    if p.get("readout"): out.append(f("WARN", "R-GFX-33", "readout draws a text overlay for previews only: turn it off for renders"))
    return out
