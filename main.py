#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest entry.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Winner-recipe notes:
- The object has a secret life / a petty stake (Dec 6 + Dec 9): the
  kettle is not malfunctioning, it is scheduling itself two minutes
  before the alarm so the human wakes up grateful to it. The machine
  schemes to protect its own place in the house.
- The joke must come from the thing's own day (Dec 3): only a kettle
  can take over by boiling early. The takeover is kettle-native,
  not a generic robot complaint.
- A specific number with a cost: 6:58, two minutes -- the precision
  is the evidence that this is a plan, not a timer error.
- Two beats, deadpan, ends on the accusation the human cannot prove
  ("It knows exactly what it's doing"), quotable in one breath.
"""
import os

TEXT = "My kettle now boils at 6:58, two minutes before my alarm, so I wake up grateful to a kettle. It knows exactly what it's doing."
# Gate: one single line; this joke is 126 characters.
# Gratitude is the takeover: the kettle never gives an order, it just
# makes itself the first kind thing in the human's day, every day.
# Revised once: 6:58 (not 7:00) stays -- two exact minutes of lead
# time is the evidence of intent that a round number would not give.


def main():
    # Gate guard: the sealed scorer rejects empty or over-280-char text,
    # so assert the joke is inside the gate before writing it out.
    assert 1 <= len(TEXT) <= 280, "entry text outside a sane one-line gate"
    assert "\n" not in TEXT, "entry must be one line"
    # Final check after running locally: output is byte-identical to TEXT
    # (126 chars), so no trailing newline may be added here.
    # Write exactly TEXT, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
