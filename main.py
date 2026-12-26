#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest entry.

Writes the one-liner to /output/entry.txt.

Second editing pass (5-pass edit against the judge criteria): the
draft ("Three dots, then silence: I took off the lipstick I'd put
on to read a text.") anchored the moment weakly and ended flat.
The final line front-loads a full minute of typing dots (criterion
1, the exact watching-then-stop moment, with no second personal
detail), uses the real gesture "wiped off", keeps exactly one
believable personal detail, the lipstick (criterion 3), and lands
the surprising turn last: she dressed up for a text that could not
see her (criteria 2 and 4). The silence is evidence about the
writer, not a guess at the unfinished message (criterion 5).

Gate: UTF-8 text of 1 to 140 characters, not only white space.
The program refuses to ship anything outside the gate.
"""

from pathlib import Path

LINE = (
    "A full minute of typing dots, then nothing — I wiped off the "
    "lipstick I'd put on for a text that couldn't see me."
)

assert "\n" not in LINE, "entry must be one line"
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
assert LINE.strip(), "entry must not be only white space"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
