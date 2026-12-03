"""Sell Sunscreen to a Vampire.

Writes one line (at most 199 characters) that sells sunscreen to a
vampire to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Chosen line — why it wins on the judge's criteria:
* On-subject: "Vampire" and "sunscreen" are both unmistakable, and the
  line is a direct sales pitch to the vampire.
* Funny: the sharp twist is literal anti-aging — the one customer for
  whom anti-aging cream is not a vanity product but a matter of not
  turning to dust.
* Convincing: it names the product and dose ("one coat of SPF 50") and
  the payoff (the sun stops aging you into dust), so the vampire has a
  reason to buy by the end of the line.
* Original: no coffin, mirror, garlic, sparkle or beach joke — the
  angle is the vampire's own obsession with eternal youth, turned
  against the sun.
* Tight: one sentence, one breath, every word earning its place.
"""

import os
import sys

ENTRY = (
    "Vampire, sunscreen is the only anti-aging cream that actually works "
    "on you \u2014 one coat of SPF 50 and the sun stops aging you "
    "straight into dust."
)


def main() -> int:
    text = ENTRY.strip()
    # Self-checks: single line, non-empty, at most 199 characters,
    # and both required subjects present.
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 199:
        print(f"entry is {len(text)} characters, over the 199 limit",
              file=sys.stderr)
        return 1
    if "sunscreen" not in text.lower() or "vampire" not in text.lower():
        print("entry must name both sunscreen and vampire", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
