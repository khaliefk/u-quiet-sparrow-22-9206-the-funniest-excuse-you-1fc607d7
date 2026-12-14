#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With: one line, at most 120 characters.

Judge brief, in order: (1) it must work as an excuse for oversleeping,
(2) the comic turn must be fresh, (3) it must land in a single reading,
(4) specific concrete detail over vague alarm/morning groaning,
(5) tight, rhythmic wording with every word earning its place.

Candidates weighed against that brief:

1. Dream commute: a full concrete routine (got up / showered / commuted)
   that turns out to have been unpaid dream labour. Freshest turn, clearest
   mechanism (the dream convinced me I was already up), punch last.
2. Alarm resignation: tight personification, but snooze jokes are the
   most reheated territory in the field.
3. Fourteen alarms as a concert: vivid image, weaker excuse mechanism:
   it never says why I stayed asleep.
4. Cat as weighted blanket: specific and visual, but cat-on-face is a
   familiar setup and the subscription tail pads the line.
5. Smartwatch respect: modern and clear, punch is gentle rather than
   a turn; risks losing to anything with a harder final beat.
6. Phone across the room / side quest: relatable loop, gaming tag is
   decoration rather than the joke itself.
7. Brain filed it under spoilers: fresh phrase, abstract; no concrete
   detail to carry it (criterion 4).
8. Morning still buffering: short and neat, exactly the vague
   morning groan criterion 4 warns against.
9. Negotiated snooze to coma: escalation works, "legally binding coma"
   is a stock exaggeration.
10. Dream-me hit snooze: overlaps candidate 1's dream territory with a
    smaller payoff.
11. Alarm set for p.m.: clean classic mix-up, but the oldest excuse
    in the book; freshness (criterion 2) sinks it head to head.

Winner: candidate 1. It is the only line with a three-beat concrete
setup, a reason for not waking (I believed I already had), and a final
reframe: the whole morning done twice, unpaid: that no alarm, cat,
or bed line in the field will duplicate.
"""

import os

CANDIDATES = [
    "I dreamed I got up, showered, and commuted, so waking at noon meant I'd done the whole morning unpaid twice.",
    "My alarm rang at seven, I said 'five more minutes,' and it apparently took that as its resignation letter.",
    "I set fourteen alarms; my body just treated them as a concert and clapped from under the blanket.",
    "My cat sat on my face at 6 a.m. and I mistook it for a weighted blanket I wasn't allowed to cancel.",
    "My smartwatch saw I was in deep sleep and, out of respect, decided not to tell me about my alarm.",
    "I put my phone across the room, got up to silence it, then sleepwalked back like that was just a side quest.",
    "I woke at seven, checked the time, and my brain filed it under spoilers and went back to sleep.",
    "The sun came up so quietly I assumed the morning was still buffering.",
    "My alarm did go off; I negotiated it down to a snooze, then a nap, then a legally binding coma.",
    "I heard my alarm inside a dream, so dream-me hit snooze and real-me had to pay for it.",
    "I set the alarm for 6:30 p.m. and spent all morning congratulating myself on being early.",
]

WINNER = CANDIDATES[0]


def main() -> None:
    line = WINNER.strip()
    assert 1 <= len(line) <= 120, f"entry is {len(line)} characters, gate is 1-120"
    assert "\n" not in line
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
