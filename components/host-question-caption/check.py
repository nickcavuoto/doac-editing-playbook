"""QA hooks for host-question-caption (R-CAP-07/08/14/28/31/35/36/37/38/46, R-CUT-17, R-CAP-06)."""
def check(o, ctx):
    p = o.get("props", {}); out = []; words = p.get("words", [])
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    lines, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        if w.get("br") or i == len(words) - 1: lines.append(cur); cur = []
    fmt = p.get("format", "standard")
    exit_kind = p.get("exit", "fade" if fmt == "documentary" else "cut")
    # layout is the guest layout (R-CAP-28): 1-4 lines (5 max), 2-4 words per line
    if len(lines) > 5: add("FAIL", "R-CAP-07", f"{len(lines)} lines; 5 is the maximum (1-4 normal)")
    elif len(lines) > 4: add("WARN", "R-CAP-07", "5-line stack is rare; 1-4 is normal")
    for n, ln in enumerate(lines, 1):
        wc = sum(len(w["text"].split()) for w in ln)
        if wc > 4: add("WARN", "R-CAP-07", f"line {n} has {wc} words; 2-4 per line")
    total = sum(len(w["text"].split()) for w in words)
    if total > 14: add("WARN", "R-CAP-28", f"{total} words: a host caption carries the question only (craft default: 14 words or fewer)")
    if sum(1 for w in words if w.get("emphasis")) > 2: add("WARN", "R-CAP-14", "more than 2 emphasis words in one question; stress one word")
    if not 1.7 <= p.get("payloadScale", 2.0) <= 4: add("FAIL", "R-CAP-14", "payloadScale must be 1.7-4")
    if "side" not in p: add("WARN", "R-CAP-07", "set side explicitly: the caption goes on the empty side beside the host's face")
    if "exitT" not in p: add("WARN", "R-CAP-38", "set exitT to the shot cut or the end of the question")
    # format-specific motion
    bf = p.get("blurFrames", 9 if fmt == "documentary" else 8)
    if fmt == "documentary":
        if p.get("entry") == "pop": add("WARN", "R-CAP-37", "documentary format uses blur-resolve; entry 'pop' is ignored")
        if not 8 <= bf <= 10: add("WARN", "R-CAP-37", f"documentary blur-in is 8-10 frames (0.35-0.4 s); got {bf}")
        if exit_kind != "fade": add("WARN", "R-CAP-37", "documentary exit is an opacity fade of 0.4-0.5 s with no blur")
        if not 0.4 <= p.get("fadeSec", 0.45) <= 0.5: add("WARN", "R-CAP-37", "opacity fade should be 0.4-0.5 s")
    else:
        if p.get("entry") == "blur-resolve" and not 4 <= bf <= 20: add("FAIL", "R-CAP-35", "blur-resolve takes 4-12 frames (15-20 only for a quiet opener)")
        elif p.get("entry") == "blur-resolve" and bf > 12: add("WARN", "R-CAP-35", "more than 12 frames is for a quiet opener only")
        if exit_kind == "fade": add("WARN", "R-CAP-38", "standard format removes the stack on the cut; an opacity fade belongs to the documentary format (R-CAP-37)")
    # opening question (R-CAP-46): short plain caption, about 1.1 s in the one measured case
    dur = o.get("end", 0) - o.get("start", 0)
    if dur > 6: add("WARN", "R-CAP-46", f"{dur:.1f} s on screen; a question caption is held only while the host speaks")
    W, H = ctx["frame"]
    # picture context: show the host (or the listening guest), not B-roll (R-CUT-17); stack beside the face (R-CAP-08)
    side = p.get("side", "right"); lw = p.get("widthFrac", 0.38)
    x0, x1 = (p.get("leftFrac", 0.56), p.get("leftFrac", 0.56) + lw) if side == "right" else (1 - p.get("rightFrac", 0.56) - lw, 1 - p.get("rightFrac", 0.56))
    y0 = p.get("topFrac", 0.22); y1 = y0 + 0.06 * len(lines) * (p.get("payloadScale", 2.0) / 2.5 + 0.6)
    for s in ctx.get("shots", []):
        if not (s["start"] < o["end"] and s["end"] > o["start"]): continue
        if s.get("type") in ("broll", "archive"):
            add("WARN", "R-CUT-17", f"host question over a {s['type']} shot at {s['start']}-{s['end']} s: show the host or the listening guest unless the host's voice is narration (R-CUT-18)")
        fb = s.get("face")
        if fb:
            fx0, fy0, fx1, fy1 = fb[0] / W, fb[1] / H, fb[2] / W, fb[3] / H
            if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0:
                add("FAIL", "R-CAP-08", f"caption column overlaps the face box in shot {s['start']}-{s['end']} s: move it to the other side")
    return out
