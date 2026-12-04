#!/usr/bin/env python3
"""Check that no caption box overlaps a detected face in a rendered video (R-CAP-07/08).
Usage: python3 tools/caption_clear.py video.mp4 captions.json [--every 5] [--margin 0.15]
captions.json = [{"start":0.0,"end":1.8,"bbox":[x0,y0,x1,y1]}, ...]   (pixels of the rendered video frame)
Face = OpenCV Haar frontal detector on a 640 px wide copy, grown by --margin (fraction) to cover beard, neck and hair.
Needs: pip install opencv-python.  Exit 1 if any overlap. Haar misses turned or small faces: eyeball flagged and unflagged shots too."""
import json, sys
import cv2
a = sys.argv[1:]
if len(a) < 2: sys.exit(__doc__)
every = int(a[a.index("--every") + 1]) if "--every" in a else 5
margin = float(a[a.index("--margin") + 1]) if "--margin" in a else 0.15
caps = json.load(open(a[1])); cap = cv2.VideoCapture(a[0])
fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); W = cap.get(cv2.CAP_PROP_FRAME_WIDTH); H = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
bad, checked = [], 0
for f in range(0, n, every):
    t = f / fps; act = [c for c in caps if c["start"] <= t <= c["end"]]
    if not act: continue
    cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, fr = cap.read()
    if not ok: continue
    sc = 640 / W; g = cv2.cvtColor(cv2.resize(fr, (640, int(H * sc))), cv2.COLOR_BGR2GRAY)
    fs = casc.detectMultiScale(g, 1.1, 4, minSize=(40, 40)); checked += 1
    for (x, y, w, h) in fs:
        fx0, fy0, fx1, fy1 = (x - w * margin) / sc, (y - h * margin) / sc, (x + w * (1 + margin)) / sc, (y + h * (1 + margin)) / sc
        for c in act:
            x0, y0, x1, y1 = c["bbox"]
            if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0: bad.append((round(t, 2), c["bbox"], [round(fx0), round(fy0), round(fx1), round(fy1)]))
print(f"frames checked {checked}, overlaps {len(bad)}")
for b in bad[:30]: print("OVERLAP t=%s caption=%s face=%s" % b)
sys.exit(1 if bad else 0)
