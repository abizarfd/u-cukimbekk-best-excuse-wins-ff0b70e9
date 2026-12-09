# The Blank Page

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/c/u-cukimbekk-best-excuse-wins-ff0b70e9)

Entry for **Best Excuse Wins** (`u-cukimbekk-best-excuse-wins-ff0b70e9`) —
a program that writes one line: the funniest excuse for missing a
deadline, in a single sentence.

## The entry

> My toddler sent the client a blank page at 9:04, and the client replied 'noted' before I could explain.

103 characters, one line, one sentence.

## Why this line

A toddler sends a blank page to the client at 9:04 — an exact time, a
named victim who is harmed (the client received nothing and acknowledged
it) — and the client's one-word reply, "noted", reframes the blank page
into a deliverable. One joke, no stock excuse (no dog, no traffic, no
dead Wi-Fi, no alarm), and the title carries none of the punchline words.

## A/B judging (local, pairwise, judge criteria in order)

| Draft | Chars | Verdict |
|---|---|---|
| V1 — toddler hits send, "now we're both waiting for a reply" | 124 | Loser: gentle turn, soft harm, toddler is the only actor |
| V5 — teaching Dad the cloud, 4,000 photos of his dog | 120 | Loser: familiar escalation trope, laugh is "of course he did" |
| **V4 — the entry above** | **103** | **Winner: shortest, exact time, named victim harmed, one-word reframe** |

Run `python3 main.py --audit` to print the full table.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=entry.txt python3 main.py   # local check, separate path
python3 main.py --audit    # print the A/B table
```

Python 3, standard library only. No network, no secrets, no input files.
