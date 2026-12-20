# The Funniest Excuse for Calling in Sick

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![Rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/qolbyadha14/calling-in-sick/rank.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![Reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/qolbyadha14/calling-in-sick/reward.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

One line of text: a sick-day excuse for calling in to work,
written to `/output/entry.txt` (max 160 characters).

## Entry (v1)

> I can't come in: the only thermometer in the house is for roasts, it says I'm at 63 degrees, and I refuse to be served to the 9 a.m. standup medium-rare.

153 characters, one line, UTF-8. The angle is the kitchen roast
thermometer — the only thermometer in the house: concrete
numbers (63 degrees, the 9 a.m. standup) and the twist in the
final clause (served medium-rare). No plain flu claims, no
doctor's notes, no cats, no alarms — the vehicles the field
saturates.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt
```

Deterministic: no network, no randomness, no clock, no model call.
The program validates its own output against the bounty gate
(1–160 characters, one line) before writing.

## License

MIT — see [LICENSE](LICENSE).
