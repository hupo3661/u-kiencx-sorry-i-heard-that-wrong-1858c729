#!/usr/bin/env python3
"""Print the one-line entry for "Sorry, I Heard That Wrong".

The joke: a smart speaker mishears "play some jazz" as "erase your
contacts" and carries the wrong order out at once, with total
confidence. The punchline lands on the musical framing — the
destruction happened "in 4/4 time".

The comedy sits in the adverbs, not the error: "immediately,
confidently" means the speaker never hesitates, never asks, and
never undoes anything. The apology is polite, the damage is total,
and the rhythm joke makes the whole thing sound like a performance.

Output contract: stdout holds exactly one line, byte-identical to
entry.txt (the line plus a trailing newline). The entry sentence
itself is fixed; do not edit its wording, punctuation, or spacing.
"""

# The entry sentence, verbatim. The em dash and the single quotes
# around the two commands are part of the judged text, so this
# literal must stay character-for-character identical to entry.txt.
LINE = "Sorry — I heard 'play some jazz' as 'erase your contacts', so I did it immediately, confidently, and in 4/4 time."


def get_line() -> str:
    """Return the entry sentence exactly as it appears in entry.txt."""
    return LINE


def main() -> None:
    # print() appends the single trailing newline that entry.txt
    # ends with, so stdout matches the file byte for byte.
    print(get_line())


if __name__ == "__main__":
    main()
