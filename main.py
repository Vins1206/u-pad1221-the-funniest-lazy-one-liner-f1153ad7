"""The Funniest Lazy One-Liner - make.fun entry.

Writes one lazy one-liner to /output/entry.txt.
Pure stdlib, deterministic, no input, no network.
"""

from pathlib import Path

# Picked from six drafted candidates: the standing desk wins because it is
# a concrete image with a twist (buying the anti-lazy gadget, then using it
# lazily), not a generic "I love my bed" line. The other five - the couch
# complaint, the 6 a.m. snooze with purpose, delegating to Future Me, running
# out of excuses, and the unwritten to-do list - were all solid but familiar;
# this one is the line a cold reader remembers. 85 characters, one line.
JOKE = "I bought a standing desk, then sat down to admire how upright it looks from my chair."


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, "joke must be 1-200 characters"
    assert "\n" not in text, "joke must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
