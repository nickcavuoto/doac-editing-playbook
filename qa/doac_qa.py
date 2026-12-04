#!/usr/bin/env python3
"""Machine QA for a finished DOAC-style trailer file (picture ends at or just after the last black).

Usage: python3 qa/doac_qa.py <video.mp4> [--mode current|legacy] [--thr 0.30] [--out report.json] [--no-fail-exit]

  --mode       current (default, 2023+ trailer look) or legacy (2022 clips look)
  --thr        scene-change threshold for the cut detector (default 0.30). One-camera edits whose cuts are crop changes
               need about 0.06; multi-camera cuts are found at 0.30 (see docs/16-qa-checklist.md)
  --out        also write the full report as JSON
  --no-fail-exit  exit 0 even when a hard check FAILs (default: exit 1 if any hard check FAILs, 2 on a usage or input error)

Needs ffmpeg and ffprobe on PATH. Example: python3 qa/doac_qa.py my-trailer.mp4 --mode current --thr 0.06 --out report.json

Checks are calibrated on 8 real DOAC openings measured with the same detector (qa/trailer_calibration.json):
raw scene-filter counts under-count dissolves and fades, so thresholds are set on the same raw method.
Audio checks are read from loudness levels, not heard. Things only a human can judge (hook choice, caption
emphasis, B-roll relevance, open loop, meaning of the cut) are printed as a manual checklist at the end.
A FAIL is a prompt to look at the file, not a verdict; warn lines are advisory and never change the exit code."""
import argparse, json, os, re, shutil, subprocess, sys, statistics

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("video", help="finished trailer file (mp4, mov, mkv ...)")
ap.add_argument("--mode", choices=("current", "legacy"), default="current", help="current (default) or legacy 2022 look")
ap.add_argument("--thr", type=float, default=0.30, help="scene threshold, default 0.30; about 0.06 for one-camera crop cuts")
ap.add_argument("--out", help="write the report as JSON to this path")
ap.add_argument("--no-fail-exit", action="store_true", help="always exit 0, even if a hard check FAILs")
_a = ap.parse_args()
video, mode, outp, thr = _a.video, _a.mode, _a.out, _a.thr


def die(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(2)


if not os.path.isfile(video):
    die(f"video file not found: {video}")
for _tool in ("ffmpeg", "ffprobe"):
    if not shutil.which(_tool):
        die(f"{_tool} not found on PATH (install ffmpeg: https://ffmpeg.org/download.html)")


def run(c):
    return subprocess.run(c, capture_output=True, text=True)


_p = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", video])
try:
    pr = json.loads(_p.stdout)
except ValueError:
    pr = {}
if not pr.get("streams"):
    die(f"ffprobe could not read {video} as media: {(_p.stderr or 'no streams').strip()[:200]}")
v = next((s for s in pr["streams"] if s["codec_type"] == "video"), None)
if v is None:
    die(f"{video} has no video stream")
if not any(s["codec_type"] == "audio" for s in pr["streams"]):
    die(f"{video} has no audio stream (the loudness and silence checks need audio)")
n_, d_ = map(int, v["r_frame_rate"].split("/"))
fps = n_ / d_ if d_ else 0.0
dur = float(pr["format"]["duration"])

r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", video, "-vf", "select='gt(scene,"+str(thr)+")',showinfo", "-an", "-f", "null", "-"])
cuts = sorted({round(float(m), 3) for m in re.findall(r"pts_time:([\d.]+)", r.stderr)})
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", video, "-vf", "blackdetect=d=0.3:pix_th=0.1", "-an", "-f", "null", "-"])
black = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)]
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", video, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
tail = r.stderr.split("Integrated loudness:")[-1]
_num = lambda m: float("-inf") if m is None or m.group(1) in ("-inf", "inf") else float(m.group(1))
_mi = re.search(r"I:\s+(-?[\d.]+|-?inf) LUFS", tail)
if _mi is None:
    die("ffmpeg ebur128 printed no loudness summary (is the audio track empty or unreadable?)")
lufs = _num(_mi)
# ebur128=peak=true measures TRUE peak (oversampled). ffmpeg prints it under "True peak:" with the unit "dBFS"; the correct unit name is dBTP.
# If a build prints only a "Sample peak:" block, that value is used and labelled sample peak (it can under-read true peak by up to about 1 dB).
_pk = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-?inf) dBFS", tail)
peak_kind = "true peak"
if _pk is None:
    _pk = re.search(r"Sample peak:\s+Peak:\s+(-?[\d.]+|-?inf) dBFS", tail)
    peak_kind = "sample peak"
if _pk is None:
    _pk = re.search(r"Peak:\s+(-?[\d.]+|-?inf) dBFS", tail)
    peak_kind = "peak (kind not stated by this ffmpeg)"
peak = _num(_pk) if _pk else float("-inf")
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", video, "-af", "aresample=44100,asetnsamples=n=11025:p=0,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-vn", "-f", "null", "-"])
rms = [-120.0 if x in ("-inf", "inf") else float(x) for x in re.findall(r"RMS_level=(\S+)", r.stdout)]

# picture ends where the last black begins if the file ends inside a black span
end_black = next(((a, b) for a, b in black if b >= dur - 0.15), None)
pic_end = end_black[0] if end_black else dur
b = [0.0] + [c for c in cuts if c < pic_end] + [pic_end]
shots = [b[i + 1] - b[i] for i in range(len(b) - 1)]
med = statistics.median(shots)
per10 = len(shots) / pic_end * 10
last30 = [s for i, s in enumerate(shots) if b[i] >= pic_end - 30]
rest = [s for i, s in enumerate(shots) if b[i] < pic_end - 30]

checks = []


def chk(name, ok, value, expect, rule, hard=True, note=""):
    checks.append({"check": name, "pass": bool(ok), "value": value, "expect": expect, "rule": rule, "hard": hard, "note": note})


if mode == "current":
    chk("picture length (s)", 95 <= pic_end <= 140, round(pic_end, 1), "95-140 (measured 99.6-135.4, mean 116)", "R-TRL-01")
    chk("median shot (s)", 0.8 <= med <= 1.4, round(med, 2), "0.8-1.4 (5 trailer-style openings 1.0-1.14, same detector)", "R-CUT-01")
    chk("shots per 10 s", 5.5 <= per10 <= 9.5, round(per10, 2), "5.5-9.5 (6.6-8.5 on the same detector)", "R-CUT-01", note="Zelenskyy-type news openings run 2.6; use only for trailer-style cuts")
    chk("last 30 s slower than the rest", (not last30 or not rest) or statistics.mean(last30) >= statistics.mean(rest), [round(statistics.mean(last30), 2) if last30 else None, round(statistics.mean(rest), 2) if rest else None], "mean shot in last 30 s >= earlier mean (passes: Greene, Hart, Tomlinson, McConaughey, Zelenskyy; fails: Pearlman, 1.07 vs 1.22 s)", "R-TRL-40", hard=False)
    chk("ends on black (s)", bool(end_black) and (end_black[1] - end_black[0]) >= 1.4, round(end_black[1] - end_black[0], 2) if end_black else None, ">= 1.4, 3-5 preferred (median 3.7)", "R-TRL-54")
else:
    chk("picture length (s)", 55 <= pic_end <= 62, round(pic_end, 1), "55-62 (Adesanya 57.5, Grover 59.7; bumper 7.3 s is separate)", "R-TRL-02")
    chk("median shot (s)", 0.9 <= med <= 2.0, round(med, 2), "0.9-2.0 (1.06 and 1.9)", "R-CUT-01")
    chk("ends on black (s)", bool(end_black) and (end_black[1] - end_black[0]) >= 1.2, round(end_black[1] - end_black[0], 2) if end_black else None, ">= 1.2 (2022 clips 1.5)", "R-TRL-60")

chk("integrated loudness (LUFS)", -19.5 <= lufs <= -13.0, lufs, "-19.5 to -13 (7 of 8 openings; Tomlinson -24.9 is a quiet-hook outlier)", "R-SND-37", note="trailer window only, without the host message")
chk("true peak (dBTP)" if peak_kind == "true peak" else f"{peak_kind} (dBFS)", peak <= -0.5, peak, "<= -0.5 (measured -0.5 to -5.5)", "R-SND-37",
    note="ffmpeg ebur128=peak=true reports true peak and prints it as dBFS; treat the number as dBTP" if peak_kind == "true peak" else "this ffmpeg printed only a sample peak; true peak can read up to about 1 dB higher")
chk("frame rate", abs(fps - round(fps)) < 0.01 and round(fps) in (24, 25, 30), round(fps, 3), "24, 25 or 30 (DOAC 25; Zelenskyy 24)", "format", hard=False)
chk("first frame not black", not any(a <= 0.05 for a, _ in black), None, "no black at t=0 (guest in frame 1)", "R-TRL-05")
chk("audio present in first 0.5 s", len(rms) > 2 and max(rms[:2]) > -40, rms[:2], "voice on frame 1", "R-TRL-05", hard=False)

if mode == "current" and end_black:
    i0 = int(end_black[0] / 0.25)
    window = rms[max(0, i0 - 4): i0 + 4]
    boom = max(window) if window else -120
    after = rms[i0 + 4: i0 + 20]
    decay = (after[-1] if after else -120)
    chk("boom at the cut to black (dBFS, 0.25 s window)", boom >= -20, boom, ">= -20 (measured -11.7 to -22.7, R-SND-09, inferred from levels)", "R-TRL-53", hard=False, note="Pearlman and Zelenskyy have none and Tomlinson reads -22.7, so all three can warn; inferred, not heard")
    chk("boom decays below -40 dBFS within 4 s", decay <= -40 or len(after) < 12, decay, "<= -40 (measured -43 to -68)", "R-TRL-53", hard=False)
quiet = [i for i in range(len(rms)) if rms[i] < -40 and i * 0.25 > 1 and i * 0.25 < pic_end - 3]
chk("a near-silent beat (a 0.25 s window below -40 dBFS) before the end", len(quiet) > 0, round(quiet[0] * 0.25, 2) if quiet else None, "0.2-2.7 s in 5 of 8 openings, before the name hit", "R-TRL-39 / R-SND-07", hard=False)

hard = [c for c in checks if c["hard"]]
score = sum(c["pass"] for c in hard) / len(hard)
report = {"video": video, "mode": mode, "duration": round(dur, 2), "picture_end": round(pic_end, 2), "fps": round(fps, 3), "shots": len(shots), "cuts": cuts, "black": black, "lufs": lufs, "true_peak": peak, "peak_kind": peak_kind, "peak_unit": "dBTP" if peak_kind == "true peak" else "dBFS", "score_hard": round(score, 3), "checks": checks}
print(f"{video}\n mode={mode} picture_end={pic_end:.1f}s shots={len(shots)} median={med:.2f}s per10s={per10:.2f} LUFS={lufs} {peak_kind}={peak}")
for c in checks:
    print(f" [{'PASS' if c['pass'] else ('FAIL' if c['hard'] else 'warn')}] {c['check']}: {c['value']}  (expect {c['expect']}; {c['rule']})")
print(f" hard-check score {score:.0%} ({sum(c['pass'] for c in hard)}/{len(hard)})")
print("""
MANUAL CHECKLIST (watch the frames and listen; tick each)
 [ ] Hook: guest in the chair, speaking, in frame 1; never B-roll, an anchor or an announcer first (R-TRL-05/06)
 [ ] Hook words on screen from the first second if the era uses captions (R-TRL-09); no captions at all in the 2022 look
 [ ] Guest named 11-24 s in after a claim hook, 36-41 s after a value or demo hook; ident BEFORE the long story (R-TRL-17/18/24)
 [ ] One moment of value the viewer could keep; at least one item withheld (R-TRL-26/28)
 [ ] Low point colour-coded and followed by a lift, between 34% and 84% of the trailer (R-TRL-35/36)
 [ ] Two or more unpaid promises; last loop is the biggest; cut mid-clause or after a held host question (R-TRL-48/49/58)
 [ ] Every B-roll shot pictures a spoken word; nothing you cannot justify (R-BRL-01, R-TRL-66)
 [ ] No line changes meaning; every splice covered (R-TRL-62/63)
 [ ] Nothing over the face; captions beside it, key word 2-3x the connectives (R-CAP-07/08)
 [ ] Listen: music entry, near-silence before the hit, sub-bass boom on the black, dialogue always on top (R-TRL-39/53)""")
if outp:
    json.dump(report, open(outp, "w"), indent=1)
failed = [c["check"] for c in hard if not c["pass"]]
if failed:
    sys.stdout.flush()
    print(f"\n{len(failed)} hard check(s) FAILED: " + "; ".join(failed), file=sys.stderr)
    print("A FAIL is a prompt to look, not a verdict (docs/16-qa-checklist.md). Exit code 1" + (" suppressed by --no-fail-exit." if _a.no_fail_exit else "; use --no-fail-exit to always exit 0."), file=sys.stderr)
    if not _a.no_fail_exit:
        sys.exit(1)
