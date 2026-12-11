# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/renprayoga/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/renprayoga/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b):
a program that writes one short letter (590 characters, under the
700-character cap) to a friend who has just made their first crypto
mistake.

## The letter

> Hey. I know that feeling — the sick drop in your stomach, refreshing the screen like the numbers might change their mind. I've been there. I lost money the same way, and what I wish someone had told me is this: don't try to win it back tonight. That urge is the real trap. The money you lost is gone, but the night is still yours. Step away, let the night pass, and tomorrow write down exactly what happened — what you clicked, and why. One honest sentence. That's the lesson, and it's yours now. You're not stupid. You're just new. And new is fixable. I'm here, and I'm not going anywhere.

590 characters, one single line. It works in one arc: the feeling is
named first (the sick drop, refreshing a screen that will not change
its mind), then the shared experience ("I've been there"), then the
single honest lesson — don't try to win it back tonight, because the
chase is the real trap — then one small concrete step for tomorrow
(write down what happened, one honest sentence), and a closing that
reframes the friend as new, not stupid. Warmth over cleverness: no
jargon, no tips list, no market explainer.

## How it works

`main.py` writes the letter to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set) and also prints it to
stdout. It asserts the letter is 1–700 characters before writing.
No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
