#!/usr/bin/env python3
"""Convert the output of tools/transcript_tools.py into process/schemas/words.json.

tools/transcript_tools.py writes {"source","words":[{"text","start","end","speaker"}]}. The process schema wants ids, t0 and t1 and a
speaker table, so cut plans and captions can point at words by id instead of by time.

Usage: python3 process/words_convert.py words.raw.json words.json [--fps 25] [--roles S0=guest,S1=host] [--check "Name One,Name Two"]
  --roles   map speaker ids to roles (guest, host, other); unmapped speakers get role "other"
  --check   words (case-insensitive, punctuation stripped) to flag check:true for a human listen: proper nouns, numbers, jargon
Words are numbered w0001 upward in time order. Nothing is guessed: confidence is copied when present, else left out.
"""
import json, pathlib, re, sys


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    src, dst = pathlib.Path(a[0]), pathlib.Path(a[1])
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    fps = float(opt("--fps", 25))
    roles = dict(x.split("=", 1) for x in opt("--roles", "").split(",") if "=" in x)
    flag = {re.sub(r"[^a-z0-9]", "", w.lower()) for w in opt("--check", "").split(",") if w.strip()}
    raw = json.loads(src.read_text())
    ws = sorted(raw["words"], key=lambda w: (w["start"], w.get("end", 0)))
    out, spk = [], []
    for i, w in enumerate(ws, 1):
        s = w.get("speaker") or "S0"
        if s not in spk:
            spk.append(s)
        o = {"id": f"w{i:04d}", "t0": round(float(w["start"]), 3), "t1": round(float(w["end"]), 3), "text": w["text"], "speaker": s}
        if "confidence" in w or "conf" in w:
            o["conf"] = w.get("conf", w.get("confidence"))
        if re.sub(r"[^a-z0-9]", "", w["text"].lower()) in flag:
            o["check"] = True
        out.append(o)
    doc = {"source": raw.get("source", str(src)), "language": raw.get("language", "en"), "fps": fps, "complete": True,
           "speakers": [{"id": s, "role": roles.get(s, "other"), "label": s} for s in spk], "words": out}
    dst.write_text(json.dumps(doc, indent=1) + "\n")
    print(f"{len(out)} words, {len(spk)} speaker(s) -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
