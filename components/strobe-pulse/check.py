"""QA hooks for strobe-pulse (R-GFX-42, tier B, one 2022 clip; R-TRL-57 finished-statement ending belongs to 2022)."""
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def check(o, ctx):
    p = o.get("props", {}); out = []; v = p.get("variant", "alternate"); fps = ctx.get("fps", 25); span = o["end"] - o["start"]
    burst = p.get("burst", 0.52)
    if v not in ("alternate", "flicker-black"): return [f("FAIL", "schema", f"unknown variant {v}")]
    # about 0.5 s of strobing (measured 12.20-12.72 and 65.52-66.04 = 0.52 s each)
    if burst > 1.5 or burst < 0.2: out.append(f("FAIL", "R-GFX-42", f"burst {burst} s: the strobe lasts about 0.5 s (measured 0.52 s twice)"))
    elif not 0.3 <= burst <= 0.8: out.append(f("WARN", "R-GFX-42", f"burst {burst} s; measured about 0.5 s"))
    if v == "alternate":
        iv = p.get("interval", 0.08)
        if iv < 0.04 - 1e-6 or iv > 0.16 + 1e-6: out.append(f("FAIL", "R-GFX-42", f"interval {iv} s: alternate two frames every 0.04-0.16 s (1-4 frames at 25 fps)"))
        fr = iv * fps
        if abs(fr - round(fr)) > 0.25: out.append(f("WARN", "R-GFX-42", f"interval {iv} s is {fr:.1f} frames at {fps} fps: the template snaps it to {max(1, round(fr))} frame(s)"))
        alts = burst / max(iv, 0.04)
        if alts < 4: out.append(f("WARN", "R-GFX-42", f"only {alts:.1f} alternations in the burst: fewer than 4 reads as two cuts, not a strobe"))
        if p.get("frameB") == "white": out.append(f("WARN", "R-GFX-42", "white frame B makes the strobe a full-frame flash train: the measured strobe alternates a face with a dark profile"))
        if burst + 0.0 > span + 1e-6: out.append(f("WARN", "R-GFX-42", f"overlay span {span:.2f} s is shorter than the burst {burst} s"))
    else:
        bh = p.get("blackHold", 1.52)
        if bh < 0.2 or bh > 3: out.append(f("FAIL", "R-GFX-42", f"blackHold {bh} s: measured black runs about 1.5 s (end 66.04 to 67.56)"))
        elif not 0.9 <= bh <= 2.0: out.append(f("WARN", "R-GFX-42", f"blackHold {bh} s; measured 1.52 s"))
        if span < burst + bh - 0.05: out.append(f("WARN", "R-GFX-42", f"overlay span {span:.2f} s cuts the black hold (needs {burst + bh:.2f} s)"))
        if ctx.get("era") == "current": out.append(f("WARN", "R-TRL-57", "a strobe-to-black ending is the finished-statement ending of the 2022 format (Ades); 2024-26 trailers end on a cliffhanger or a cut to black"))
    if ctx.get("era") == "current": out.append(f("WARN", "R-GFX-42", "strobe was measured in one 2022 clip and is absent from the six 2024-26 openings: use it only for the legacy look"))
    # photosensitive-viewer guidance (craft default, C): common broadcast limit is three flashes in any one second
    out.append(f("WARN", "R-GFX-42", "this strobe exceeds the usual three-flashes-per-second broadcast guideline for the length of the burst: keep it to about 0.5 s, avoid white or saturated frame B, and run a flash analyser before delivery (craft default, C)"))
    return out
