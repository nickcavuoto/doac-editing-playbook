"""QA hooks for bumper-2022 (R-GFX-01..04, R-GFX-06, R-TRL-02). Legacy only: FAIL when ctx.era == 'current'."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "opening"); rep = v == "repeat"
    span = o["end"] - o["start"]; dur = p.get("duration", 6.0 if rep else 8.0)
    sample = p.get("sample", False)
    if ctx.get("era", "current") == "current":
        out.append(f("WARN" if sample else "FAIL", "R-GFX-06", "a 2024-26 opening never starts with the bumper (absent in all six measured 2024-26 openings; the first frame is the guest); this component is legacy-2022 only" + (" [sample flag: downgraded to WARN]" if sample else "")))
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", "R-GFX-01", f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s"))
    if not rep:
        # R-GFX-01: 0-7.3 s of bumper plus 0.7 s black = 8.0 s (R-TRL-02)
        if dur < 6.0 or dur > 10.0: out.append(f("FAIL", "R-GFX-01", f"bumper plus black lasts {dur:.1f} s; measured 8.0 s (7.3 s bumper, 0.7 s black)"))
        elif abs(dur - 8.0) > 0.5: out.append(f("WARN", "R-GFX-01", f"{dur:.1f} s; measured 8.0 s in both 2022 clips"))
        bi = p.get("blurIn", 0.5)
        if not 0.3 <= bi <= 0.8: out.append(f("WARN", "R-GFX-01", f"blur-in {bi} s; measured 0-0.5 s"))
        si, so = p.get("subIn", 0.9), p.get("subOut", 3.5)
        if abs(si - 0.9) > 0.35 or abs(so - 3.5) > 0.35: out.append(f("WARN", "R-GFX-03", f"subscribe card {si}-{so} s; measured click about 0.9-3.5 s"))
        da, db = p.get("dimFrom", 6.5), p.get("dimTo", 7.3)
        if not 6.0 <= da <= 7.0 or not 7.0 <= db <= 7.6: out.append(f("WARN", "R-GFX-01", f"dim {da}-{db} s; measured about 6.5-7.5 s"))
        ba = p.get("blackAt", 7.3)
        if abs(ba - 7.3) > 0.3: out.append(f("WARN", "R-GFX-01", f"black from {ba} s; measured 7.32 (Ades) and 7.64 minus the 0.36 s lead (Grov): about 7.3 s into the bumper"))
        if dur - ba < 0.5 or dur - ba > 0.9: out.append(f("WARN", "R-GFX-01", f"black lasts {dur - ba:.2f} s; measured 0.7 s (7.32-8.0 s)"))
        if not si < p.get("clickT", 2.2) < so: out.append(f("FAIL", "R-GFX-03", "the click must fall inside the subscribe card's time"))
    else:
        if dur < 5.0 or dur > 7.0: out.append(f("FAIL", "R-GFX-04", f"repeated title card lasts {dur:.1f} s; measured 6.0 s (click over 3.0 s)"))
        if p.get("subOut", 3.0) - p.get("subIn", 0.0) > 3.6: out.append(f("WARN", "R-GFX-04", "second click animation is measured at 3.0 s"))
        if not p.get("subIn", 0.0) <= p.get("clickT", 1.3) < p.get("subOut", 3.0): out.append(f("FAIL", "R-GFX-04", "the click must fall inside the subscribe card's time"))
        out.append(f("WARN", "R-TRL-60", "place the repeat after the host's 'So without further ado' line; the card ends on a cut to the studio"))
    if p.get("capPx", 270) < 200 or p.get("capPx", 270) > 330: out.append(f("WARN", "R-GFX-02", "the bumper word is about 270 px cap height at 720p"))
    if not p.get("withLine", "WITH") or not p.get("hostName", "YOUR NAME"): out.append(f("WARN", "R-GFX-02", "the bumper carries a small WITH line and the host name in bold caps below the word"))
    return out
