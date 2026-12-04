"""QA hooks for dictionary-card (R-CAP-44, R-BRL-11, R-CAP-08)."""
def check(o, ctx):
    p = o.get("props", {}); out = []
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    dur = o.get("end", 0) - o.get("start", 0)
    shown = (p.get("exitT", dur) - p.get("inT", 0))
    # R-CAP-44: about 1.7 s (measured 39.92-41.6 = 1.68 s, one clip)
    if shown < 1.2 or shown > 2.4: add("WARN", "R-CAP-44", f"card is on screen {shown:.2f} s; the measured card ran about 1.7 s (1.2-2.4 s passes)")
    if shown > 4: add("FAIL", "R-CAP-44", f"card held {shown:.1f} s: this is a flash card for a defined term, not a text slide")
    if shown < 0.8: add("FAIL", "R-CAP-44", f"card on screen {shown:.2f} s: too short to read word, IPA and two lines")
    if "exitT" not in p: add("WARN", "R-CAP-38", "set exitT (about inT + 1.7 s) so the card is removed on time")
    d = p.get("definition", [])
    if len(d) > 2: add("FAIL", "R-CAP-44", f"{len(d)} definition lines; the measured card has two")
    for i, ln in enumerate(d, 1):
        if len(ln) > 44: add("WARN", "R-CAP-44", f"definition line {i} is {len(ln)} characters; keep lines near 40 so the card stays narrow")
    if len(d) == 1: add("WARN", "R-CAP-44", "one definition line; the measured card has two")
    if not p.get("ipa"): add("WARN", "R-CAP-44", "no IPA line; the measured card carries the pronunciation")
    if len(p.get("word", "").split()) > 3: add("WARN", "R-CAP-44", "defined term longer than 3 words; a card defines one concept")
    if p.get("side", "right") != "right": add("WARN", "R-CAP-44", "measured on the right side of the frame (one clip)")
    if p.get("blurFrames", 6) > 12: add("WARN", "R-CAP-35", "blur-resolve over 12 frames is for a quiet opener only")
    # R-BRL-11: the plate under the card is defocused so the card is the sharp thing
    W, H = ctx["frame"]
    for s in ctx.get("shots", []):
        if not (s["start"] < o["end"] and s["end"] > o["start"]): continue
        if s.get("face") and not s.get("defocused"):
            add("WARN", "R-BRL-11", f"card over a sharp face in shot {s['start']}-{s['end']} s: blur the shot under the card (mark the shot 'defocused': true once you have)")
        if s.get("type") in ("broll", "archive", "black"): add("WARN", "R-CAP-44", f"dictionary card sits over the speaker in the measured case, not over a {s['type']} shot")
    return out
