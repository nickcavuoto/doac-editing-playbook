"""QA hooks for carousel-hook-slide. Adaptation (craft default), not measured on DOAC: the thumbnail rules R-PKG-02, R-PKG-06, R-PKG-07 and R-PKG-08
translated to a 1080x1350 still. Rule ids R-PKG-* are the measured source rules; C-CAR-* ids are the craft defaults of this adaptation.
The slide is 4:5; a plan frame of any other shape only gets a notice."""
import re
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}
SWEAR = ("fuck", "shit", "bitch", "cunt", "bastard", "asshole", "piss")
BANNED_KEYS = ("glow", "stroke", "outline", "shadow", "gradient", "textShadow")
SECOND = {"you", "your", "yours", "yourself", "you're", "youre", "you'll", "you've", "ya"}
NARROW = set("iIljtfr.,;:'!| ")
WIDE = set("mwMW")
SLIDE = (1080, 1350)

def em(text):
    """Estimated width of Inter 900 text in em (calibrated: 'Your Habit' = 5.0 em)."""
    return sum(0.3 if c in NARROW else 0.85 if c in WIDE else 0.72 if c.isupper() else 0.6 for c in text)

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("*", "")).split()

def frame_and_margins(p, ctx, out):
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
    return sw

def check(o, ctx):
    p = o.get("props", {}); out = []; lines = p.get("lines", [])
    texts = [l.get("text", "") for l in lines]; words = [w for t in texts for w in t.split()]
    sw = frame_and_margins(p, ctx, out)
    if sw and sw.get("index") != 1: out.append(f("WARN", "C-CAR-03", f"swipe.index {sw.get('index')}: the hook is slide 1"))
    if not lines: out.append(f("FAIL", "R-PKG-06", "no lines")); return out
    # lines and words (R-PKG-06: 2-4 lines, 2-5 seen; 4-8 words, mean 6.1)
    if len(lines) > 5: out.append(f("FAIL", "R-PKG-06", f"{len(lines)} lines; 2-4 measured on thumbnails (5 seen once)"))
    elif len(lines) == 5 or len(lines) == 1: out.append(f("WARN", "R-PKG-06", f"{len(lines)} line(s); 2-4 lines is the measured thumbnail range"))
    if len(words) < 2 or len(words) > 12: out.append(f("FAIL", "R-PKG-06", f"{len(words)} words; thumbnails measured 4-8 (mean 6.1)"))
    elif not 4 <= len(words) <= 8: out.append(f("WARN", "R-PKG-06", f"{len(words)} words; thumbnails measured 4-8 (mean 6.1)"))
    # cap height (craft default: the thumbnail's 14-21 % of height is too big for a 4:5 column; 0.06-0.12 here)
    cf = p.get("capFrac", 0.085)
    if not 0.045 <= cf <= 0.16: out.append(f("FAIL", "C-CAR-04", f"capFrac {cf}: the claim must stay the largest object but fit the column; 0.06-0.12 (default 0.085)"))
    elif not 0.06 <= cf <= 0.12: out.append(f("WARN", "C-CAR-04", f"capFrac {cf}: the craft range is 0.06-0.12 of slide height"))
    # fit estimate: the engine shrinks all lines together until the widest fits the margins and the block fits 86 % of the safe height
    m, t, b = p.get("marginFrac", 0.08), p.get("topFrac", 0.07), p.get("bottomFrac", 0.12)
    def width(l):
        w = em(l.get("text", ""))
        return w + 0.34 if (l.get("boxWord") or l.get("boxLine")) else w
    widest = max(width(l) for l in lines) or 1
    by_w = (1 - 2 * m) * SLIDE[0] * 0.7275 / widest / SLIDE[1]
    by_h = 0.86 * (1 - t - b) * 0.7275 / (len(lines) * 1.0 + 0.1)
    est = min(cf, by_w, by_h)
    if est < 0.045: out.append(f("FAIL", "R-PKG-06", f"the widest line forces the cap height down to {est:.3f} of the slide height (about {est * 1350:.0f} px): shorten the line or break it"))
    elif est < 0.06: out.append(f("WARN", "R-PKG-06", f"the widest line shrinks the cap height to {est:.3f} of the slide height (about {est * 1350:.0f} px): shorten the line or break it"))
    # exactly ONE emphasis device on the last or second-to-last line (R-PKG-07)
    boxed = [i for i, l in enumerate(lines) if l.get("boxWord") or l.get("boxLine")]
    if len(boxed) == 0: out.append(f("FAIL", "R-PKG-07", "no red emphasis rectangle: use exactly ONE (8 of 8 measured thumbnails carry one)"))
    elif len(boxed) > 1: out.append(f("FAIL", "R-PKG-07", f"{len(boxed)} boxed lines: exactly ONE emphasis device"))
    for i in boxed:
        l = lines[i]
        if i < len(lines) - 2: out.append(f("WARN", "R-PKG-07", f"the box is on line {i + 1} of {len(lines)}; put it on the last or second-to-last line"))
        if l.get("boxWord") and l["boxWord"] not in l.get("text", ""): out.append(f("FAIL", "R-PKG-07", f"boxWord '{l['boxWord']}' is not in its line"))
        if l.get("boxWord") and l.get("boxLine"): out.append(f("FAIL", "R-PKG-07", "set boxWord or boxLine, not both"))
        if l.get("boxWord") and len(l["boxWord"].split()) > 2: out.append(f("WARN", "R-PKG-07", "box one word (measured: Hates, sh*t, depressed, legend!, cold, Instantly, Lying) or one short line"))
    red = p.get("boxRed", "#FE0000")
    mm = re.fullmatch(r"#([0-9a-fA-F]{2})([0-9a-fA-F]{2})([0-9a-fA-F]{2})", red)
    if not mm: out.append(f("WARN", "R-PKG-07", "boxRed must be a #RRGGBB hex"))
    else:
        r, g, bl = (int(x, 16) for x in mm.groups())
        if not (r >= 0xF0 and g <= 0x40 and bl <= 0x45): out.append(f("WARN", "R-PKG-07", f"{red} is outside the sampled thumbnail reds (#F60405 to #FF3034: R >= F0, G <= 40, B <= 45)"))
    if any(k in p for k in BANNED_KEYS): out.append(f("FAIL", "R-PKG-02", "no glow, stroke, outline, shadow or gradient on the claim"))
    for tx in texts:
        for s in SWEAR:
            if s in tx.lower(): out.append(f("WARN", "R-PKG-07", f"unmasked swear word in '{tx}': mask with an asterisk (sh*t)"))
    # voice (R-PKG-08)
    voice = p.get("voice", "address")
    low = [w for w in words if w[:1].isalpha() and w[:1].islower()]
    caps = [w for w in words[1:] if w[:1].isupper() and w.lower().strip(".,!?*\"") not in ("i", "i'm", "i'll", "i've", "i'd")]
    if voice == "address":
        if low: out.append(f("WARN", "R-PKG-08", f"address voice is Title Case; lowercase word(s) {low[:4]}"))
        if not any(w.lower().strip(".,!?*\"") in SECOND for w in words): out.append(f("WARN", "R-PKG-08", "address voice speaks to the viewer; no second-person word (you / your) found: for the speaker's own words use voice 'quote'"))
    else:
        if len(caps) > len(words) / 2: out.append(f("WARN", "R-PKG-08", "quote voice is lowercase or sentence case, the speaker's own words; this reads as Title Case"))
    # own hook, never the title or the next slide's first line
    claim = " ".join(norm(" ".join(texts)))
    for key in ("title", "nextSlideText"):
        v = p.get(key)
        if v and claim and claim in " ".join(norm(v)): out.append(f("FAIL", "R-PKG-09", f"the claim repeats the {key}: write the hook as its own line (0 of 8 measured thumbnails repeat the title)"))
    if p.get("brand", True) is not False:
        lt = p.get("brandText", "YOUR LOGO")
        if re.search(r"\d{2,}|\bep(isode)?\b", lt, re.I) or len(lt.split()) > 3: out.append(f("WARN", "R-PKG-05", "the logo tile is the only brand element: no name, episode number, date or show title"))
    return out
