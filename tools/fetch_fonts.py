#!/usr/bin/env python3
"""Download the open-licence (SIL OFL) stand-in fonts used by the component library into ./fonts/.

No font file ships with this repository, and DOAC's own typefaces are unknown (docs/07-captions-typography.md, R-CAP-17).
This script NEEDS NETWORK ACCESS (it downloads from raw.githubusercontent.com, the google/fonts repository, OFL families only).
Files that already exist are skipped. The exit code is non-zero if any download fails.

Usage:
  python3 tools/fetch_fonts.py             # download what is missing into fonts/
  python3 tools/fetch_fonts.py --dry-run   # list the URLs and what is already present; no network, writes nothing
  python3 tools/fetch_fonts.py --help"""
import argparse, pathlib, sys, urllib.request
root = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = {
    "Inter-Var.ttf": "inter/Inter%5Bopsz%2Cwght%5D.ttf",
    "InstrumentSerif-Regular.ttf": "instrumentserif/InstrumentSerif-Regular.ttf",
    "InstrumentSerif-Italic.ttf": "instrumentserif/InstrumentSerif-Italic.ttf",
    "ArchivoBlack-Regular.ttf": "archivoblack/ArchivoBlack-Regular.ttf",
    "Oswald-Var.ttf": "oswald/Oswald%5Bwght%5D.ttf",
    "Lora-Var.ttf": "lora/Lora%5Bwght%5D.ttf",
    "BebasNeue-Regular.ttf": "bebasneue/BebasNeue-Regular.ttf",
    "JetBrainsMono-Variable.ttf": "jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="list URLs and present/missing status; no network, no files written")
    ap.add_argument("--timeout", type=float, default=60, help="seconds per download (default 60)")
    a = ap.parse_args(argv)
    out = root / "fonts"
    if not a.dry_run: out.mkdir(exist_ok=True)
    failed = 0
    for name, rel in FONTS.items():
        dst = out / name
        if dst.exists():
            print("have   ", name); continue
        if a.dry_run:
            print("missing", name, "<-", BASE + rel); continue
        try:
            with urllib.request.urlopen(BASE + rel, timeout=a.timeout) as r:
                data = r.read()
            if not data: raise OSError("empty response")
            tmp = dst.with_name(dst.name + ".part")
            tmp.write_bytes(data); tmp.replace(dst)
            print("got    ", name)
        except Exception as e:
            failed += 1
            print("FAIL   ", name, e, file=sys.stderr)
    print("Fonts are SIL Open Font License 1.1: https://openfontlicense.org")
    if failed:
        print(f"{failed} of {len(FONTS)} download(s) failed (this script needs network access). Re-run it, or save the files into fonts/ by hand.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
