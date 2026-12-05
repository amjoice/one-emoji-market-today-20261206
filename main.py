#!/usr/bin/env python3
"""One Emoji for the Market Today - make.fun entry (program/v1).

Writes exactly one emoji to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). No words, no newline.

Candidate sparring against today's tape (5 Dec 2026: BTC flash-
crashed about 15% in hours to below $42k, first time since
Jan 2024, roughly $3.6B liquidated mostly longs, Fear and
Greed at 2-9, extreme fear):

  chart-decreasing - literal, correct, boring. Half the field.
  bear             - literal bear market, boring.
  fire             - "burning", common, says nothing new.
  skull            - dead, common, no market in it.
  blood-drop       - "bloodbath" slang, sharp, but gore-literal
                     and nobody's face is in it.
  headstone        - RIP leveraged longs, funny, close second.
  screaming-face   - matches extreme fear, generic reaction.
  roller-coaster   - volatility, but today was one way: down.
  melting-face     - WINNER. The price melted AND the holder
                     is melting, still smiling. One glyph does
                     both jobs, and it is the funniest because
                     it is a person, not a chart.

The pick: melting face (U+1FAE0). A single code point, no ZWJ
sequence, no variation selector, so the one-emoji gate passes
cleanly. No trailing newline, no extra whitespace.
"""

import os

# Final pick: U+1FAE0 MELTING FACE - portfolio melting, trader
# melting, still smiling through a flash crash. One code point.
EMOJI = "\U0001FAE0"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    if len(EMOJI) != 1 or not EMOJI.strip():
        raise ValueError("entry must be exactly one emoji")
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    print("wrote", target, EMOJI)


if __name__ == "__main__":
    main()
