"""QA hooks for carousel-cta-slide. Adaptation (craft default), not measured on DOAC: a generic call to action (the ask in the caption word stack, R-CAP-14, R-CAP-26,
R-CAP-27, R-CAP-30, and a handle pill) as the last slide of a 1080x1350 carousel. R-CAP-* ids are the measured source rules; C-CAR-* ids are this adaptation's craft defaults."""
import re
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}
SLIDE = (1080, 1350)
RED_NAMES = ("friction_red", "maroon_red", "red")
PAYLOADISH = ("payload", "friction", "positive", "number", "money", "reflective", "quote")

def frame_and_margins(p, ctx, out, kind="body"):
    """Checks shared by all four carousel slides: frame shape, safe margins, the swipe count."""
    W, H = ctx.get("frame", list(SLIDE))
    if abs(W / H - 0.8) > 0.02: out.append(f("WARN", "C-CAR-01", f"plan frame {W}x{H} is not 4:5; a carousel slide is 1080x1350 (render with --size 1080x1350)"))
    m, t, b = p.get("marginFrac", 0.08), p.get("topFrac", 0.07), p.get("bottomFrac", 0.12)
    if m < 0.06: out.append(f("FAIL", "C-CAR-02", f"side margin {m}: platform crops and rounded corners eat the edge; keep at least 0.06 (default 0.08)"))
    elif m < 0.08: out.append(f("WARN", "C-CAR-02", f"side margin {m}: the craft default is 0.08"))
    if t < 0.05: out.append(f("WARN", "C-CAR-02", f"top margin {t}: keep at least 0.05 (default 0.07)"))
    sw = p.get("swipe")
    if b < 0.07 and sw: out.append(f("FAIL", "C-CAR-02", f"bottom band {b} is smaller than the swipe row (it sits at 0.938 of the height): content will run into it"))
    elif b < 0.10: out.append(f("WARN", "C-CAR-02", f"bottom band {b}: keep at least 0.10 (default 0.12) for the swipe row and platform UI"))
    if not sw: out.append(f("WARN", "C-CAR-03", "no swipe count: a carousel slide carries its position (swipe.index of swipe.total)")); return sw
    i, n = sw.get("index", 0), sw.get("total", 0)
    if n < 2 or n > 20 or not 1 <= i <= n: out.append(f("FAIL", "C-CAR-03", f"swipe {i} of {n}: index must sit inside 1..total and total must be 2-20"))
    elif not 3 <= n <= 10: out.append(f("WARN", "C-CAR-03", f"{n} slides; the craft default is 3-10 (one idea per slide)"))
    if 1 <= i <= n and kind == "body" and (i == 1 or i == n): out.append(f("WARN", "C-CAR-03", f"swipe {i} of {n}: slide 1 is the hook and the last slide is the call to action; a body slide sits between them"))
    if 1 <= i <= n and kind == "cta" and i != n: out.append(f("WARN", "C-CAR-03", f"swipe {i} of {n}: the call to action is the last slide (index = total)"))
    return sw


def lines_of(words):
    lines, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        if w.get("br") or i == len(words) - 1: lines.append(cur); cur = []
    return lines

def nwords(ln): return sum(len(w.get("text", "").split()) for w in ln)

def stack_checks(p, words, out, label, max_lines=6, max_total=24, mode_default="broad"):
    """Caption word-stack rules translated to a slide: R-CAP-14 payload scale, R-CAP-26 one red, R-CAP-07 words per line."""
    lines = lines_of(words)
    if not lines: out.append(f("FAIL", "C-CAR-05", f"no {label} words")); return lines
    if len(lines) > max_lines: out.append(f("FAIL", "C-CAR-05", f"{len(lines)} lines; at most {max_lines} on a slide"))
    elif len(lines) == max_lines and max_lines >= 6: out.append(f("WARN", "C-CAR-05", f"{len(lines)} lines is the most a slide holds; 2-5 reads best"))
    for n, ln in enumerate(lines, 1):
        wc = nwords(ln)
        if wc > 6: out.append(f("FAIL", "R-CAP-07", f"line {n} has {wc} words; at most 4 (6 is already unreadable at slide size)"))
        elif wc > 4: out.append(f("WARN", "R-CAP-07", f"line {n} has {wc} words; 2-4 per line"))
    total = sum(nwords(ln) for ln in lines)
    if total > 40: out.append(f("FAIL", "C-CAR-05", f"{total} words; one idea per slide is about {max_total} words or fewer"))
    elif total > max_total: out.append(f("WARN", "C-CAR-05", f"{total} words; one idea per slide is about {max_total} words or fewer"))
    scale = p.get("payloadScale", 2.5)
    if not 1.7 <= scale <= 4: out.append(f("FAIL", "R-CAP-14", f"payloadScale {scale}: the payload word is 1.7-4x the connectives (2-3 typical, 4 only for a shout)"))
    elif scale > 3: out.append(f("WARN", "R-CAP-14", f"payloadScale {scale}: above 3 is a shout; use it once or not at all"))
    reds = sum(1 for w in words if w.get("role") == "friction" or w.get("color") in RED_NAMES)
    if reds >= 3: out.append(f("FAIL", "R-CAP-26", f"{reds} red words; ONE red word per stack (two at most)"))
    elif reds == 2: out.append(f("WARN", "R-CAP-26", "two red words; ONE red word per stack is the rule, two the limit"))
    if p.get("mode", mode_default) == "restrained":
        extra = sorted({w.get("role") for w in words if w.get("role") in ("positive", "number", "money")})
        if extra: out.append(f("WARN", "R-CAP-29", f"restrained mode uses white, red and amber only; role(s) {extra} bring green or cyan: set mode 'broad' or change the word"))
    if any(w.get("role") == "host" for w in words): out.append(f("WARN", "R-CAP-28", "amber is the interviewer's colour: put it in the question line, not in the answer"))
    if any(w.get("role") == "money" for w in words) and p.get("mode", mode_default) != "broad": out.append(f("WARN", "R-CAP-27", "money cyan belongs to the broad palette"))
    if not any(w.get("role") in PAYLOADISH for w in words): out.append(f("WARN", "R-CAP-14", "no payload word: give the one idea a payload, red, green, number or serif word"))
    if any(k in p for k in ("outline", "stroke")): out.append(f("FAIL", "R-CAP-30", "no outline or stroke on slide text; a soft shadow only"))
    return lines

def check(o, ctx):
    p = o.get("props", {}); out = []; words = p.get("words", [])
    frame_and_margins(p, ctx, out, "cta")
    stack_checks(p, words, out, "ask", max_lines=4, max_total=12)
    h = p.get("handle", "YOUR HANDLE")
    if not h.strip(): out.append(f("FAIL", "C-CAR-06", "empty handle: the call to action needs a name to follow"))
    elif len(h) > 40: out.append(f("FAIL", "C-CAR-06", f"handle is {len(h)} characters; keep it under 24"))
    elif len(h) > 24: out.append(f("WARN", "C-CAR-06", f"handle is {len(h)} characters; keep it under 24 so the pill stays large"))
    if re.search(r"https?://|www\.|\.com\b", h, re.I): out.append(f("WARN", "C-CAR-06", "a link in an image cannot be tapped: use the account handle"))
    n = p.get("note")
    if n and len(n.split()) > 8: out.append(f("WARN", "C-CAR-05", f"note has {len(n.split())} words; keep it to one short line (8 or fewer)"))
    return out
