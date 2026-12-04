#!/usr/bin/env python3
"""Turn an overlay plan (overlays.json) into the captions.json that tools/caption_clear.py reads.

Why: tools/caption_clear.py needs one pixel box per caption ({"start","end","bbox":[x0,y0,x1,y1]}). The overlay plan only has
component names and props, so this script renders each caption overlay with headless Chrome on a transparent background (the same
renderer as components/_lib/render.py) and measures the box that contains every visible pixel (ffmpeg alpha + cropdetect). The box
is the union over a few sample times, so the full word stack is included even though it builds word by word.

Usage:
  python3 tools/overlays_to_captions.py overlays.json -o captions.json
  python3 tools/overlays_to_captions.py overlays.json -o captions.json --scale-to 1080x1920     # if the video is not the plan frame size
  python3 tools/overlays_to_captions.py overlays.json --components word-stack-caption,host-question-caption,number-display --samples 4
  python3 tools/caption_clear.py video.mp4 captions.json --every 5

Options:
  -o, --out        output path (default captions.json)
  --components     comma-separated component names to include (default: the caption components word-stack-caption,
                   host-question-caption, number-display), or "all" for every overlay
  --samples N      render N frames per overlay at 60-95 percent of its length and take the union (default 3)
  --scale-to WxH   multiply the boxes so they are in the pixels of a video of this size (default: the plan's "frame")

Times in captions.json are the overlay's start and end in seconds on the video timeline. The overlay is rendered at local time
t - start. Needs Chrome or Chromium, ffmpeg and ffprobe (no Pillow). Overlays whose component draws nothing at the sample times are
reported and skipped. The box is a measurement of the rendered pixels, not a guess; it does not include the soft shadow beyond
the alpha threshold. caption_clear.py then grows the detected face by 15 percent and fails on any overlap (see its docstring)."""
import argparse, json, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "components/_lib"))
CAPTION_COMPONENTS = ("word-stack-caption", "host-question-caption", "number-display")


def alpha_box(png):
    """Bounding box (x0, y0, x1, y1) of every pixel with alpha above 2/255, or None if the image is empty."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loop", "1", "-t", "0.3", "-i", str(png), "-vf",
                        "alphaextract,format=gray,cropdetect=limit=2:round=1:reset=1", "-f", "null", "-"],
                       capture_output=True, text=True)
    boxes = re.findall(r"x1:(\d+) x2:(\d+) y1:(\d+) y2:(\d+)", r.stderr)
    if not boxes:
        return None
    x1, x2, y1, y2 = (int(v) for v in boxes[-1])
    return [x1, y1, x2 + 1, y2 + 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("overlays", help="overlays.json (the format read by qa/check_design.py)")
    ap.add_argument("-o", "--out", default="captions.json")
    ap.add_argument("--components", default=",".join(CAPTION_COMPONENTS))
    ap.add_argument("--samples", type=int, default=3)
    ap.add_argument("--scale-to", help="WxH of the video the boxes will be checked against")
    a = ap.parse_args()
    plan = json.loads(pathlib.Path(a.overlays).read_text())
    fw, fh = plan.get("frame", [1920, 1080])
    sw, sh = (int(v) for v in a.scale_to.lower().split("x")) if a.scale_to else (fw, fh)
    want = None if a.components == "all" else set(a.components.split(","))
    fps = plan.get("fps", 25)
    from render import shot  # components/_lib/render.py
    caps, skipped = [], []
    with tempfile.TemporaryDirectory(prefix="doac-o2c-") as tmp:
        for o in plan.get("overlays", []):
            name = o.get("component")
            if want is not None and name not in want:
                continue
            props = json.loads(json.dumps(o.get("props", {})))
            schema = json.loads((ROOT / "components" / name / "props.schema.json").read_text())
            if "plate" in schema.get("properties", {}):
                props["plate"] = "none"   # transparent overlay, no stand-in picture behind it
            dur = o["end"] - o["start"]
            box = None
            for k in range(max(1, a.samples)):
                frac = 0.6 + 0.35 * (k / max(1, a.samples - 1)) if a.samples > 1 else 0.95
                png = pathlib.Path(tmp) / f"{o.get('id', name)}-{k}.png"
                shot(name, props, round(max(0.0, dur * frac), 3), (fw, fh), png, True, fps)
                b = alpha_box(png)
                if b:
                    box = b if box is None else [min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3])]
            if box is None:
                skipped.append(o.get("id", name))
                continue
            sx, sy = sw / fw, sh / fh
            caps.append({"id": o.get("id"), "component": name, "start": o["start"], "end": o["end"],
                         "bbox": [round(box[0] * sx), round(box[1] * sy), round(box[2] * sx), round(box[3] * sy)]})
    pathlib.Path(a.out).write_text(json.dumps(caps, indent=1))
    print(f"wrote {a.out}: {len(caps)} caption box(es) in {sw}x{sh} pixels" + (f"; nothing visible for {skipped}" if skipped else ""))


if __name__ == "__main__":
    main()
