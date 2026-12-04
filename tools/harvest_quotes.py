#!/usr/bin/env python3
"""Deterministic candidate generator for story harvesting (docs/04, playbooks/script-and-quote-harvesting.md).
Reads words.json and ranks windows of speech as candidate HOOK / VALUE / LOW POINT / LIFT / OPEN-LOOP lines with a transparent score.
It does NOT choose the story: R-STO-01 says read the whole transcript, R-STO-02 says do not hand story choices to a language model. Use the
table to find lines worth reading, then judge them with the Jenny test (R-STO-03): what does an ordinary viewer gain?
Usage: python3 tools/harvest_quotes.py words.json [--top 12] [--out harvest.json] [--md harvest.md]
Run `python3 tools/harvest_quotes.py --help` for the accepted input formats and a runnable example."""
import argparse, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from transcript_tools import load_words   # accepts raw words, process words, AssemblyAI, Whisper, SRT
EMO = set("afraid scared fear terrified hate hated love loved cried crying failed failure quit quitting broke broken lost lose died death dead alone ashamed shame guilt angry rage shaking nervous panic sorry hurt pain painful mistake regret secret truth lie lied never always nobody everyone impossible dangerous brave courage proud won win winning saved".split())
LOW = set("failed failure quit broke broken lost died death dead alone ashamed shame depressed depression hopeless hurt pain regret divorce bankrupt fired".split())
LIFT = set("learned realised realized changed finally started began built won saved grateful proud hope better worked turned".split())
CLAIM = re.compile(r"\b(the reason|the truth|what nobody|the biggest|the only|the one thing|here's the thing|the secret|most people|nobody tells|you have to|you need to|the mistake)\b", re.I)
WEAK_START = {"and", "so", "but", "because", "which", "that", "it", "this", "then", "or", "also"}
FILLER = {"um", "uh", "like", "you know", "i mean", "kind of", "sort of", "basically", "actually"}
def sentences(words, gap=0.7):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        end = re.search(r"[.?!]$", w["text"]) or (i + 1 < len(words) and words[i + 1]["start"] - w["end"] > gap) or i + 1 == len(words)
        if end: out.append(cur); cur = []
    return out
def windows(sents, lo=8, hi=45, maxs=4):
    for i in range(len(sents)):
        ws = []
        for j in range(i, min(i + maxs, len(sents))):
            ws += sents[j]
            if lo <= len(ws) <= hi: yield list(ws)
            if len(ws) > hi: break
def feats(ws):
    toks = [re.sub(r"[^\w$%']", "", w["text"]).lower() for w in ws]; text = " ".join(w["text"] for w in ws); n = len(ws)
    nums = sum(1 for t in toks if re.search(r"\d", t) or t in ("million", "billion", "thousand", "hundred", "percent"))
    emo = sum(1 for t in toks if t in EMO); low = sum(1 for t in toks if t in LOW); lift = sum(1 for t in toks if t in LIFT)
    you = sum(1 for t in toks if t in ("you", "your")); q = text.count("?")
    fill = sum(1 for t in toks if t in FILLER) / n
    weak = toks[0] in WEAK_START or (len(toks) > 1 and toks[0] in ("i", "we") and toks[1] in ("mean", "think")) 
    claim = 1 if CLAIM.search(text) else 0
    caps = sum(1 for w in ws[1:] if w["text"][:1].isupper() and w["text"].lower() not in ("i", "i'm", "i'd", "i've", "i'll"))
    loop = 1 if (not re.search(r"[.?!]$", ws[-1]["text"])) or toks[-1] in ("but", "and", "then", "because", "until", "when") or q else 0
    dur = ws[-1]["end"] - ws[0]["start"]
    return dict(n=n, dur=dur, nums=nums, emo=emo, low=low, lift=lift, you=you, q=q, fill=fill, weak=weak, claim=claim, caps=caps, loop=loop, text=text)
def score(f, kind):
    s = 0.0
    s += 1.2 * min(f["emo"], 3) + 1.0 * min(f["nums"], 2) + 1.0 * f["claim"] + 0.5 * min(f["caps"], 2) + 0.4 * min(f["you"], 3)
    s -= 3 * f["fill"] * 10 + (2.5 if f["weak"] else 0)
    s -= 0.08 * abs(f["n"] - (16 if kind == "hook" else 28))
    if kind == "hook": s += 0.8 * f["q"]
    if kind == "low": s += 2.0 * min(f["low"], 3)
    if kind == "lift": s += 2.0 * min(f["lift"], 3)
    if kind == "value": s += 1.5 * f["claim"] + 0.7 * f["you"] + 0.8 * min(f["nums"], 2)
    if kind == "loop": s += 3.0 * f["loop"] + 1.0 * f["q"] + 0.5 * min(f["emo"], 2)
    return round(s, 2)
EPILOG = """input (auto-detected, times in seconds):
  raw words      {"words":[{"text":"word","start":1.2,"end":1.5,"speaker":"A"}, ...]}   (or a bare list of those)
  process words  {"words":[{"id":"w1","t0":1.2,"t1":1.5,"text":"word","speaker":"S0"}, ...]}   (process/schemas/words.json)
  also AssemblyAI JSON (ms), Whisper verbose_json and .srt - the same files tools/transcript_tools.py reads.

try it on the tiny fictional sample (invented text, no real people):
  python3 tools/harvest_quotes.py tools/sample/words.sample.json --top 5 --out harvest.json
  python3 tools/harvest_quotes.py process/examples/words.json --top 5 --out harvest.json   # process format works too

output: harvest.json (candidates per kind: hook, value, low, lift, loop) and harvest.md (same, as tables).
The script only finds lines worth reading. It never chooses the story (R-STO-01, R-STO-02)."""
def main():
    ap = argparse.ArgumentParser(description="Rank windows of speech as candidate HOOK / VALUE / LOW POINT / LIFT / OPEN-LOOP lines with a transparent score. "
                                 "A finder, not a chooser: read the whole transcript yourself.", epilog=EPILOG, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", help="word-timestamp JSON (raw or process format, see below)")
    ap.add_argument("--top", type=int, default=12, help="candidates per kind (default 12)")
    ap.add_argument("--out", default="harvest.json", help="JSON output path (default harvest.json)")
    ap.add_argument("--md", help="Markdown output path (default: --out with .md)")
    a = ap.parse_args()
    words, kind_in = load_words(a.words)
    words = [w for w in words if str(w["text"]).strip()]
    if not words: sys.exit(f"error: {a.words}: no words found")
    top = a.top
    sents = sentences(words)
    mk = lambda it: [feats(ws) | {"start": ws[0]["start"], "end": ws[-1]["end"], "speaker": ws[0].get("speaker", "A")} for ws in it]
    allc, short = mk(windows(sents)), mk(windows(sents, 6, 25, 2))   # hooks are short: at most two sentences, 25 words
    res = {}
    for kind in ("hook", "value", "low", "lift", "loop"):
        cands = short if kind == "hook" else allc
        ranked = sorted(cands, key=lambda c: -score(c, kind)); pick = []
        for c in ranked:
            if all(c["end"] <= p["start"] or c["start"] >= p["end"] for p in pick):
                pick.append({"kind": kind, "score": score(c, kind), "start": round(c["start"], 2), "end": round(c["end"], 2), "speaker": c["speaker"], "words": c["n"], "text": c["text"]})
            if len(pick) >= top: break
        res[kind] = pick
    out = pathlib.Path(a.out)
    out.write_text(json.dumps(res, indent=1))
    md = ["# Harvest candidates (heuristic - read the whole transcript yourself, R-STO-01)", ""]
    for k, rows in res.items():
        md += [f"## {k}", "", "| score | start | end | words | text |", "|---|---|---|---|---|"] + [f"| {r['score']} | {r['start']} | {r['end']} | {r['words']} | {r['text'][:200].replace('|','/')} |" for r in rows] + [""]
    mdp = pathlib.Path(a.md) if a.md else out.with_suffix(".md")
    mdp.write_text("\n".join(md)); print(f"read {len(words)} words ({kind_in}); wrote {out} and {mdp}: " + ", ".join(f"{k}={len(v)}" for k, v in res.items()))
if __name__ == "__main__": main()
