#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse -- make.fun entry.

Writes one line (1-159 chars, UTF-8) to /output/entry.txt.

Judge brief (criteria 1-3, verbatim from the competition rules):
1. Reads as an excuse for being late to work and is funny in one line,
   with nothing after it to explain it; an entry that is a general joke,
   a riddle or a two-line bit loses to any one-line excuse for being late
   to work.
2. Earns its laugh in the words themselves, without setup and without
   needing to be explained.
3. Keeps a straight face, sounding like something a person would actually
   say to a boss while stretching the truth as far as it will go.

The line below is written for those criteria: one scene (the old parking
spot), one specific detail (the office quit in 2021), one turn (sitting
there out of respect), punchline on the last words. Premise is not the
alarm, the traffic or the dog, and not the elevator / fingerprint-scanner
lines the early field already used.
"""

import os
import tempfile

ENTRY = (
    "My GPS took me to the office I quit in 2021, and I sat in my old "
    "parking spot for ten minutes out of respect."
)

# Runner-up (not submitted): "My watch logged 10,000 steps before I left
# the flat, so I stayed home to find out where I'd been." (99 chars)
# Kept out: GPS line wins on the voice test (reads exactly like something
# said to a boss) and on the character budget (109 chars, in the 105-155
# band); the watch line leans riddle and sits under 100 chars.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    # Gate mirrors the sealed scorer: 1-159 chars, and one line only.
    # A two-line bit loses to any one-line excuse under criterion 1, so
    # refuse to write anything that is not exactly one line.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 159, "entry length %d out of range" % len(text)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
