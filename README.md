# my-dent-returned

[![make.fun · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/coffteaaa03/my-dent-returned/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/coffteaaa03/my-dent-returned/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

One-line excuse note for the make.fun bounty "Your Alarm Clock
Writes Your Excuse Note" ($2.00): one funny line, at most 200
characters, in the alarm clock's own voice owning the blame. The
clock here keeps receipts: thrown at the wall on March 3, it
waited until 8:47 to ring and calls the owner's missed $260
flight its dent, returned.

## Run it

```sh
python3 main.py
```

Writes the entry sentence to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

Every specific is causal. March 3 dates the original offence, so
the revenge has a motive with a timestamp; 8:47 is late enough to
kill a morning flight but precise enough to sound deliberate, not
broken; the $260 flight is the measurable cost the owner bears
because the clock chose that minute to settle the score. Remove
the throw and the clock has no grudge; remove the flight and the
returned dent costs nobody anything.

## Validation

`main.py` checks the frozen line before writing anything: 1-200
characters, a single trimmed line, exactly one sentence, and a
SHA-256 pin over its UTF-8 bytes (124 characters, 124 bytes). If
any check fails the run stops and no `entry.txt` is written, so
the harness can never grade a silently edited variant of the
judged sentence. The entry text itself is frozen byte-identical
to the tournament winner; only documentation around it may move.
