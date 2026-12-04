"""QA hooks for number-display (R-CAP-22, R-CAP-29, R-CAP-31, R-CAP-35, R-CAP-38, R-GFX-26, R-GFX-20, R-BRL-06, R-CAP-08)."""
def check(o, ctx):
    p = o.get("props", {}); out = []; stages = p.get("stages", [])
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    dur = o.get("end", 0) - o.get("start", 0)
    mode = "restrained" if "restrained" in (p.get("mode"), ctx.get("mode")) else "broad"
    side = p.get("side", "right"); scale = p.get("payloadScale", 2.5); cs = p.get("charSec", 0.2)
    # R-CAP-22: numerals are larger than the text around them
    if scale < 1.7: add("FAIL", "R-CAP-22", "numerals must be larger than the text around them: payloadScale 1.7 or more")
    if scale > 4: add("FAIL", "R-CAP-14", "payloadScale above 4 is outside the measured range")
    if not 0.1 <= cs <= 0.3: add("WARN", "R-GFX-26", f"charSec {cs}: typing faster than 0.1 s or slower than 0.3 s per character reads as a glitch or a lag (craft default 0.2)")
    bf = p.get("blurFrames", 8)
    if p.get("entry", "blur-resolve") == "blur-resolve" and not 4 <= bf <= 12: add("FAIL" if not 4 <= bf <= 20 else "WARN", "R-CAP-35", "blur-resolve takes 4-12 frames (15-20 only for a quiet opener)")
    if "exitT" not in p: add("WARN", "R-CAP-38", "set exitT to the shot cut or the end of the spoken amount")
    if "side" not in p: add("WARN", "R-CAP-07", "set side explicitly: the block goes on the empty side beside the face")
    # stage order, typing and hold (R-GFX-26: the number arrives as it is spoken; decision table: hold 1-2 s)
    prev = None
    for i, s in enumerate(stages):
        t = s["t"]
        if prev is not None and t <= prev: add("FAIL", "R-GFX-26", f"stage {i} starts at {t} s, not after stage {i-1} ({prev} s): stages must be in time order")
        prev = t
        text = s.get("prefix", "") + s["value"] + s.get("suffix", "")
        type_end = t + len(text) * cs
        nxt = stages[i + 1]["t"] if i + 1 < len(stages) else min(dur, p.get("exitT", dur))
        if type_end > nxt + 1e-6:
            add("FAIL" if i + 1 == len(stages) else "WARN", "R-GFX-26", f"stage {i}: numerals finish typing at {type_end:.2f} s but the {'overlay ends' if i + 1 == len(stages) else 'next stage starts'} at {nxt:.2f} s")
        else:
            hold = nxt - type_end
            if hold < 1.0: add("WARN", "R-BRL-06", f"stage {i}: completed numeral is held {hold:.2f} s; hold 1-2 s so it can be read")
            elif hold > 4.0: add("WARN", "R-BRL-06", f"stage {i}: numeral held {hold:.1f} s; the longest measured stage is 3.7 s of which typing is part")
        if len(s["value"].strip()) == 0: add("FAIL", "R-CAP-22", f"stage {i}: empty value")
    # palette (R-CAP-29: tier C pattern; cyan token is broad-only)
    tones = [s.get("tone", "green") for s in stages]
    if mode == "restrained":
        if "cyan" in tones: add("FAIL", "R-CAP-29", "cyan numerals are broad-palette only; restrained palette uses white, red and amber (tone 'white')")
        if "green" in tones: add("WARN", "R-CAP-29", "green glow is a broad-palette colour; in the restrained palette set tone 'white' (R-CAP-22 allows green in dollar or multiplier moments)")
    if "cyan" in tones:
        last_cyan = max(i for i, t in enumerate(tones) if t == "cyan")
        if "green" not in tones[last_cyan + 1:]: add("WARN", "R-CAP-22", "cyan is the first stage of a cyan-to-green escalation; follow it with a green stage (measured in one clip only)")
    if len(stages) > 3: add("WARN", "R-CAP-22", f"{len(stages)} stages: the cyan-to-green escalation was measured with two")
    if p.get("noGlow") and any(t != "white" for t in tones): add("WARN", "R-CAP-31", "neon-coloured numerals carry a glow (R-CAP-31); noGlow is for white numerals")
    # face clearance (R-CAP-08): side blocks beside the face; centre only on wide or host shots
    W, H = ctx["frame"]
    lw = p.get("widthFrac", 0.8 if side == "centre" else 0.42)
    if side == "right": x0 = p.get("leftFrac", 0.56); x1 = x0 + lw
    elif side == "left": x1 = 1 - p.get("rightFrac", 0.56); x0 = x1 - lw
    else: x0, x1 = 0.5 - lw / 2, 0.5 + lw / 2
    y0 = p.get("topFrac", 0.3 if side == "centre" else 0.22)
    nunit = max([len(s.get("unit", [])) for s in stages] or [0])
    y1 = y0 + 0.045 * (1.4 + scale * 1.25 + scale * 0.5 * nunit)
    for s in ctx.get("shots", []):
        if not (s["start"] < o["end"] and s["end"] > o["start"]): continue
        fb = s.get("face")
        if fb:
            fx0, fy0, fx1, fy1 = fb[0] / W, fb[1] / H, fb[2] / W, fb[3] / H
            if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0:
                add("FAIL", "R-CAP-08", f"number block overlaps the face box in shot {s['start']}-{s['end']} s: move it to the other side")
        if side == "centre" and s.get("type") == "guest": add("WARN", "R-CAP-08", f"centre block on a guest shot at {s['start']}-{s['end']} s: keep it beside the face")
    return out
