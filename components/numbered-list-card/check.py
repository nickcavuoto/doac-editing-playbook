"""QA hooks for numbered-list-card (R-GFX-19, R-GFX-20, R-BRL-11).
The default is NO card (R-GFX-20): more than one list card in a plan is a WARN. The count is kept in the shared ctx dict,
because qa/check_design.py passes the same ctx to every overlay of a plan."""
def check(o, ctx):
    p = o.get("props", {}); out = []
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    # R-GFX-20 / R-GFX-19: one card at most; the other points get no card
    seen = ctx.setdefault("_numbered_list_card_ids", [])
    oid = o.get("id", "?")
    if oid not in seen: seen.append(oid)
    if len(seen) > 1:
        add("WARN", "R-GFX-19", f"{len(seen)} numbered list cards in this plan ({', '.join(map(str, seen))}): the default is no card; the only measured card marks one item of one list. Carry the other numbers as large caption words (R-GFX-20)")
    dur = p.get("exitT", o.get("end", 0) - o.get("start", 0)) - p.get("inT", 0)
    if dur < 0.7 or dur > 1.5: add("WARN", "R-GFX-19", f"card on screen {dur:.2f} s; the measured card ran about 1 s (0.9 s measured; 0.7-1.5 s passes)")
    if dur > 2.5: add("FAIL", "R-GFX-19", f"card held {dur:.1f} s: a list card is a one-second beat, not a title slide")
    if "exitT" not in p: add("WARN", "R-GFX-19", "set exitT (about inT + 0.9 s) so the card is removed on time")
    if p.get("lead") == "": add("WARN", "R-GFX-19", "the measured card carries blurred sans lead-in words (such as 'and then'); an empty lead drops that signature")
    elif p.get("lead") and p.get("leadBlur", 6) < 3: add("WARN", "R-GFX-19", "lead-in words are blurred so the numeral is the sharp thing; leadBlur under 3 px reads as a second caption")
    if len(p.get("lead", "").split()) > 3: add("WARN", "R-GFX-19", "lead-in longer than 3 words; use the connective the speaker says before the number")
    sf = p.get("sizeFrac", 0.30)
    if not 0.15 <= sf <= 0.45: add("WARN", "R-CAP-14", f"numeral size {sf} of frame height is outside the usual card range 0.15-0.45 (largest word 20-30% of frame height, outside claim)")
    if p.get("number", 1) > 9: add("WARN", "R-GFX-19", "a list longer than 9 items is not a spoken list: card a number only if it matters")
    # R-BRL-11: the card sits over the host or plate; keep faces readable by dimming or defocusing when the card is the point
    for s in ctx.get("shots", []):
        if not (s["start"] < o["end"] and s["end"] > o["start"]): continue
        if s.get("type") == "guest" and not s.get("defocused") and p.get("dim", 0) == 0:
            add("WARN", "R-GFX-19", f"card over a guest shot at {s['start']}-{s['end']} s: the measured card sits over the host; dim or defocus the plate under it (R-BRL-11)")
    return out
