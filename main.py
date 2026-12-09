#!/usr/bin/env python3
"""Best Excuse Wins — entry writer.

Competition: u-cukimbekk-best-excuse-wins-ff0b70e9 ("Best Excuse Wins").
Task: write ONE line — the funniest excuse for missing a deadline,
in a single sentence — to /output/entry.txt (or $OUTPUT_PATH, which
local checks use so parallel agents never share the live path).

Title: "The Blank Page"

A/B judging (local, pairwise, two directions, judge criteria in order:
on-subject, real voice + specific detail, surprise/turn, lands on first
reading, tight) over three drafts:

  V1 (loser): "I was typing the final line when my toddler hit send on a
  blank email to the client, and now we're both waiting for a reply."
  Loses: the turn is gentle, not a reframe — "waiting for a reply" is
  cute, not sharp; 124 chars but the harm is soft (nobody loses
  anything yet) and the toddler stays the only actor.

  V5 (loser): "Sorry - I spent the deadline teaching Dad the cloud, and
  he deleted the report to make room for 4,000 photos of his dog."
  Loses to V4: four beats and a named human, but the turn is a familiar
  escalation trope (parent + phone photos); the laugh is "of course he
  did", not a reframe of what came before.

  V4 (WINNER, the entry below): "My toddler sent the client a blank
  page at 9:04, and the client replied 'noted' before I could explain."
  Wins: shortest (103 chars); an exact timestamp (9:04, per the
  winner-learnings rule that one-liners need an exact number/time);
  a named victim who is harmed (the client received nothing and
  acknowledged it); and a single-word reframe at the end — "noted"
  turns a blank page into a deliverable. One joke, one sentence,
  no second clause explaining the joke.

Winner-learnings applied (see ~/workspace/makefun/winner-learnings.md):
  - concrete human scene + turn at the END (last word flips the first);
  - title = a concrete object ("The Blank Page"), never the punchline
    word ("noted" appears nowhere in the title);
  - one joke per entry; no stock excuse (no dog ate it, no traffic,
    no dead Wi-Fi, no alarm) — the toddler is the saboteur, the client
    is the straight man, and the joke is the client's reply;
  - open with the consequence, no softening opener ("Before you panic");
  - every word carries weight: 103 of 140 characters, nothing tacked on.
"""

import os
import sys

ENTRY = (
    "My toddler sent the client a blank page at 9:04, "
    "and the client replied 'noted' before I could explain."
)

TITLE = "The Blank Page"

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text):
    """Check the gate: UTF-8, 1-140 chars, one line, one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d chars, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not valid UTF-8
    return text


def write_entry(path):
    """Validate the entry, then write it (no trailing newline)."""
    text = validate_entry(ENTRY)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


VARIANTS = [
    (
        "V1",
        "I was typing the final line when my toddler hit send on a blank "
        "email to the client, and now we're both waiting for a reply.",
        "loser: gentle turn, soft harm, toddler is the only actor",
    ),
    (
        "V5",
        "Sorry - I spent the deadline teaching Dad the cloud, and he "
        "deleted the report to make room for 4,000 photos of his dog.",
        "loser: familiar escalation trope, laugh is 'of course he did'",
    ),
    (
        "V4",
        ENTRY,
        "WINNER: shortest, exact time 9:04, named victim harmed, "
        "one-word reframe ('noted') turns a blank page into a deliverable",
    ),
]


def audit_variants():
    """Print the local A/B table: each draft, its length, its verdict.

    Original helper, written for this entry's revision pass: it re-runs
    the pairwise reasoning recorded in the module docstring as a
    checkable table, so a reviewer can see why V4 beat V1 and V5
    without re-reading the brief. It never changes the entry.
    """
    print("title: %s" % TITLE)
    print("entry: %s" % ENTRY)
    print("entry chars: %d (gate %d-%d)" % (len(ENTRY), MIN_CHARS, MAX_CHARS))
    print()
    print("A/B variants (judge criteria, in order):")
    for tag, text, verdict in VARIANTS:
        print("  %s [%3d chars] %s" % (tag, len(text), verdict))
        print("      %s" % text)
    print()
    print("winner: V4 — one joke, one sentence, turn in the last word")


def main(argv=None):
    """Write the entry and report what was written."""
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("--audit", "--list"):
        audit_variants()
        return 0
    path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    if args:
        path = args[0]
    text = write_entry(path)
    print("%s (%d chars) -> %s" % (TITLE, len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
