"""QA hooks for quote-card (R-GFX-24, R-CAP-42, R-CAP-30, R-BRL-11, R-CAP-08)."""
def check(o, ctx):
    p = o.get("props", {}); out = []
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    q = p.get("quote", ""); words = len(q.split())
    dur = p.get("exitT", o.get("end", 0) - o.get("start", 0)) - p.get("inT", 0)
    # R-CAP-42: curly quotation marks; the template adds the outer pair and converts straight ones
    if '"' in q or "'" in q: add("WARN", "R-CAP-42", "straight quotes in the quote text are converted to curly quotes at render; write curly quotes (“ ” ’) in your source")
    if q[:1] in ('"', "“") or q[-1:] in ('"', "”"): add("WARN", "R-CAP-42", "do not wrap the quote in quotation marks yourself: the card adds the curly pair")
    if words == 0: add("FAIL", "R-GFX-24", "empty quote")
    # R-GFX-24: large type, so the quote is a phrase, not a paragraph (craft default limits)
    if words > 14: add("WARN", "R-GFX-24", f"{words} words: large white type holds about 14 words or fewer at readable size (craft default)")
    if words > 30: add("FAIL", "R-GFX-24", f"{words} words: this is a paragraph, not a quote card")
    sf = p.get("sizeFrac", 0.085 if p.get("style", "serif") == "serif" else 0.062)
    if sf < 0.045: add("WARN", "R-GFX-24", f"type size {sf} of frame height is not 'large'; the quote is the main element of the frame (craft default minimum 0.045)")
    if sf > 0.14: add("WARN", "R-CAP-14", f"type size {sf} of frame height is above the largest-word range (20-30% of frame height applies to one word)")
    # timing: measured 57.54-60.46 s (2.9 s) for the quote card and its clip, one clip
    if dur < 1.5 or dur > 4.5: add("WARN", "R-GFX-24", f"card on screen {dur:.1f} s; the measured card ran 2.9 s with its clip (1.5-4.5 s passes)")
    if "exitT" not in p: add("WARN", "R-CAP-38", "set exitT to the end of the clip or the shot cut")
    if p.get("showSlot"): add("WARN", "R-GFX-24", "showSlot draws a dashed placeholder frame: preview aid only, turn it off in renders for compositing")
    if p.get("clipSide", "right") == "none": add("WARN", "R-GFX-24", "the measured card sits beside the clip with the guest defocused; clipSide 'none' is a quote-only variant")
    bf = p.get("blurFrames", 9)
    if p.get("entry", "blur-resolve") == "blur-resolve" and not 4 <= bf <= 12: add("WARN", "R-CAP-35", "blur-resolve takes 4-12 frames (documentary 8-10, R-CAP-37)")
    # picture: the guest under the card is defocused (R-GFX-24, R-BRL-11); no text over a sharp face (R-CAP-08)
    W, H = ctx["frame"]
    cs = p.get("clipSide", "right")
    x0, x1 = (0.15, 0.61) if cs == "right" else (0.39, 0.85) if cs == "left" else (0.15, 0.85)
    y0, y1 = 0.2, 0.8
    for s in ctx.get("shots", []):
        if not (s["start"] < o["end"] and s["end"] > o["start"]): continue
        fb = s.get("face")
        if fb:
            fx0, fy0, fx1, fy1 = fb[0] / W, fb[1] / H, fb[2] / W, fb[3] / H
            if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0 and not s.get("defocused"):
                add("FAIL", "R-CAP-08", f"quote sits over a sharp face in shot {s['start']}-{s['end']} s: defocus the guest under the card (R-GFX-24), or mark the shot 'defocused': true once you have")
        if s.get("type") in ("black", "card"): add("WARN", "R-GFX-24", f"quote card over a {s['type']} shot: the measured card sits over the defocused guest")
    return out
