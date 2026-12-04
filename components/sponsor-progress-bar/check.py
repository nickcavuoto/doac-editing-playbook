"""QA hooks for sponsor-progress-bar (R-GFX-07, R-EPI-12, R-EPI-13, R-EPI-14). Numbers come from the one measured episode (tier B)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "full-read")
    span = o["end"] - o["start"]
    dur = p.get("duration", span)
    if "duration" in p and abs(p["duration"] - span) > 1.0:
        out.append(f("WARN", "R-EPI-13", f"props.duration {p['duration']} s differs from the overlay span {span:.1f} s"))
    th = p.get("thickFrac", 0.028)
    if v in ("progress-bar", "full-read") and not 0.018 <= th <= 0.04:
        out.append(f("WARN", "R-EPI-13", f"bar {th * 100:.1f}% of frame height; measured 2.8% (10 of 360 px, about 30 px at 1080p)"))
    if v in ("progress-bar", "full-read"):
        if p.get("mode", "read") == "host-message":
            px = p.get("pxPerSec", 20)
            if not 15 <= px <= 25: out.append(f("WARN", "R-GFX-07", f"{px} px/s; measured about 20 px/s across 1280 px (33 px at 92.6 s to 1169 px at 149.8 s)"))
            out.append(f("WARN", "R-GFX-07", "the host-message bar was measured in one 2024-03 clip and is absent in four other host messages (tier B); skip it unless you want that look"))
        elif dur < 30 or dur > 90:
            out.append(f("WARN", "R-EPI-12", f"read lasts {dur:.0f} s; measured reads are 48.4-60.7 s"))
    if v == "logo-sting":
        sd = p.get("duration", span)
        if not 3.0 <= sd <= 5.0: out.append(f("FAIL", "R-EPI-13", f"sting lasts {sd:.1f} s; measured 3-5 s"))
    if v == "cta":
        if not 6.0 <= dur <= 15.0: out.append(f("FAIL", "R-EPI-13", f"CTA lasts {dur:.1f} s; it runs over the last 6-15 s of the read"))
        _cta(p, dur, out)
    if v == "full-read":
        hold = p.get("bookendHold", 0.86); eb = p.get("endBlack", 0.86); bk = p.get("bookend", True)
        if bk:
            if not 0.56 <= hold <= 1.16: out.append(f("WARN", "R-EPI-13", f"start black {hold} s; measured 0.56-1.16 s"))
            if not 0.56 <= eb <= 1.16: out.append(f("WARN", "R-EPI-13", f"end black {eb} s; measured 0.56-1.16 s"))
            if abs(p.get("fadeUp", 1.0) - 1.0) > 0.4: out.append(f("WARN", "R-EPI-13", "fade up from black is measured at 1 s"))
        else: out.append(f("WARN", "R-EPI-13", "no black bookends: each measured read starts and ends on black"))
        read = dur - ((hold + eb) if bk else 0)
        sa = p.get("stingAt", (hold if bk else 0) + read / 3); sd = p.get("stingDur", 4)
        if not 3.0 <= sd <= 5.0: out.append(f("FAIL", "R-EPI-13", f"sting lasts {sd} s; measured 3-5 s"))
        rel = (sa - (hold if bk else 0)) / read if read > 0 else 0
        if not 0.2 <= rel <= 0.6: out.append(f("WARN", "R-EPI-13", f"sting starts {rel * 100:.0f}% into the read; it sits mid-read, about one third in"))
        cd = p.get("ctaDur", 10)
        if not 6.0 <= cd <= 15.0: out.append(f("FAIL", "R-EPI-13", f"CTA lasts {cd} s; it runs over the last 6-15 s of the read"))
        if sa + sd > (hold if bk else 0) + read - cd: out.append(f("FAIL", "R-EPI-13", "the sting overlaps the CTA"))
        _cta(p, cd, out)
        if not 30 <= read <= 90: out.append(f("WARN", "R-EPI-12", f"read lasts {read:.0f} s; measured reads are 48.4-60.7 s"))
    for k in ("logoText", "button", "url"):
        if "sponsor" in p.get(k, "").lower(): out.append(f("WARN", "R-EPI-12", f"'{k}' says 'sponsor': the measured reads carry no 'Sponsored' label (and no ad chapter), on the strength of one episode"))
    return out

def _cta(p, cd, out):
    ts = p.get("typeStart", 0.6); td = p.get("typeDur", 6.4); ck = p.get("clickAt", ts + td + 0.6)
    if not 4.0 <= td <= 9.0: out.append(f("WARN", "R-EPI-13", f"typing takes {td} s; the one measured read has about 7 s"))
    if ts + td > cd: out.append(f("FAIL", "R-EPI-13", "the URL is still being typed when the CTA ends"))
    if ck < ts + td: out.append(f("FAIL", "R-EPI-13", "the cursor clicks before the URL is fully typed"))
    if ck > cd - 0.3: out.append(f("WARN", "R-EPI-13", "click lands in the last 0.3 s of the CTA"))
