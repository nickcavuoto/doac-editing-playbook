#!/usr/bin/env python3
"""Render a component to PNG with headless Chrome (no other dependency).
  python3 components/_lib/render.py word-stack-caption --t 1.4 --out out/a.png            # uses sample.props.json
  python3 components/_lib/render.py word-stack-caption --props my.json --t 2 --size 1920x1080 --transparent --out a.png
  python3 components/_lib/render.py word-stack-caption --sequence 0:3 --fps 25 --outdir out/seq   # PNG per frame
Set CHROME=/path/to/chrome if auto-detection fails. --transparent writes an alpha PNG (props.plate should be 'none')."""
import argparse, json, os, pathlib, subprocess, sys, urllib.parse, shutil, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]
CANDS = [os.environ.get("CHROME", ""), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
         "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser", "chrome", "chromium"]
def chrome():
    for c in CANDS:
        if c and (pathlib.Path(c).exists() or shutil.which(c)):
            return c
    sys.exit("Chrome/Chromium not found. Set CHROME=/path/to/chrome")
def shot(comp, props, t, size, out, transparent, fps=25):
    tpl = ROOT / "components" / comp / "template.html"
    if not tpl.exists(): sys.exit(f"no template: {tpl}")
    url = f"file://{tpl}?t={t}&fps={fps}#props=" + urllib.parse.quote(json.dumps(props))
    w, h = size
    # Headless Chrome (new headless) reports innerHeight = window height - 87 while the page loads, then resizes the viewport to the full window height
    # at capture time. Two consequences: a component that reads the frame size on load and one that lays out in % disagree by about 12%, and anything
    # taller than the initial viewport can be left unpainted at the bottom. Fix: (1) load the template inside an iframe of EXACTLY w x h pixels, whose
    # viewport never changes, so innerWidth/innerHeight and every % layout agree with the frame size at load and at capture; (2) ask Chrome for a window
    # 87 px taller than the frame so the outer viewport already covers the frame at load, then crop the screenshot back to w x h.
    # No component needs a resize or innerHeight workaround.
    import html as _html
    PAD = 87
    out = pathlib.Path(out).resolve(); out.parent.mkdir(parents=True, exist_ok=True)
    # The wrap page and the raw screenshot are scratch files: they live in a private temp directory (never next to the output or inside a
    # component folder) and the directory is removed in the finally block even if Chrome fails, times out or is interrupted.
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="doac-render-"))
    try:
        wrap = tmp / "wrap.html"
        wrap.write_text('<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:transparent;overflow:hidden}'
                        'iframe{position:absolute;left:0;top:0;width:%dpx;height:%dpx;border:0;background:transparent}</style><iframe src="%s"></iframe>' % (w, h, _html.escape(url, quote=True)))
        cmd = [chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--no-sandbox",
               "--allow-file-access-from-files", "--virtual-time-budget=1500", f"--window-size={w},{h + PAD}"]
        if transparent: cmd.append("--default-background-color=00000000")
        raw = tmp / "raw.png"
        cmd += [f"--screenshot={raw}", "file://" + str(wrap)]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        except subprocess.TimeoutExpired:
            sys.exit("render failed: Chrome did not finish within 60 s")
        if not raw.exists(): sys.exit("render failed: " + r.stderr[-400:])
        c = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", f"crop={w}:{h}:0:0", "-frames:v", "1", str(out)], capture_output=True, text=True)
        if not out.exists(): sys.exit("crop failed (ffmpeg needed): " + c.stderr[-300:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("component"); ap.add_argument("--props"); ap.add_argument("--t", type=float, default=0.0)
    ap.add_argument("--size", default="1280x720"); ap.add_argument("--out", default="out/frame.png")
    ap.add_argument("--transparent", action="store_true"); ap.add_argument("--fps", type=float, default=25)
    ap.add_argument("--sequence", help="start:end seconds"); ap.add_argument("--outdir", default="out/seq")
    a = ap.parse_args()
    pf = pathlib.Path(a.props) if a.props else ROOT / "components" / a.component / "sample.props.json"
    props = json.loads(pf.read_text()); size = tuple(int(x) for x in a.size.split("x"))
    if a.sequence:
        s, e = (float(x) for x in a.sequence.split(":")); n = int(round((e - s) * a.fps))
        for i in range(n):
            shot(a.component, props, round(s + i / a.fps, 4), size, f"{a.outdir}/f{i:05d}.png", a.transparent, a.fps)
        print(f"wrote {n} frames to {a.outdir}")
    else:
        shot(a.component, props, a.t, size, a.out, a.transparent, a.fps); print("wrote", a.out)
if __name__ == "__main__": main()
