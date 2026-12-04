"""QA hooks for thumbnail-quote (R-PKG-02..10, R-PKG-14). A thumbnail is a still: overlay start/end and ctx are ignored.
Voice check is for the QUOTE family (R-PKG-08): lowercase or sentence case, the guest's own words."""
import re
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}
SWEAR = ("fuck", "shit", "bitch", "cunt", "bastard", "asshole", "piss")
BANNED_KEYS = ("glow", "stroke", "outline", "shadow", "gradient", "textShadow")
SECOND = {"you", "your", "yours", "yourself", "you're", "youre", "you'll", "you've", "ya"}
NARROW = set("iIljtfr.,;:'!| ")
WIDE = set("mwMW")

def em(text):
    """Estimated width of Inter 900 text in em (calibrated: 'Your Habit' = 5.0 em)."""
    return sum(0.3 if c in NARROW else 0.85 if c in WIDE else 0.72 if c.isupper() else 0.6 for c in text)

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("*", "")).split()

def common(o, ctx, family):
    p = o.get("props", {}); out = []; lines = p.get("lines", [])
    texts = [l.get("text", "") for l in lines]; words = [w for t in texts for w in t.split()]
    # lines and words (R-PKG-06: 2-4 lines, 2-5 seen; 4-8 words, mean 6.1)
    if not lines: out.append(f("FAIL", "R-PKG-06", "no lines")); return out
    if len(lines) > 5: out.append(f("FAIL", "R-PKG-06", f"{len(lines)} lines; 2-4 measured (5 seen once)"))
    elif len(lines) == 5 or len(lines) == 1: out.append(f("WARN", "R-PKG-06", f"{len(lines)} line(s); 2-4 lines is the measured range (2-5 seen)"))
    if len(words) < 2 or len(words) > 12: out.append(f("FAIL", "R-PKG-06", f"{len(words)} words; measured 4-8 (mean 6.1)"))
    elif not 4 <= len(words) <= 8: out.append(f("WARN", "R-PKG-06", f"{len(words)} words; measured 4-8 (mean 6.1)"))
    # cap height 100-150 px at 720p = 14-21 % of frame height
    cf = p.get("capFrac", 0.14)
    if not 0.12 <= cf <= 0.23: out.append(f("FAIL", "R-PKG-06", f"capFrac {cf} = {cf * 720:.0f} px at 720p; measured 100-150 px (0.139-0.21)"))
    elif not 0.139 <= cf <= 0.21: out.append(f("WARN", "R-PKG-06", f"capFrac {cf} = {cf * 720:.0f} px at 720p; measured 100-150 px (0.139-0.21)"))
    # fit estimate: the engine shrinks all lines until the widest fits the column
    wf = p.get("widthFrac", 0.56)
    if not 0.45 <= wf <= 0.62: out.append(f("WARN", "R-PKG-03", f"widthFrac {wf}: the claim sits in the centre column (measured 52%; this engine allows up to 0.62 because Inter Black is wider than the claim face)"))
    widest = max(em(t) for t in texts) or 1
    est = min(cf * 720, wf * 1280 * 0.727 / widest)
    if est < 85: out.append(f("FAIL", "R-PKG-06", f"widest line '{max(texts, key=em)}' forces the cap height down to about {est:.0f} px at 720p (measured 100-150): shorten the line or break it"))
    elif est < 100: out.append(f("WARN", "R-PKG-06", f"widest line '{max(texts, key=em)}' shrinks the cap height to about {est:.0f} px at 720p (measured 100-150): shorten the line or break it"))
    # exactly ONE emphasis device, last or second-to-last line (R-PKG-07)
    boxed = [i for i, l in enumerate(lines) if l.get("boxWord") or l.get("boxLine")]
    if len(boxed) == 0: out.append(f("FAIL", "R-PKG-07", "no red emphasis rectangle: use exactly ONE (8 of 8 measured thumbnails carry one)"))
    elif len(boxed) > 1: out.append(f("FAIL", "R-PKG-07", f"{len(boxed)} boxed lines: exactly ONE emphasis device"))
    for i in boxed:
        if i < len(lines) - 2: out.append(f("FAIL", "R-PKG-07", f"the box is on line {i + 1} of {len(lines)}; put it on the last or second-to-last line"))
        l = lines[i]
        if l.get("boxWord") and l["boxWord"] not in l.get("text", ""): out.append(f("FAIL", "R-PKG-07", f"boxWord '{l['boxWord']}' is not in its line"))
        if l.get("boxWord") and l.get("boxLine"): out.append(f("FAIL", "R-PKG-07", "set boxWord or boxLine, not both"))
        if l.get("boxWord") and len(l["boxWord"].split()) > 2: out.append(f("WARN", "R-PKG-07", "box one word (measured: Hates, sh*t, depressed, legend!, cold, Instantly, Lying) or one short line"))
    red = p.get("boxRed", "#FE0000")
    m = re.fullmatch(r"#([0-9a-fA-F]{2})([0-9a-fA-F]{2})([0-9a-fA-F]{2})", red)
    if not m: out.append(f("WARN", "R-PKG-07", "boxRed must be a #RRGGBB hex"))
    else:
        r, g, b = (int(x, 16) for x in m.groups())
        if not (r >= 0xF0 and g <= 0x40 and b <= 0x45): out.append(f("WARN", "R-PKG-07", f"{red} is outside the measured reds (#F60405 to #FF3034: R >= F0, G <= 40, B <= 45)"))
    if any(k in p for k in BANNED_KEYS): out.append(f("FAIL", "R-PKG-02", "no glow, stroke, outline, shadow or gradient on thumbnail text"))
    # swear words masked with an asterisk
    for t in texts:
        for s in SWEAR:
            if s in t.lower(): out.append(f("WARN", "R-PKG-07", f"unmasked swear word in '{t}': mask with an asterisk (sh*t)"))
    # logo: the only brand element, 150-170 x 58-62 px at x 33-200, y 28-90
    if p.get("logo", True) is False: out.append(f("WARN", "R-PKG-05", "no logo: measured thumbnails carry one (add or remove is a testable variable, R-PKG-14)"))
    lw, lh = p.get("logoW", 164), p.get("logoH", 60)
    if not (150 <= lw <= 170 and 58 <= lh <= 62): out.append(f("WARN", "R-PKG-05", f"logo box {lw}x{lh} px; measured 150-170 x 58-62 at 720p"))
    lt = p.get("logoText", "YOUR LOGO")
    if re.search(r"\d{2,}|\bep(isode)?\b|\bs\d+e\d+\b", lt, re.I) or len(lt.split()) > 3:
        out.append(f("WARN", "R-PKG-05", "the logo is the only brand element: no guest name, episode number, date or show title"))
    # faces
    if p.get("faces", "two") == "single": out.append(f("WARN", "R-PKG-10", "single face is one of two measured exceptions (one 2022 file): use only when justified"))
    ff = p.get("faceFrac", 0.55)
    if not 0.55 <= ff <= 0.75: out.append(f("WARN", "R-PKG-03", f"faceFrac {ff}: forehead to chin is 55-75% of frame height"))
    ef = p.get("eyeFrac", 0.34)
    if not 0.25 <= ef <= 0.45: out.append(f("WARN", "R-PKG-03", f"eyeFrac {ef}: eyes sit at 25-45% of frame height"))
    # own hook, never the title or the trailer's first line (0 of 8 verbatim)
    claim = norm(" ".join(texts))
    for key, label in (("title", "title"), ("trailerFirstLine", "trailer's first line")):
        v = p.get(key)
        if v:
            tw = norm(v)
            if claim and (claim == tw or " ".join(claim) in " ".join(tw)): out.append(f("FAIL", "R-PKG-09", f"the claim repeats the {label}: write the thumbnail as its own hook (0 of 8 verbatim)"))
    return out

def check(o, ctx):
    out = common(o, ctx, "quote")
    p = o.get("props", {}); texts = [l.get("text", "") for l in p.get("lines", [])]; words = [w for t in texts for w in t.split()]
    # quote family (R-PKG-08): lowercase or sentence case, the guest's own words
    caps = [w for w in words if len(w) > 2 and w[:1].isupper()]
    if len(words) >= 4 and len(caps) >= 0.75 * len([w for w in words if len(w) > 2]) and len(caps) >= 3:
        out.append(f("WARN", "R-PKG-08", "this reads as Title Case, the address family: the quote family is lowercase or sentence case (measured: lowercase claim with one boxed word)"))
    if any(w.lower().strip(".,!?*\"") in ("you", "your", "yourself") for w in words) and not p.get("spokenByGuest"):
        out.append(f("WARN", "R-PKG-08", "second-person words usually mean the address family: confirm the guest said this line (set spokenByGuest: true), or use thumbnail-address"))
    if p.get("quoteMarks"): out.append(f("WARN", "R-PKG-08", "no quotation marks were measured on the quote family; the lowercase voice carries the quote"))
    return out
