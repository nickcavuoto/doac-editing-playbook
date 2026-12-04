#!/usr/bin/env python3
"""Fail if a private or personal reference survives in the repository.
Usage: python3 qa/leak_scan.py [root]        (exit 0 = clean, 1 = hits)
       python3 qa/leak_scan.py tools qa CHANGELOG.md      (paths relative to the repo root: scan only those)

Files and folders matched by the repository's .gitignore (.build/, .fonts-cache/, out/, *.pyc, fonts/*.ttf, *.wrap.html ...) are
skipped, because they never get published. Everything else is scanned.

Two layers:
  1. Generic checks that ship with the repo: absolute home paths, drive names, e-mail addresses, phone numbers,
     API-key shapes, file:// URLs, image file names in prose, metadata chunks inside PNG files, unexpected binaries.
  2. An optional local file, qa/private-patterns.txt (gitignored), with names and phrases the owner never wants to
     publish. See qa/private-patterns.example.txt. Nothing private is stored in this script."""
import re, sys, pathlib, fnmatch, struct

SKIP_DIRS = {".git", ".build", "node_modules", ".fonts-cache", "__pycache__"}
SKIP_FILES = {"leak_scan.py", "private-patterns.txt", "private-patterns.example.txt"}
TEXT = {".md", ".json", ".py", ".mjs", ".js", ".html", ".css", ".txt", ".yml", ".yaml", ".sh", ".svg", ".toml", ".csv"}
GENERIC = [
    r"/Users/[A-Za-z0-9._-]+", r"/home/[A-Za-z0-9._-]+", r"[A-Za-z]:\\Users\\", r"/Volumes/", r"~/\.[A-Za-z]",
    r"\.env\b", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}", r"\b\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b",
    r"\b(sk|pk)-[A-Za-z0-9]{16,}", r"\bghp_[A-Za-z0-9]{20,}", r"\bAKIA[0-9A-Z]{12,}", r"\bxox[abp]-[A-Za-z0-9-]{10,}", r"\bAIza[0-9A-Za-z_-]{20,}",
    r"claude\.ai/(artifact|chat|share)", r"(docs|drive)\.google\.com",
]
BINARY_OK = {".png"}
REPO = pathlib.Path(__file__).resolve().parent.parent
_args = sys.argv[1:]
_first = pathlib.Path(_args[0]).resolve() if _args else None
if _first is not None and _first.is_dir() and (_first / "qa").is_dir() and len(_args) == 1:
    root, targets = _first, [_first]            # a repo root: scan all of it
else:
    root = REPO                                 # otherwise the arguments are paths inside this repo
    targets = [pathlib.Path(a).resolve() for a in _args] or [REPO]

def load_private():
    out = []
    for name in ("private-patterns.txt",):
        f = root / "qa" / name
        if not f.exists(): continue
        for line in f.read_text(errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#"): continue
            allow = None
            if " => allow=" in line: line, allow = line.split(" => allow=", 1)
            out.append((re.compile(line, re.I), re.compile(allow, re.I) if allow else None))
    return out

def _load_gitignore():
    gi = root / ".gitignore"
    pats = []
    if gi.exists():
        for pat in gi.read_text().splitlines():
            pat = pat.strip()
            if pat and not pat.startswith(("#", "!")): pats.append(pat)
    return pats
GITIGNORE = _load_gitignore()

def gitignored(rel):
    """True if the repo-relative path rel matches a .gitignore pattern (simple glob subset: dir/, *.ext, path/glob, leading /)."""
    posix = rel.as_posix()
    for pat in GITIGNORE:
        anchored = pat.startswith("/") or ("/" in pat.rstrip("/"))
        pat = pat.lstrip("/")
        if pat.endswith("/"):
            d = pat[:-1]
            if anchored:
                if posix == d or posix.startswith(d + "/") or fnmatch.fnmatch(posix, d + "/*") : return True
            elif d in rel.parts[:-1] or (d in rel.parts): return True
        elif anchored:
            if fnmatch.fnmatch(posix, pat) or posix.startswith(pat + "/"): return True
        elif fnmatch.fnmatch(rel.name, pat) or any(fnmatch.fnmatch(part, pat) for part in rel.parts): return True
    return False

generic = re.compile("|".join(GENERIC), re.I)
private = load_private()
JPG_IN_PROSE = re.compile(r"[\w./-]+\.jpe?g\b|file://", re.I)
hits = 0
def hit(rel, i, tag, text):
    global hits
    hits += 1
    print(f"{rel}:{i}: [{tag}] {text.strip()[:140]}")

def candidates():
    seen = set()
    for t in targets:
        it = [t] if t.is_file() else sorted(t.rglob("*"))
        for p in it:
            if p not in seen: seen.add(p); yield p

for _t in targets:
    if not _t.exists(): print(f"warning: path not found, nothing scanned: {_t}", file=sys.stderr)
for p in candidates():
    if p.is_dir() or any(d in p.parts for d in SKIP_DIRS) or p.name in SKIP_FILES: continue
    try: rel = p.relative_to(root)
    except ValueError: print(f"skipping {p}: not inside {root}", file=sys.stderr); continue
    if gitignored(rel): continue
    suf = p.suffix.lower()
    if suf == ".png":
        try: b = p.read_bytes()
        except OSError: continue
        i = 8
        while i + 8 <= len(b):
            n = struct.unpack(">I", b[i:i + 4])[0]; t = b[i + 4:i + 8].decode("latin1")
            if t in ("tEXt", "iTXt", "zTXt", "eXIf"): hit(rel, 0, "PNG metadata chunk " + t, b[i + 8:i + 8 + 80].decode("latin1", "replace"))
            i += 12 + n
        continue
    if suf not in TEXT:
        if suf and suf not in BINARY_OK: hit(rel, 0, "unexpected binary or media file", p.name)
        continue
    try: lines = p.read_text(errors="ignore").splitlines()
    except OSError: continue
    for i, line in enumerate(lines, 1):
        m = generic.search(line)
        if m and not (m.group(0) == ".env" and "gitignore" in line.lower()): hit(rel, i, m.group(0), line)
        elif suf in (".md", ".json") and JPG_IN_PROSE.search(line): hit(rel, i, "image file name or file URL", line)
        else:
            for rx, allow in private:
                m = rx.search(line)
                if m and not (allow and allow.search(line)): hit(rel, i, m.group(0), line); break
print(f"\n{hits} hit(s)" + ("" if private else "   (no qa/private-patterns.txt: only the generic checks ran)"))
sys.exit(1 if hits else 0)
