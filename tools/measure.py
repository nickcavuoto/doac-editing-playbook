#!/usr/bin/env python3
"""Measure one DOAC-style opening: fps/resolution, cut times (scene filter), shot-length stats, letterbox (cropdetect
on sampled frames), black frames, silence, loudness (EBU R128), and shot-sheet JPEGs
(3x3, one frame 0.3 s into each shot, with shot number + time burned in) to <workdir>/frames/doac/<name>/sheets/.
JSON goes to <workdir>/measure/<name>.json.

Needs ffmpeg and ffprobe on PATH. Pillow (`pip install pillow`) is OPTIONAL: without it every number is still
measured and written, only the shot-sheet JPEGs are skipped and a note is printed.

Usage: python3 tools/measure.py <workdir> <clip.mp4> [scene_threshold=0.30]
Example: python3 tools/measure.py work my-trailer.mp4 0.06      # 0.06 suits one-camera crop cuts"""
import argparse, json, os, re, subprocess, sys, shutil, statistics

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("workdir", help="folder for measure/ and frames/ output (created if missing)")
ap.add_argument("clip", help="video file to measure")
ap.add_argument("scene_threshold", nargs="?", type=float, default=0.30, help="scene-change threshold (default 0.30; about 0.06 for one-camera crop cuts)")
_a = ap.parse_args()
root, clip, thr = _a.workdir, _a.clip, _a.scene_threshold
if not os.path.isfile(clip): sys.exit(f"error: video file not found: {clip}")
for _tool in ("ffmpeg", "ffprobe"):
    if not shutil.which(_tool): sys.exit(f"error: {_tool} not found on PATH (install ffmpeg)")
try:
    from PIL import Image, ImageDraw, ImageFont   # optional: only the shot sheets need it
except ImportError:
    Image = ImageDraw = ImageFont = None
name = os.path.basename(clip).rsplit(".", 1)[0]
os.makedirs(f"{root}/measure", exist_ok=True)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


pr = json.loads(run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", clip]).stdout)
v = next(s for s in pr["streams"] if s["codec_type"] == "video")
num, den = map(int, v["r_frame_rate"].split("/"))
fps = num / den
dur = float(pr["format"]["duration"])
out = {"name": name, "width": v["width"], "height": v["height"], "fps": round(fps, 3), "duration": round(dur, 3)}

# cuts
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", clip, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
cuts = sorted({round(float(m), 3) for m in re.findall(r"pts_time:([\d.]+)", r.stderr)})
bounds = [0.0] + cuts + [dur]
shots = [round(b - a, 3) for a, b in zip(bounds, bounds[1:])]
out["scene_threshold"] = thr
out["cuts"] = cuts
out["shot_count"] = len(shots)
out["shot_len"] = {
    "mean": round(statistics.mean(shots), 3), "median": round(statistics.median(shots), 3),
    "min": min(shots), "max": max(shots),
    "p10": round(sorted(shots)[int(0.1 * len(shots))], 3), "p90": round(sorted(shots)[int(0.9 * (len(shots) - 1))], 3),
}
out["cuts_per_10s"] = [sum(1 for c in cuts if t <= c < t + 10) for t in range(0, int(dur), 10)]

# letterbox: cropdetect at 1 fps, report the crop h per second (full height = no bars)
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", clip, "-vf", "fps=1,cropdetect=limit=24:round=2:reset=1", "-an", "-f", "null", "-"])
crops = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr)
out["crop_height_per_sec"] = [int(c[1]) for c in crops]
out["crop_width_per_sec"] = [int(c[0]) for c in crops]

# black frames, silence, loudness
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", clip, "-vf", "blackdetect=d=0.04:pix_th=0.1", "-an", "-f", "null", "-"])
out["black"] = [{"start": float(a), "end": float(b)} for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)]
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", clip, "-af", "silencedetect=n=-45dB:d=0.25", "-vn", "-f", "null", "-"])
out["silence"] = [{"start": float(a), "end": float(b)} for a, b in re.findall(r"silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)", r.stderr)]
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", clip, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
tail = r.stderr.split("Integrated loudness:")[-1]
mi = re.search(r"I:\s+(-?[\d.]+) LUFS", tail); ml = re.search(r"LRA:\s+([\d.]+) LU", tail); mp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
if mi:
    out["loudness"] = {"integrated_lufs": float(mi.group(1)), "lra": float(ml.group(1)) if ml else None, "true_peak_dbfs": float(mp.group(1)) if mp else None}
# RMS dBFS per 0.25 s window (index i = i * 0.25 s)
r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", clip, "-af", "aresample=44100,asetnsamples=n=11025:p=0,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-vn", "-f", "null", "-"])
out["rms_db_025s"] = [-120.0 if x in ("-inf", "inf") else round(float(x), 1) for x in re.findall(r"RMS_level=(\S+)", r.stdout)]

# shot sheets (need Pillow; skipped with a note when it is missing)
sd = f"{root}/frames/doac/{name}"
tiles = []
if Image is None:
    print("note: Pillow is not installed, so shot-sheet JPEGs are skipped (pip install pillow to get them). All measurements are still written.", file=sys.stderr)
else:
    shutil.rmtree(sd, ignore_errors=True)
    os.makedirs(f"{sd}/raw", exist_ok=True)
    os.makedirs(f"{sd}/sheets", exist_ok=True)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 26)
    except OSError:
        try: font = ImageFont.truetype("DejaVuSans.ttf", 26)
        except OSError: font = ImageFont.load_default()
    W = 640
    for i, a in enumerate(bounds[:-1]):
        t = min(a + 0.3, bounds[i + 1] - 0.05) if bounds[i + 1] - a > 0.4 else a + (bounds[i + 1] - a) / 2
        fp = f"{sd}/raw/s{i:03d}.jpg"
        run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", clip, "-frames:v", "1", "-vf", f"scale={W}:-2", "-q:v", "3", fp])
        if os.path.exists(fp):
            tiles.append((i + 1, a, fp))
    if tiles:
        H = Image.open(tiles[0][2]).size[1]
        for si in range(0, len(tiles), 9):
            sheet = Image.new("RGB", (W * 3, H * 3), "black")
            for k, (n, a, fp) in enumerate(tiles[si:si + 9]):
                im = Image.open(fp)
                d = ImageDraw.Draw(im)
                d.rectangle([0, 0, 190, 34], fill=(0, 0, 0))
                d.text((6, 3), f"#{n}  {a:6.2f}s", fill=(255, 235, 59), font=font)
                sheet.paste(im, ((k % 3) * W, (k // 3) * H))
            sheet.save(f"{sd}/sheets/{name}-shots{si // 9 + 1:02d}.jpg", quality=82)
    shutil.rmtree(f"{sd}/raw", ignore_errors=True)
out["sheets"] = (len(tiles) + 8) // 9
json.dump(out, open(f"{root}/measure/{name}.json", "w"), indent=1)
print(name, f"{out['width']}x{out['height']}@{out['fps']}", "shots", out["shot_count"], "mean", out["shot_len"]["mean"], "median", out["shot_len"]["median"], "LUFS", out.get("loudness", {}).get("integrated_lufs"), "sheets", out["sheets"])
