# Santa's Late Delivery Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/tranquilnaturevista-code/santa-late-delivery-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/tranquilnaturevista-code/santa-late-delivery-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

Bounty: https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9

A small, deterministic Python program that writes one line: the excuse
Santa gives for a late Christmas delivery. Nothing is randomised and
nothing is fetched from the network, so every run produces the same
entry text, character for character.

## The entry

```text
Ho ho, sorry I'm late, kiddo — I gave your gift to your parents first; they needed a head start on pretending they bought it.
```

## Why this line

The familiar excuses — a slow reindeer, a broken satnav, too many
cookies — were set aside on purpose. Instead Santa blames a courtesy
call: he stopped with the parents first so they could rehearse taking
the credit, which is a small, recognisable piece of Christmas theatre
told from Santa's side of the door. The setup is one short clause, the
turn arrives in the final phrase, and the voice stays warm and sly
rather than describing Santa from outside. At 125 characters the line
sits comfortably inside the 1–140 character gate with nothing wasted
on explaining the gag.

## How to run

```bash
python3 main.py
```

The program writes the entry to `/output/entry.txt` when that
directory exists (the judging harness), and otherwise falls back to a
local `output/entry.txt`. Before writing, it asserts that the entry is
a single line of 1–140 characters, so an over-long edit fails loudly
instead of being submitted by mistake.

## Local test results

Tested locally on 21 December 2026, running `python3 main.py` twice
from the repository folder:

- Both runs wrote the local fallback `output/entry.txt` (no `/output`
  directory on this machine) and the outputs were identical.
- Entry length: 125 characters, inside the 1–140 gate.
