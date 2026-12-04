"""QA hooks for lower-third-news (R-GFX-08 exception, R-TRL-19, R-TRL-25). FAIL when ctx.format != 'news'."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []
    span = o["end"] - o["start"]; dur = p.get("duration", span)
    sample = p.get("sample", False)
    if ctx.get("format") != "news":
        out.append(f("WARN" if sample else "FAIL", "R-GFX-08",
                     "no name lower third in a 2024-26 guest trailer (name goes on a card or a voice-over, R-TRL-25); this component is for a news-style interview only (ctx.format 'news')" + (" [sample flag: downgraded to WARN]" if sample else "")))
    if dur < 1.3: out.append(f("FAIL", "R-GFX-08", f"lower third lasts {dur:.2f} s; measured 0.0 to at least 1.3 s"))
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", "R-GFX-08", f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s"))
    if o["start"] > 0.1: out.append(f("WARN", "R-TRL-19", f"starts at {o['start']:.2f} s; the measured lower third runs from 0.0 s (a chronological news interview names at once)"))
    if p.get("color") not in (None, "host_amber", "#FFC600"): out.append(f("WARN", "R-GFX-08", "the news lower third is amber (host_amber); other colours are not measured"))
    n = len(p.get("text", ""))
    if n == 0: out.append(f("FAIL", "R-GFX-08", "empty text"))
    if n > 38: out.append(f("WARN", "R-GFX-08", f"{n} characters: a small one-line lower third reads 'Title Surname'; shorten it"))
    sz = p.get("sizeFrac", 0.04)
    if sz > 0.055: out.append(f("WARN", "R-GFX-08", "small lower third: keep type at or under about 5% of frame height"))
    if p.get("bottomFrac", 0.095) < 0.08: out.append(f("WARN", "R-GFX-08", "inside the 8% bottom safe zone (design/tokens.json safe_zones)"))
    return out
