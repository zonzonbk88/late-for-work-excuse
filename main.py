#!/usr/bin/env python3
"""Entry for 'One Line Only: The Late-for-Work Excuse Contest' (make.fun).

Writes exactly one line of plain text to /output/entry.txt and prints that
same line to stdout: a single joke about being late to work. Standard
library only, no network, no reads outside the repo.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-120 characters,
not only whitespace. This entry is 119 characters, one line. The dash is a
plain ASCII hyphen so the entry is 119 characters AND 119 bytes — no
byte-vs-character counting ambiguity at the gate.

Why this line was chosen against the judge's brief: it names the lateness
and the office directly; the laugh comes from an absurd escalation (a goose
running a toll booth on the zebra crossing) sold by one concrete detail (one
sandwich); the twist pays off in the last clause; and a goose toll-booth is
nowhere near the dead traffic/alarm/flat-tyre material the brief bans.

Chosen device: Device 7 (absurd escalation) from the winners playbook.
Candidate C4 won the pairwise tournament 4-0, beating the self-referential
finalist C2, because the goose toll is a bigger, more concrete laugh than
the rehearsal gag: the escalation (seizing a crossing, charging a toll) is
visible in one breath, and "one sandwich I didn't have" is the single
checkable detail that makes the scene sound said at the office door rather
than invented. Polish changed "took" to "seized" for a more deliberate
takeover image, and swapped the em dash for an ASCII hyphen so the entry
counts identically in characters and bytes.
"""

import os

ENTRY = "Sorry I'm late - a goose seized the zebra crossing outside the office and charged a toll of one sandwich I didn't have."


def verify_entry():
    """Return the entry line after enforcing every bounty gate."""
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert len(ENTRY.encode("utf-8")) <= 120, "entry must be 1-120 bytes"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    return ENTRY


def write_entry(path="/output/entry.txt"):
    """Write the validated line to path and self-check what landed on disk."""
    line = verify_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Deterministic self-check: re-read the file and require an exact match.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "output file does not match the validated entry"
    assert written.count("\n") == 0, "output file must contain exactly one line"
    return line


def main():
    line = write_entry()
    print(line)


if __name__ == "__main__":
    main()
