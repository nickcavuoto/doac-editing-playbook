"""QA hooks for end-card (R-EPI-15, R-EPI-16, R-CLP-07, R-CLP-08, R-CLP-09)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "clips")
    span = o["end"] - o["start"]; dur = p.get("duration", span)
    rule = "R-CLP-07" if v == "clips" else "R-EPI-16"
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", rule, f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s"))
    # R-EPI-16 / R-CLP-07: 9.3-9.6 s across three files (tier A)
    if dur < 8.8 or dur > 10.2: out.append(f("FAIL", rule, f"end card lasts {dur:.2f} s; measured 9.3-9.6 s in all three files"))
    elif dur < 9.3 or dur > 9.6: out.append(f("WARN", rule, f"{dur:.2f} s; measured 9.3 s (episode) and 9.48 / 9.56 s (Clips)"))
    if v == "clips":
        pi = p.get("pushIn", 0.08); pd = p.get("pushDur", 6.0)
        if not 0.05 <= pi <= 0.12: out.append(f("WARN", "R-CLP-08", f"push-in {pi * 100:.0f}%; measured about 8% over 6 s (one clip)"))
        if not 4.0 <= pd <= 8.0: out.append(f("WARN", "R-CLP-08", f"push-in over {pd} s; measured about 6 s"))
        L = p.get("leftLabels", ["WATCH THE FULL EPISODE"]); R = p.get("rightLabels", ["SUBSCRIBE"])
        if len(L) > 2 or len(R) > 2: out.append(f("WARN", "R-CLP-08", "more than two labels on a side: YouTube allows few end-screen elements; measured one left and one right"))
        if len(L) + len(R) != 2: out.append(f("WARN", "R-CLP-08", "measured card has two caps labels (one at the left, one at the right) where the end-screen widgets sit"))
        for t in L + R:
            if t != t.upper(): out.append(f("WARN", "R-CLP-08", f"label '{t}' should be caps"))
        if not p.get("sticker"): out.append(f("WARN", "R-CLP-08", "no sticker: the measured Clips card has a white tilted sticker at the lower right of the title word"))
    else:
        if p.get("pushIn", 0) > 0: out.append(f("WARN", "R-EPI-16", "the episode end card is static; the push-in was measured on the Clips card only"))
    if p.get("showSlots", True): out.append(f("WARN", rule, "showSlots draws guide outlines: set it to false for the exported card so the slots stay empty for the platform's end-screen widgets"))
    if ctx.get("format") == "9:16": out.append(f("WARN", "R-DEL-07", "a vertical short gets its own end treatment (4.35 s 'Watch Now' overlay or a persistent logo bug), not this card"))
    return out
