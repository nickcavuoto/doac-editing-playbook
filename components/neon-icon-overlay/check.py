"""QA hooks for neon-icon-overlay (R-GFX-48 tier B one clip; R-GFX-47 graphics picture the spoken word; R-BRL-11 defocus the plate)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}
KNOWN = {"dollar-bill", "couple-heart", "house", "clock"}; MEASURED = {"dollar-bill", "couple-heart"}

def check(o, ctx):
    p = o.get("props", {}); out = []; icons = p.get("icons", []); span = o["end"] - o["start"]
    if not icons: return [f("FAIL", "R-GFX-48", "no icons")]
    if len(icons) > 4: out.append(f("FAIL", "R-GFX-47", f"{len(icons)} icons: the measured run is two icons in 2.75 s; a designed graphic must picture the spoken word, not decorate"))
    elif len(icons) > 3: out.append(f("WARN", "R-GFX-47", f"{len(icons)} icons; the measured run is two (Pear 80.6-83.35 s)"))
    prev_end = None; first = min(i["t"] for i in icons); last = max(i["t"] + i.get("dur", 1.25) for i in icons)
    for n, ic in enumerate(sorted(icons, key=lambda i: i["t"]), 1):
        d = ic.get("dur", 1.25); nm = ic.get("icon")
        if nm not in KNOWN: out.append(f("FAIL", "schema", f"icon {n}: unknown icon {nm}")); continue
        # R-GFX-48: 1.0-1.25 s each
        if d < 0.6 or d > 2.0: out.append(f("FAIL", "R-GFX-48", f"icon {n} ({nm}) holds {d} s: measured 1.0-1.25 s each"))
        elif not 0.9 <= d <= 1.4: out.append(f("WARN", "R-GFX-48", f"icon {n} ({nm}) holds {d} s; measured 1.0-1.25 s each"))
        if prev_end is not None and ic["t"] < prev_end - 1e-6: out.append(f("WARN", "R-GFX-48", f"icon {n} overlaps the previous one: measured icons run one after another"))
        prev_end = ic["t"] + d
        if ic["t"] + d > span + 1e-6: out.append(f("WARN", "R-GFX-48", f"icon {n} ends at {ic['t'] + d:.2f} s, after the overlay span {span:.2f} s"))
        if not ic.get("spoken"): out.append(f("WARN", "R-GFX-47", f"icon {n} ({nm}): set spoken to the word it pictures; show a graphic only when it pictures the spoken word"))
        if nm not in MEASURED: out.append(f("WARN", "R-GFX-48", f"{nm} is a craft-default extra in the same outline style (C); only dollar-bill and couple-heart were measured"))
        x, y = ic.get("x", 0.5), ic.get("y", 0.46)
        if not (0.15 <= x <= 0.85 and 0.2 <= y <= 0.75): out.append(f("WARN", "R-GFX-48", f"icon {n} sits near the frame edge (x {x}, y {y})"))
    if last - first > 4.0: out.append(f("WARN", "R-GFX-48", f"icons run {last - first:.1f} s in a row; the measured run is 2.75 s"))
    if p.get("size", 0.34) < 0.2: out.append(f("WARN", "R-GFX-48", "icons under 20% of frame height are hard to read on a phone (craft default)"))
    # R-BRL-11: the guest stays defocused behind the icons so the proof is the sharp thing
    if p.get("defocus"): out.append(f("WARN", "R-BRL-11", "defocus is a preview/browser aid: in an NLE blur the guest clip itself (about 10 px at 720p, craft default) for the length of the icons"))
    else: out.append(f("WARN", "R-BRL-11", "defocus is off: make sure the guest clip is blurred under the icons in your NLE (R-BRL-11)"))
    if p.get("showSpoken"): out.append(f("WARN", "R-GFX-47", "showSpoken draws debug text: turn it off for renders"))
    return out
