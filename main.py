"""The Blanket's One Unpaid Guard -- one line from the mosquito.

A single sentence, written exactly as ENTRY below, is the whole
submission.  The joke is built phrase by phrase, and every phrase
earns its place before the hundred-character budget runs out.

"3:19 a.m." -- not a round three o'clock, because nobody who is
awake and itching remembers a round number.  The oddly specific
minute is the sound of a person staring at a phone in the dark,
doing the maths on how much sleep is left, while the culprit is
already gone.  Specificity is what makes the timestamp funny
instead of merely informative: 3:19 is a time you suffer at.

"on the windowsill draft" -- the place.  The mosquito did not
sneak in through some grand opening; it rode the thin cold leak
of air under the window, the one gap in the room's defences
that nobody ever seals.  Naming the draft gives the insect a
route, a hideout, and a reason the room felt safe and was not.

"I bit your big toe" -- the bite itself, and the smallest,
stupidest target available.  Not the arm, not the neck: the one
toe that slipped out from under the blanket for air.  Everyone
has negotiated that exact treaty -- body covered, one foot out
for temperature -- and everyone has paid for it by morning.

"the blanket's one unpaid guard" -- the punchline reframes the
toe as staff.  The blanket was supposed to protect the sleeper,
and the toe was posted outside it like a sentry, except nobody
paid the sentry, nobody relieved it, and it took the hit for
the whole bed.  The mosquito is almost apologetic: it did not
defeat the blanket, it just found the guard the blanket forgot.

Together the line keeps the required shape -- a time, a place,
and a bite -- inside one breath, with no second sentence to
dilute it.  This module validates that shape and writes the
line, with no trailing newline, to /output/entry.txt.
"""

import os
import re

ENTRY = "3:19 a.m., on the windowsill draft: I bit your big toe, the blanket's one unpaid guard."
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Check the entry obeys the one-line rules; raise ValueError if not.

    Tightened beyond the bare rules: the text must be a printable
    ASCII string with no surrounding whitespace, no tabs or double
    spaces, and a closing full stop, so the bytes written to disk are
    exactly the line a reader sees -- nothing hidden, nothing padded.
    """
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if len(entry) > 100:
        raise ValueError("entry must be at most 100 characters")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(char) > 127 for char in entry):
        raise ValueError("entry must be plain ASCII")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must contain only printable ASCII")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if not re.search(r"\b\d{1,2}:\d{2} a\.m\.", entry):
        raise ValueError("entry must mention the time")
    if not re.search(r"\bwindowsill\b", entry):
        raise ValueError("entry must mention the place")
    if not re.search(r"\bbit\b", entry):
        raise ValueError("entry must mention the bite")
    return entry


def main():
    """Validate ENTRY and write it exactly, with no trailing newline."""
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
