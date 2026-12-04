"""QA hooks for brand-ident-card (R-GFX-05, one measured clip, tier B). Keyframes and length are enforced; the era and black-before rules warn."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []
    span = o["end"] - o["start"]; dur = p.get("duration", span)
    e, b, s = p.get("emptyT", 0.0), p.get("blurT", 1.0), p.get("sharpT", 3.0)
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", "R-GFX-05", f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s"))
    if not e < b < s: out.append(f("FAIL", "R-GFX-05", "keyframes must run empty < blurred < sharp"))
    else:
        if not 0.7 <= b - e <= 1.3: out.append(f("WARN", "R-GFX-05", f"empty to blurred is {b - e:.2f} s; measured 1.0 s (124.0 to 125.0)"))
        if not 1.6 <= s - b <= 2.4: out.append(f("WARN", "R-GFX-05", f"blurred to sharp is {s - b:.2f} s; measured 2.0 s (125.0 to 127.0)"))
    if s >= dur: out.append(f("FAIL", "R-GFX-05", "the word never reaches sharp before the card ends"))
    if not 3.0 <= dur <= 4.5: out.append(f("WARN", "R-GFX-05", f"card lasts {dur:.2f} s; measured 3.66 s (123.92-127.58)"))
    if ctx.get("era") == "legacy": out.append(f("WARN", "R-GFX-05", "the brand card was measured in a 2026 opening only; it is absent in five other 2024-26 openings and in the 2022 openings"))
    else: out.append(f("WARN", "R-GFX-05", "measured in one clip (tier B): five of six other 2024-26 openings go straight from the black to the host; use it on purpose"))
    if not p.get("hit"): out.append(f("WARN", "R-GFX-05", "no audio hit flagged: the measured card has a hit on the empty-studio frame (about 124.0 s)"))
    if not p.get("tagline"): out.append(f("WARN", "R-GFX-05", "no tagline: the measured card has a tiny tagline under the word"))
    sh = ctx.get("shots", [])
    if sh:   # the card follows the black beat after the trailer
        prev = [x for x in sh if abs(x["end"] - o["start"]) < 0.25]
        if not prev or prev[0].get("type") != "black": out.append(f("WARN", "R-GFX-05", "the brand card follows the black that closes the trailer; no black shot ends at its start"))
    return out
