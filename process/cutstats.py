#!/usr/bin/env python3
"""Cut-list maths for a cut-plan.json: pace, shot mix, host reactions, thought re-angling and word-onset alignment.

Usage: python3 process/cutstats.py <project_dir | cut-plan.json> [--words words.json] [--json out.json]
It reads the plan, never a video, so it runs in a second and costs no tokens. It does not replace qa/doac_qa.py, which measures the render.
Checks print PASS / WARN / n/a with the rule id. scope "excerpt" plans skip the whole-trailer checks (length, mix) and say so.
Exit 0 always (these are advisories for the cut-planner and the qa-gate); the qa-gate decides what blocks.
"""
import json, pathlib, statistics, sys

OTHER = {"broll", "archive", "card"}


def main(a):
    if not a:
        print(__doc__)
        return 2
    p = pathlib.Path(a[0])
    cp = json.loads((p / "cut-plan.json" if p.is_dir() else p).read_text())
    wp = a[a.index("--words") + 1] if "--words" in a else (p / "words.json" if p.is_dir() else p.parent / "words.json")
    words = {w["id"]: w for w in json.loads(pathlib.Path(wp).read_text())["words"]} if pathlib.Path(wp).exists() else {}
    fps = cp["fps"]
    frame = 1.0 / fps
    shots = sorted(cp["shots"], key=lambda s: s["start"])
    dur = [s["end"] - s["start"] for s in shots]
    total = shots[-1]["end"] - shots[0]["start"]
    excerpt = cp.get("scope") == "excerpt"
    res, out = [], {}

    def add(status, rule, msg):
        res.append((status, rule, msg))

    out["picture_s"] = round(total, 2)
    out["shots"] = len(shots)
    out["median_s"] = round(statistics.median(dur), 2)
    out["mean_s"] = round(statistics.mean(dur), 2)
    out["per_10s"] = round(len(shots) / total * 10, 2)
    out["short_share"] = round(sum(d <= 0.5 for d in dur) / len(dur), 2)
    add("PASS" if 5 <= out["per_10s"] <= 9.5 else "WARN", "R-CUT-01", f"{out['per_10s']} shots per 10 s (band 5-9, hard check 5.5-9.5); median {out['median_s']} s (band 1.0-1.4)")
    add("PASS" if 0.16 <= out["short_share"] <= 0.37 else "WARN", "R-CUT-02", f"{out['short_share']:.0%} of shots at 0.5 s or less (expect 16-37%)")
    if excerpt:
        add("n/a", "R-TRL-01", f"picture {total:.1f} s: excerpt, length is checked on the full plan")
    else:
        add("PASS" if 95 <= total <= 140 else "WARN", "R-TRL-01", f"picture {total:.1f} s (current band 100-135 s; qa/doac_qa.py hard check 95-140)")
    by = {"guest": 0.0, "host": 0.0, "other": 0.0, "black": 0.0}
    for s, d in zip(shots, dur):
        k = "other" if s["type"] in OTHER else s["type"]
        by[k] = by.get(k, 0) + d
    share = {k: round(v / total, 2) for k, v in by.items()}
    out["share"] = share
    if excerpt:
        add("n/a", "R-CUT-09", f"mix guest {share['guest']:.0%}, host {share['host']:.0%}, other {share['other']:.0%}: excerpt, checked on the full plan")
    else:
        ok = 0.30 <= share["guest"] <= 0.52 and 0.05 <= share["host"] <= 0.21 and 0.25 <= share["other"] <= 0.50
        add("PASS" if ok else "WARN", "R-CUT-09, R-BRL-03", f"guest {share['guest']:.0%} (30-52), host {share['host']:.0%} (5-21), other {share['other']:.0%} (25-50)")
    hosts = [s for s in shots if s["type"] == "host"]
    if hosts:
        first = hosts[0]["start"] - shots[0]["start"]
        out["first_host_s"] = round(first, 2)
        add("PASS" if 2.4 <= first <= 8.3 else "WARN", "R-CUT-11", f"first host shot at {first:.2f} s (window 2.4-8.3 s)")
        bad = [f"{s['id']} {s['end'] - s['start']:.2f}s" for s in hosts if not 0.9 <= s["end"] - s["start"] <= 2.0 and (s.get("audio_from") or "") != "host"]
        add("PASS" if not bad else "WARN", "R-CUT-10", "host reaction lengths 0.9-2 s" + (": outside " + ", ".join(bad) if bad else ""))
    else:
        add("WARN" if not excerpt else "n/a", "R-CUT-11", "no host shot in the plan")
    # thoughts
    for t in cp.get("thoughts", []):
        ts = [s for s in shots if s.get("thought") == t["id"] and s["type"] != "black"]
        L = t["end"] - t["start"]
        longest = max((s["end"] - s["start"] for s in ts), default=0)
        spk = [s for s in ts if s["type"] in ("guest", "host")]
        msg = f"{t['id']} {L:.1f} s, {len(ts)} shots, longest {longest:.2f} s"
        if t.get("beat") in ("hook", "value", "story", "low-point", "lift") and L >= 15:
            add("PASS" if 3 <= len(ts) <= 11 and longest <= 4.0 else "WARN", "R-TRL-33, R-CUT-07", msg + " (15-50 s thoughts: 3-11 cuts, none over about 4 s)")
        else:
            add("n/a", "R-CUT-07", msg + " (under 15 s: not a full thought)")
    # onset alignment
    if words:
        miss, n = [], 0
        for s in shots:
            fw, si = s.get("first_word"), s.get("src_in")
            if s["type"] in ("guest", "host") and fw in words and si is not None:
                n += 1
                if abs(si - words[fw]["t0"]) > frame + 1e-6:
                    miss.append(f"{s['id']} ({si - words[fw]['t0']:+.2f} s)")
        add("PASS" if not miss else "WARN", "R-CUT-19", f"{n} speech cuts checked against word onsets (within one frame)" + (": off " + ", ".join(miss) if miss else ""))
    sp = cp.get("splices", [])
    for x in sp:
        add("PASS" if 0.8 <= x.get("cover_len_s", 0) <= 1.0 and x.get("cover") == "black-card" else "WARN", "R-CUT-28, R-TRL-16", f"splice {x['id']} cover {x.get('cover')} {x.get('cover_len_s')} s (black card about 0.9 s)")
        if not x.get("meaning_check"):
            add("WARN", "R-TRL-63", f"splice {x['id']} has no meaning_check")
    for t in cp.get("thoughts", []):
        if not (t.get("meaning_check") or {}).get("done"):
            add("WARN", "R-TRL-63, R-QA-09", f"thought {t['id']} has no meaning check recorded")
    out["checks"] = [{"status": s, "rule": r, "msg": m} for s, r, m in res]
    for s, r, m in res:
        print(f"[{s:<4}] {r:<20} {m}")
    if "--json" in a:
        pathlib.Path(a[a.index("--json") + 1]).write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
