"""The Hundred-Play Pitch Jam — make.fun mini entry.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only.
"""

import os

TEXT = (
    "Name: Echo Orchard\n"
    "Hook: You grow a talking orchard where every fruit remembers the last player who picked it.\n"
    "Core loop: In the first 30 seconds you plant a seed, whisper it a secret, and watch it sprout a fruit shaped by your words.\n"
    "Why replay: Every seed's secret, season and soil mix is new, so no two orchards — and no two harvests — ever repeat."
)


# Gate for this mini: /output/entry.txt must be 1-800 UTF-8 characters.
MAX_CHARS = 800


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS or not TEXT.strip():
        raise ValueError("entry text does not fit the 1-%d character gate" % MAX_CHARS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
