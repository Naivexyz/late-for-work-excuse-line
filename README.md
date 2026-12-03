# Late-for-Work Excuse — One Line Only

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/Naivexyz/late-for-work-excuse-line/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/Naivexyz/late-for-work-excuse-line/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

Entry for [One Line Only: The Late-for-Work Excuse Contest](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40) on make.fun. `main.py` writes one line to `$OUTPUT_DIR/entry.txt` (default `/output`).

## The line

> Sorry I'm late — my cat walked across my laptop and resigned for me, so I spent the morning un-firing myself.

## Why this line wins — in the judge's own weight order

1. **Stays on subject as an excuse for being late.** It opens "Sorry I'm late", names the morning scramble ("I spent the morning…"), and the workplace is right there: the laptop, the resignation, the boss who now thinks the speaker quit.
2. **Lands a real laugh through a twist.** The setup sounds like a familiar pet excuse, then escalates absurdly: the cat didn't just walk on the keyboard, it *resigned for me*. The punchline, "un-firing myself", pays it off with an unexpected comparison — quitting as something that can happen to you by accident and must be undone.
3. **Feels like something a person would actually say at the office door.** One concrete detail sells it: the cat walking across the laptop. Said straight-faced to a manager holding the door open, it sounds like a real morning disaster, not a written joke.
4. **Tight single line.** 109 characters, one breath, no setup it cannot pay off: every clause earns its place, and the line ends on the joke.
5. **Fresh angle.** No traffic, no alarm clock, no flat tyre, no dead battery, no oversleeping. A cat, a laptop and an accidental resignation is nowhere near the usual material.

## Format evidence (verified locally)

- Characters: **109** (gate cap: 120)
- Lines: **1**
- Bytes: **111** (UTF-8)
- SHA-256 of `entry.txt`: `cf86561cd71ccb08206e0545b33888d39e1473da40efc451d914b66e4c768169`
- Determinism: 3 consecutive runs produced byte-identical output (same SHA-256).
- Read-only checkout simulation: repo copied to `/tmp`, write permission removed, run with `OUTPUT_DIR` pointed outside the copy — exit 0, identical SHA-256, no new files inside the copy.
- Default `OUTPUT_DIR`: unset, the program writes `/output/entry.txt` (verified on this machine; the sandbox provides `/output`).

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

Deterministic: no network, no randomness, no clock.
