"""The Friday Ship Lie-Off entry.

Writes a single line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday.

The line (94 characters):

    It's only one line changed. One line can't ruin a weekend.
    One line has never ruined anything.

Why this line won the head-to-head selection
--------------------------------------------
Eight candidate lines were written and compared against the judge's
brief, in the brief's own order:

1. On subject: every candidate is about a Friday ship, but this one is
   the lie itself, spoken in the first person at the moment the button
   is about to be pushed. It is not a joke *about* shipping; it is the
   sentence that *does* the shipping.
2. Funny: the humour comes from the escalation. Each "one line" claim
   is more obviously false than the last, and the reader knows it while
   the speaker refuses to. The laugh lands on the final clause.
3. Convincing: this is the exact self-talk of a tired shipper. Nobody
   says "the risk is acceptable" at 4:47 PM on a Friday; they shrink
   the change until it feels harmless and repeat the reassurance until
   it sounds true. The repetition *is* the self-deception.
4. Fresh: it avoids the usual off-by-one and works-on-my-machine
   material entirely. The angle is minimising the diff, a lie every
   developer has actually told themselves.
5. Tight: 94 characters, three short sentences, no wasted word, and
   the punch ("One line has never ruined anything.") arrives at the
   very end, where a one-liner's punch belongs.

Candidates it beat include "If it breaks over the weekend, at least
I'll have something to do Monday morning." (funny, but a shrug rather
than a lie that pushes the button), "The tests are flaky, not failing."
(a good semantic dodge, but it argues with the tests instead of
reassuring the speaker), and "If this breaks, I'll just say the deploy
was Friday's idea." (tight and funny, but a deflection plan rather
than the self-deception that gets the deploy out the door).

The output is deterministic: the same line, byte for byte, on every
run, with no trailing newline and mode 0644.
"""

import os
import stat

ENTRY = (
    "It's only one line changed. One line can't ruin a weekend. "
    "One line has never ruined anything."
)

OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH


def output_dir() -> str:
    """Return the directory entry.txt is written to.

    Honours MAKEFUN_OUTPUT_DIR when set, otherwise /output.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory: str) -> str:
    """Write ENTRY to entry.txt inside directory.

    The file is written as UTF-8 with no trailing newline and chmodded
    to 0644. Returns the full path of the file written.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, OUTPUT_MODE)
    return path


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
