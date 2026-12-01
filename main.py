#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single horoscope line to /output/entry.txt.

The line:
    Your sign's lucky number this week is the ticket number of the bug
    you closed yesterday, reopened this morning.

Why this line (built against the published judge brief):
  1. Horoscope voice: it opens like a real forecast — "Your sign's lucky
     number this week" — and stays in second person throughout.
  2. The joke is a stinging truth, not a labelled pun: every developer has
     closed a bug only to watch it come back the next morning.
  3. Fresh: no stock material — no 404, no coffee, no "works on my
     machine", no "have you tried turning it off and on", no Mercury
     retrograde.
  4. One line, no setup followed by an explainer; the turn lands in the
     last three words ("reopened this morning").
  5. Real developer life: bug trackers, ticket numbers, reopened bugs.

Alternatives drafted and rejected, so the choice is on record:
  - "Scorpio: your on-call week will be silent, because the only alert
    that could wake you is the one you muted last month." — strong sting,
    but only on-call developers feel it; the chosen line is universal.
  - "This week you will finally delete the dead code, and discover the
    whole product was standing on it." — known trope, less fresh.
  - "Gemini: the two of you will argue in code review this week, and both
    of you wrote the code." — the twins gimmick is a labelled pun, which
    the brief warns against.
  - "The bug you could never reproduce will reproduce itself during the
    demo, in front of the client." — no horoscope framing at all.

Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters.
This line is 111 characters.
"""

import os

HOROSCOPE = (
    "Your sign's lucky number this week is the ticket number of the bug "
    "you closed yesterday, reopened this morning."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = HOROSCOPE
    if not (1 <= len(text) <= 159):
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single clean line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
