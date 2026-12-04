"""QA hooks for glitch-rewind (R-GFX-41; R-LOOK-07 degraded media). This component is the OVERLAY half: the footage effects are listed in props.footageFx."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}
DEF = {"rewind": 1.4, "warp": 1.66, "rgb-split": 0.2}
# measured: rewind Hart 48.68 (finger on REWIND) to 50.08 (REWIND glitch text) = 1.4 s; warp Hart 40.04-41.7 = 1.66 s; RGB split Grov 20.9-21.1 = 0.2 s
NEEDS = {"rewind": ["pixel-shift", "rgb-split"], "warp": ["pixel-shift", "warp"], "rgb-split": ["rgb-split"]}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "rewind"); span = o["end"] - o["start"]
    if v not in DEF: return [f("FAIL", "schema", f"unknown variant {v}")]
    dur = p.get("duration", DEF[v])
    if "duration" in p and abs(p["duration"] - span) > 0.15:
        out.append(f("WARN", "R-GFX-41", f"props.duration {p['duration']} s differs from the overlay span {span:.2f} s: make them equal so the hard cut lands on the cut"))
    if dur > 5: out.append(f("FAIL", "R-GFX-41", f"{dur} s of glitch: measured bursts run 0.2-1.7 s"))
    lo, hi = {"rewind": (0.6, 3.0), "warp": (0.8, 2.5), "rgb-split": (0.1, 0.4)}[v]
    if not lo <= dur <= hi: out.append(f("WARN", "R-GFX-41", f"{v} lasts {dur} s; measured about {DEF[v]} s"))
    # text
    txt = p.get("text", "REWIND" if v == "rewind" else "")
    if v == "rewind" and txt != "REWIND": out.append(f("WARN", "R-GFX-41", "the measured rewind bridge carries the word REWIND"))
    if v == "rewind" and p.get("textAt", 0.3) >= dur: out.append(f("FAIL", "R-GFX-41", "textAt falls after the glitch ends: no REWIND would show"))
    if v != "rewind" and txt: out.append(f("WARN", "R-GFX-41", "text was measured only on the rewind variant (Hart 50.08)"))
    # footage effects: this overlay does not distort the picture
    done = set(p.get("footageFx", []))
    miss = [x for x in NEEDS[v] if x not in done]
    if miss: out.append(f("WARN", "R-GFX-41", f"footage effects not listed in footageFx: {miss}. This overlay draws only text, scan marks, tears and tracking; apply the picture effects to the footage in your NLE (README)"))
    # old or digital footage only
    for s in ctx.get("shots", []):
        if s["start"] < o["end"] and s["end"] > o["start"] and s.get("type") in ("guest", "host"):
            out.append(f("WARN", "R-GFX-41", f"glitch over a live {s['type']} shot ({s['start']}-{s['end']} s): use it where the footage is old or digital (archive, VHS look)")); break
    if p.get("intensity", 0.7) > 0.95: out.append(f("WARN", "R-GFX-41", "intensity above 0.95 hides the footage: a glitch is a bridge, not a replacement"))
    if p.get("holdFrames", 1) > 2 and dur < 0.5: out.append(f("WARN", "R-GFX-41", "a pattern held more than 2 frames in a burst under 0.5 s reads as one still"))
    # photosensitivity (craft default, C)
    if p.get("intensity", 0.7) >= 0.8 and p.get("holdFrames", 1) == 1 and dur > 1.0:
        out.append(f("WARN", "R-GFX-41", "bright full-frame patterns changing every frame for over a second: check the cut against photosensitive-viewer guidance before delivery (craft default, C)"))
    return out
