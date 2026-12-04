"""QA hooks for location-stamp (R-GFX-17, R-BRL-06, R-CAP-08, R-CAP-23, safe zones)."""
def check(o, ctx):
    p = o.get("props", {}); out = []; lines = p.get("lines", []); style = p.get("style", "led")
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    dur = p.get("exitT", o.get("end", 0) - o.get("start", 0)) - p.get("inT", 0)
    cs = p.get("charSec", 0.07)
    texts = [(l.get("text", ""), l.get("t", 0)) for l in lines]
    if not texts or any(not t.strip() for t, _ in texts): add("FAIL", "R-GFX-17", "stamp needs at least one non-empty line")
    if style == "led":
        # typed letter by letter; measured about 13 characters in 0.9 s = 0.07 s per character
        if not 0.04 <= cs <= 0.12: add("WARN", "R-GFX-17", f"charSec {cs}: the measured stamp typed at about 0.07 s per character (0.04-0.12 passes)")
        if len(lines) > 2: add("WARN", "R-GFX-17", f"{len(lines)} lines: the measured stamp is a place line, then a date line added a moment later")
        for t, t0 in texts:
            if len(t) > 24: add("WARN", "R-GFX-17", f"line '{t[:20]}...' is {len(t)} characters; keep stamp lines to about 24 so they stay small")
            if t0 + len(t) * cs > p.get("inT", 0) + dur + 1e-6: add("FAIL", "R-GFX-17", f"line '{t[:20]}' finishes typing at {t0 + len(t) * cs:.2f} s, after the stamp leaves ({p.get('inT', 0) + dur:.2f} s)")
        done = max([t0 + len(t) * cs for t, t0 in texts] or [0])
        if dur and p.get("inT", 0) + dur - done < 0.6: add("WARN", "R-GFX-17", "hold the finished stamp at least 0.6 s so it can be read (craft default)")
        if [t0 for _, t0 in texts] != sorted(t0 for _, t0 in texts): add("WARN", "R-GFX-17", "lines are not in time order")
        if "arrow" in p: add("WARN", "R-GFX-17", "the arrow belongs to the label style; the LED stamp carries none in the measured frames")
    else:
        if len(lines) != 1: add("WARN", "R-GFX-17", "the label style is one short word or phrase (measured: a single place name)")
        for t, _ in texts:
            if len(t) > 20: add("WARN", "R-GFX-17", f"label '{t[:20]}...' is {len(t)} characters; the measured label is one place name in small caps")
        if "arrow" not in p: add("WARN", "R-GFX-17", "a label points at the place it names: add an arrow {tx, ty}")
        if p.get("charSec") is not None: add("WARN", "R-GFX-17", "the label is static; charSec applies to the led style only")
    # duration: label measured 1.6 s (27.8-29.4 s); LED place stamp about 0.9 s typing, then held, date added later
    if dur < 1.0 or dur > 5.0: add("WARN", "R-GFX-17", f"stamp on screen {dur:.1f} s; measured stamps ran about 1.6-2 s (1.0-5.0 s passes)")
    if "exitT" not in p: add("WARN", "R-CAP-38", "set exitT so the stamp is removed on the shot cut")
    sz = p.get("sizeFrac", 0.062 if style == "led" else 0.034)
    if not 0.025 <= sz <= 0.09: add("WARN", "R-GFX-17", f"sizeFrac {sz}: a place stamp is small (the label is the size of a connective, the LED stamp a little larger)")
    # placement: stamp sits on the establishing shot (aerial, map, street), not over a talking face (R-BRL-06, R-CAP-08)
    W, H = ctx["frame"]
    x0 = p.get("x", 0.06 if style == "led" else 0.10); y0 = p.get("y", 0.76 if style == "led" else 0.62)
    widest = max([len(t) for t, _ in texts] or [0])
    x1 = x0 + widest * sz * (0.74 if style == "led" else 0.78) * (H / W)
    y1 = y0 + len(lines) * sz * 1.4
    if ctx.get("format") == "9:16":
        sa = (ctx.get("tokens") or {}).get("safe_zones", {}).get("vertical_9x16", {"top_frac": 0.12, "bottom_frac": 0.22, "side_frac": 0.06})
        if y0 < sa["top_frac"] or y1 > 1 - sa["bottom_frac"] or x0 < sa["side_frac"] or x1 > 1 - sa["side_frac"]:
            add("WARN", "R-GFX-17", "stamp falls outside the 9:16 safe zone (craft default: clear of top 12%, bottom 22%, sides 6%)")
    for s in ctx.get("shots", []):
        if not (s["start"] < o["end"] and s["end"] > o["start"]): continue
        if s.get("type") in ("guest", "host"): add("WARN", "R-BRL-06", f"stamp over a {s['type']} shot at {s['start']}-{s['end']} s: place stamps go over the establishing shot (aerial, map, street)")
        fb = s.get("face")
        if fb:
            fx0, fy0, fx1, fy1 = fb[0] / W, fb[1] / H, fb[2] / W, fb[3] / H
            if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0: add("FAIL", "R-CAP-08", f"stamp overlaps the face box in shot {s['start']}-{s['end']} s: move it")
    return out
