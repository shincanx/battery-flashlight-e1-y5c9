"""
The Charger Was in Your Hand

A small comedy entry told from the point of view of a phone
battery that has reached twelve percent and has decided, quite
reasonably, that it has seen enough for one evening.

The joke turns on a familiar piece of human choreography.
The battery warning appears, panic arrives on schedule, and
the owner begins hunting for a charger with the seriousness
of a detective entering a darkened crime scene.

Except the charger is already in their hand.

It was in their hand the whole time, dangling there like a
prop nobody remembered picking up, while its owner prepared
to switch on the flashlight and search the room for it.

That flashlight, of course, would have burned through the
very last of the battery it was meant to save, which gives
the phone every excuse to clock out early and retire.

Twelve percent is not empty. Twelve percent is a choice.
It is the battery looking at the plan, doing the maths,
and politely declining to participate any further.

So the entry gives the battery a voice, a pension, and a
front-row seat to the search party it caused by leaving.

The humour is in the reversal: the device is not failing,
it is resigning, and the human holding the solution is
about to make everything worse with confidence.

This program writes that single line, exactly as drafted,
into entry.txt inside the output directory provided by the
environment, creating the directory first if it is missing.

No network, no dependencies, no drama beyond the twelve
percent that started all of this in the first place.

Revision note: the retirement is final, the flashlight
search party is cancelled, and the charger gets the last
word simply by having been there all along, unnoticed.
"""

import os
from pathlib import Path

ENTRY = "I didn't die at 12%, I retired — you were about to open the flashlight to look for the charger you were holding."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
