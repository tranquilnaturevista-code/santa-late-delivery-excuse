#!/usr/bin/env python3
"""Santa's Late Delivery Excuse: one deterministic one-liner.

The program holds a single finished excuse, checks the competition
gate (UTF-8 text of 1 to 140 characters), and writes that exact line
to the output file on every run. No randomness, no network, no clock,
and nothing read from disk, so two runs always produce identical
results.

The joke, in brief: Santa is not blaming the reindeer, the weather,
or a satnav. He is late because he made a courteous first stop with
the parents, giving them time to rehearse taking the credit. The
setup is short, the turn lands on the final clause, and the voice is
Santa's own: warm, a little sly, and cheerfully unbothered.
"""

from pathlib import Path


ENTRY = (
    "Ho ho, sorry I'm late, kiddo — I gave your gift to your parents "
    "first; they needed a head start on pretending they bought it."
)


def choose_output_path() -> Path:
    """Prefer the competition output folder, fall back to a local one.

    The judging harness mounts an ``/output`` directory. On a home
    machine that path usually does not exist, so in that case we write
    under ``output/`` next to wherever the program was launched from,
    which keeps local testing simple.
    """
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    """Validate the entry, write it out, and report where it landed."""
    text = ENTRY.strip()

    # Competition gate: UTF-8 text of 1 to 140 characters, one line.
    # Failing loudly here is better than silently submitting something
    # the sealed scorer would reject on length alone.
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert text == ENTRY, "entry must not carry leading/trailing whitespace"
    assert len(text.splitlines()) == 1, "entry must be exactly one line"
    assert not any(c in text for c in "\n\r\t"), "entry must not contain newline or tab"
    assert all(ord(c) >= 32 for c in text), "entry must not contain control characters"
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8

    destination = choose_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {destination} ({len(text)} characters)")


if __name__ == "__main__":
    main()
