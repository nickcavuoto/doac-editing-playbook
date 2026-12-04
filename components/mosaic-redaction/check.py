"""QA hooks for mosaic-redaction (R-GFX-22, R-TRL-28, R-GFX-47)."""
def check(o, ctx):
    p = o.get("props", {}); out = []; items = p.get("items", [])
    add = lambda sev, rule, msg: out.append({"sev": sev, "rule": rule, "msg": msg})
    dur = p.get("exitT", o.get("end", 0) - o.get("start", 0))
    shown = [it for it in items if not it.get("hidden")]; hidden = [it for it in items if it.get("hidden")]
    # R-GFX-22: give two or three items, hide the rest. R-TRL-28: hide at least one.
    if not hidden: add("FAIL", "R-TRL-28", "no hidden item: the cliffhanger needs at least one withheld item (set hidden: true on the strongest, last item)")
    if not shown: add("FAIL", "R-GFX-22", "no readable item: give two or three items and hide the rest")
    elif not 2 <= len(shown) <= 3: add("WARN", "R-GFX-22", f"{len(shown)} readable item(s); the measured pattern gives two or three and hides the rest")
    if len(items) > 6: add("WARN", "R-GFX-22", f"{len(items)} cards on screen: a hidden list is a short list")
    # no letter may be readable: block size at least 0.25 x the type size (about 2.8 blocks per cap height)
    bfc = p.get("blockFrac", 0.34)
    if bfc < 0.25: add("FAIL", "R-GFX-22", f"blockFrac {bfc}: mosaic blocks under 0.25 of the type size leave letters readable; use 0.25 or more (default 0.34)")
    elif bfc < 0.3: add("WARN", "R-GFX-22", f"blockFrac {bfc}: near the readability floor of 0.25; check the PNG at full size before delivery")
    # the withheld item is the strongest and comes last (R-TRL-28: cut the last item mid-clause or leave the question open)
    if hidden and shown:
        last_shown = max(it.get("t", 0) for it in shown)
        if any(it.get("t", 0) < last_shown for it in hidden): add("WARN", "R-TRL-28", "a hidden card appears before a readable one: reveal the withheld item last so the cliffhanger lands at the end")
    for i, it in enumerate(items):
        if not it.get("text", "").strip(): add("FAIL", "R-GFX-22", f"item {i} has no text")
    ts = [it.get("t", 0) for it in items]
    if ts != sorted(ts): add("WARN", "R-GFX-47", "items are not in time order: each card must land on its spoken word")
    if ts and dur - max(ts) < 0.8: add("WARN", "R-GFX-47", f"last card is on screen {dur - max(ts):.2f} s; hold at least 0.8 s so the viewer sees the redaction (craft default)")
    if "exitT" not in p: add("WARN", "R-CAP-38", "set exitT so the cards are removed on the shot cut")
    # the answer to a hidden item must not appear elsewhere (R-GFX-22, R-TRL-28): flag a hidden text that is also a readable text here
    st = {it.get("text", "").strip().lower() for it in shown}
    for it in hidden:
        if it.get("text", "").strip().lower() in st: add("WARN", "R-TRL-28", "a hidden item repeats a readable item: do not give away the answer")
    for s in ctx.get("shots", []):
        if s["start"] < o["end"] and s["end"] > o["start"] and s.get("type") == "black":
            add("WARN", "R-GFX-47", f"card list over a black shot at {s['start']}-{s['end']} s: a graphic needs a spoken word to anchor it")
    return out
