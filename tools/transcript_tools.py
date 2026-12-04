#!/usr/bin/env python3
"""Normalise a transcript to the repo's raw words format (the input of tools/harvest_quotes.py).

Output format ("raw words", seconds):
  {"source": "<where it came from>", "words": [{"text": "word", "start": 1.20, "end": 1.48, "speaker": "A"}, ...]}

Accepted input (auto-detected):
  - raw words        {"words":[{"text","start","end"[,"speaker"]}]} or a bare list of those (seconds)
  - process words    process/schemas/words.json format: {"words":[{"id","t0","t1","text","speaker"}]} (seconds)
  - AssemblyAI JSON  words with start/end in milliseconds
  - Whisper verbose_json  segments[].words[] with "word", "start", "end"
  - SRT              word timing is interpolated inside each subtitle block
No network and no API key needed.

Examples:
  python3 tools/transcript_tools.py raw-transcript.json words.json
  python3 tools/transcript_tools.py process/examples/words.json words.raw.json     # process format -> raw format
  python3 tools/harvest_quotes.py tools/sample/words.sample.json --top 5            # tiny fictional sample

load_words(path) is imported by tools/harvest_quotes.py so both tools accept the same files."""
import argparse, json, pathlib, re, sys

FORMATS = ("raw words {\"words\":[{\"text\",\"start\",\"end\"}]} (seconds); process words {\"words\":[{\"id\",\"t0\",\"t1\",\"text\"}]} "
           "(seconds); AssemblyAI JSON (milliseconds); Whisper verbose_json (segments[].words[]); or .srt")


class FormatError(ValueError):
    pass


def from_assembly(d):
    return [{"text": w["text"], "start": w["start"] / 1000, "end": w["end"] / 1000, "speaker": w.get("speaker") or "A"} for w in d["words"]]


def from_whisper(d):
    out = []
    for s in d.get("segments", []):
        for w in s.get("words", []): out.append({"text": w["word"].strip(), "start": w["start"], "end": w["end"], "speaker": "A"})
    return out or [{"text": w["word"].strip(), "start": w["start"], "end": w["end"], "speaker": "A"} for w in d.get("words", [])]


def from_process(words):
    return [{"text": w["text"], "start": w["t0"], "end": w["t1"], "speaker": w.get("speaker", "A")} for w in words]


def from_raw(words):
    return [{"text": w["text"], "start": w["start"], "end": w["end"], "speaker": w.get("speaker", "A")} for w in words]


def ts(s):
    h, m, r = s.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(r)


def from_srt(txt):
    out = []
    for blk in re.split(r"\n\s*\n", txt.strip()):
        ln = blk.splitlines()
        m = re.match(r"(\S+) --> (\S+)", ln[1] if len(ln) > 1 else "")
        if not m: continue
        a, b = ts(m.group(1)), ts(m.group(2)); ws = " ".join(ln[2:]).split()
        for i, w in enumerate(ws): out.append({"text": w, "start": round(a + (b - a) * i / len(ws), 3), "end": round(a + (b - a) * (i + 1) / len(ws), 3), "speaker": "A"})
    return out


def parse(text, suffix=""):
    """Return (words, detected_kind). Raises FormatError with a message that names the expected formats."""
    if suffix.lower() == ".srt": return from_srt(text), "srt"
    try: d = json.loads(text)
    except ValueError as e: raise FormatError(f"not valid JSON ({e}). Expected {FORMATS}")
    words = d.get("words") if isinstance(d, dict) else d
    if isinstance(words, list) and words and isinstance(words[0], dict):
        w0 = words[0]
        if "t0" in w0 and "t1" in w0 and "text" in w0: return from_process(words), "process words"
        if "text" in w0 and "start" in w0 and "end" in w0:
            hint = isinstance(d, dict) and any(k in d for k in ("utterances", "audio_url", "audio_duration", "status"))
            if hint or ("confidence" in w0 and all(isinstance(w.get("start"), int) for w in words)): return from_assembly({"words": words}), "assemblyai"
            return from_raw(words), "raw words"
        if "word" in w0 and "start" in w0: return from_whisper({"words": words}), "whisper"
    if isinstance(d, dict) and isinstance(d.get("segments"), list):
        out = from_whisper(d)
        if out: return out, "whisper"
    keys = sorted(words[0]) if isinstance(words, list) and words and isinstance(words[0], dict) else None
    raise FormatError(f"unrecognised word file (first word has keys {keys}). Expected {FORMATS}")


def load_words(path):
    """Load any supported transcript file and return (list of {text,start,end,speaker}, kind). Exits with a clear message on a bad file."""
    p = pathlib.Path(path)
    if not p.is_file(): raise SystemExit(f"error: transcript file not found: {path}")
    try: words, kind = parse(p.read_text(errors="replace"), p.suffix)
    except FormatError as e: raise SystemExit(f"error: {path}: {e}")
    except (KeyError, TypeError, IndexError) as e: raise SystemExit(f"error: {path}: a word is missing field {e}. Expected {FORMATS}")
    if not words: raise SystemExit(f"error: {path}: no words found. Expected {FORMATS}")
    return words, kind


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="transcript file (.json or .srt)")
    ap.add_argument("output", help="where to write the raw words JSON")
    a = ap.parse_args(argv)
    words, kind = load_words(a.input)
    pathlib.Path(a.output).write_text(json.dumps({"source": kind, "words": words}, indent=1))
    print(f"{len(words)} words from {kind}, {words[-1]['end']:.1f} s -> {a.output}")


if __name__ == "__main__":
    main()
