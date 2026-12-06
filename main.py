"""Hundred-play pitch jam entry: a four-line game pitch.

Writes the pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1 to 800 characters, exactly 4 lines, at most 120 words.
"""

import os

LINES = [
    "Name: Echo Orchard",
    "Hook: You grow a talking orchard where every fruit remembers the last player who picked it.",
    "Core loop: In the first 30 seconds you plant a seed, whisper it a secret, and watch it sprout a fruit shaped by your words.",
    "Why replay: Every seed's secret, season and soil mix is new, so no two orchards \u2014 and no two harvests \u2014 ever repeat.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def main():
    text = "\n".join(LINES)
    if not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(LINES) != 4:
        raise SystemExit(f"entry must be exactly 4 lines, got {len(LINES)}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entry is {words} words, over the {MAX_WORDS} limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file on disk must match exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from the pitch")


if __name__ == "__main__":
    main()
