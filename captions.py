#!/usr/bin/env python3
"""Validate a reviewed Tamil/English cue manifest and export UTF-8 English SRT."""
import argparse
import json
import sys
from pathlib import Path

def timestamp(ms):
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def convert(data):
    duration = data["duration_ms"]
    if type(duration) is not int or duration <= 0:
        raise ValueError("duration_ms must be a positive integer")
    cues = data["cues"]
    if not isinstance(cues, list) or not cues:
        raise ValueError("cues must be a nonempty list")
    blocks, warnings = [], []
    previous = 0
    for i, cue in enumerate(cues, 1):
        start, end = cue["start_ms"], cue["end_ms"]
        if type(start) is not int or type(end) is not int or not previous <= start < end <= duration:
            raise ValueError(f"Cue {i}: invalid, overlapping, or out-of-bounds timing")
        en = cue["en"]
        if not isinstance(en, str) or not en.strip() or any(not x.strip() for x in en.splitlines()):
            raise ValueError(f"Cue {i}: empty caption or blank line")
        en = en.strip().replace("\r\n", "\n").replace("\r", "\n")
        if len(en.splitlines()) > 2 or any(len(x) > 40 for x in en.splitlines()):
            warnings.append(f"Cue {i}: check line length")
        if len(en.replace("\n", " ")) * 1000 / (end-start) > 20:
            warnings.append(f"Cue {i}: check reading speed")
        if not 700 <= end-start <= 4000:
            warnings.append(f"Cue {i}: check duration")
        blocks.append(f"{i}\n{timestamp(start)} --> {timestamp(end)}\n{en}")
        previous = end
    return "\n\n".join(blocks) + "\n", warnings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        srt, warnings = convert(data)
        args.output.write_text(srt, encoding="utf-8")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    for warning in warnings:
        print("Warning:", warning, file=sys.stderr)

if __name__ == "__main__":
    main()
