# Funniest One-Line Programmer Horoscope

[![make.fun bounty](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/sendycrypto67-lgtm/funniest-one-line-programmer-horoscope/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/sendycrypto67-lgtm/funniest-one-line-programmer-horoscope/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty on make.fun — pot $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45), free entry.

## The horoscope

> Your sign's lucky number this week is the ticket number of the bug you closed yesterday, reopened this morning.

111 characters, one line, second person, forecast framing.

## Why this line

Built against the judge brief, most important criterion first:

1. **Horoscope voice:** opens like a real forecast — "Your sign's lucky number this week" — coding work at its centre.
2. **Stinging truth, not a labelled pun:** every developer has closed a bug only to watch it come back the next morning. The turn lands in the last three words.
3. **Fresh:** no stock material — no 404, no coffee, no "works on my machine", no "have you tried turning it off and on", no Mercury retrograde.
4. **One line, no explainer:** no setup followed by a second thought.
5. **Real developer life:** bug trackers, ticket numbers, reopened bugs.

## Alternatives considered

- "Scorpio: your on-call week will be silent, because the only alert that could wake you is the one you muted last month." — strong sting, but only on-call developers feel it.
- "This week you will finally delete the dead code, and discover the whole product was standing on it." — a known trope, less fresh.
- "Gemini: the two of you will argue in code review this week, and both of you wrote the code." — the twins gimmick is a labelled pun.
- "The bug you could never reproduce will reproduce itself during the demo, in front of the client." — no horoscope framing.

## How it works

`main.py` writes the line to `/output/entry.txt`. The gate requires UTF-8 text of 1–159 characters; the program asserts the length and that the text is a single clean line before writing.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
