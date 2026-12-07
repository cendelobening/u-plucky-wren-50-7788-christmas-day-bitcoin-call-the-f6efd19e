#!/usr/bin/env python3
"""Christmas Day Bitcoin Call -- best-reasoned BTC forecast.

Writes a tight, evidence-based Bitcoin outlook to /output/entry.txt
(the graded file). Pure Python standard library only; no network, no
clock, no randomness: the output is fully deterministic.
"""

import os

OUTLOOK = (
    "Bitcoin trades near $46,300 on 7 Dec 2026, rebounding from a $40,953 "
    "weekend low -- its lowest since January 2024; Dec 6 closed at "
    "$47,201. The sell-off was driven by fears that AI advances could break "
    "current encryption; the snap-back shows buyers still defend $41,000. "
    "US spot ETFs bled $1.38B in December's first four sessions (November: "
    "a record $6.2B out), led by BlackRock's IBIT -- institutional selling "
    "set the tone. Into Christmas, two drivers matter: whether the "
    "encryption fear fades, and whether ETF outflows reverse. Thin holiday "
    "liquidity will exaggerate moves. CALL: $49,000 on Christmas Day 2026, "
    "range $43,000-$54,000, confidence 55%. Wrong if BTC closes below "
    "$41,000 again or a credible encryption break is demonstrated; right if "
    "ETF flows turn positive and $47,000 breaks."
)

OUTPUT_PATH = "/output/entry.txt"


def resolve_output_path():
    """Return /output/entry.txt, falling back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return OUTPUT_PATH
    except OSError:
        return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    text = OUTLOOK.strip()
    if not 1 <= len(text) <= 800:
        raise SystemExit("entry must be 1-800 characters, got %d" % len(text))
    path = resolve_output_path()
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
