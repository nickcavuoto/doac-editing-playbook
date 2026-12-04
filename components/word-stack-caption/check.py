"""QA hooks for word-stack-caption (R-CAP-07/08/14/26/33/35, R-CAP-05 handled by the plan checker)."""
def check(o, ctx):
    p = o.get("props", {}); out = []; words = p.get("words", [])
    lines, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        if w.get("br") or i == len(words) - 1: lines.append(cur); cur = []
    if len(lines) > 5: out.append({"sev": "FAIL", "rule": "R-CAP-07", "msg": f"{len(lines)} lines; 5 is the maximum (1-4 normal)"})
    elif len(lines) > 4: out.append({"sev": "WARN", "rule": "R-CAP-07", "msg": "5-line stack is rare; 1-4 is normal"})
    for n, ln in enumerate(lines, 1):
        wc = sum(len(w["text"].split()) for w in ln)
        if wc > 4: out.append({"sev": "WARN", "rule": "R-CAP-07", "msg": f"line {n} has {wc} words; 2-4 per line"})
    reds = sum(1 for w in words if w.get("role") == "friction")
    if reds > 2: out.append({"sev": "FAIL", "rule": "R-CAP-26", "msg": f"{reds} red words; at most 1-2 per stack"})
    if not 1.7 <= p.get("payloadScale", 2.5) <= 4: out.append({"sev": "FAIL", "rule": "R-CAP-14", "msg": "payloadScale must be 1.7-4 (2-3 typical)"})
    if "side" not in p: out.append({"sev": "WARN", "rule": "R-CAP-07", "msg": "set side explicitly: the stack goes on the empty side beside the face"})
    if p.get("entry") == "blur-resolve" and not 4 <= p.get("blurFrames", 8) <= 20: out.append({"sev": "FAIL", "rule": "R-CAP-35", "msg": "blur-resolve takes 4-12 frames (15-20 only for a quiet opener)"})
    if "exitT" not in p: out.append({"sev": "WARN", "rule": "R-CAP-38", "msg": "set exitT to the shot cut so the stack is removed on the cut"})
    # face clearance: stack column vs the face box of the shot it sits on
    W, H = ctx["frame"]
    side = p.get("side", "right"); lw = p.get("widthFrac", 0.38)
    x0, x1 = (p.get("leftFrac", 0.56), p.get("leftFrac", 0.56) + lw) if side == "right" else (1 - p.get("rightFrac", 0.56) - lw, 1 - p.get("rightFrac", 0.56))
    y0, y1 = p.get("topFrac", 0.22), p.get("topFrac", 0.22) + 0.06 * len(lines) * (p.get("payloadScale", 2.5) / 2.5 + 0.6)
    for s in ctx.get("shots", []):
        fb = s.get("face")
        if fb and s["start"] < o["end"] and s["end"] > o["start"]:
            fx0, fy0, fx1, fy1 = fb[0] / W, fb[1] / H, fb[2] / W, fb[3] / H
            if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0:
                out.append({"sev": "FAIL", "rule": "R-CAP-08", "msg": f"stack column overlaps the face box in shot {s['start']}-{s['end']} s: move it to the other side"})
    return out
