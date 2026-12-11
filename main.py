#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter (<=700 characters) to /output/entry.txt: a
friend who just lost money on their first crypto mistake gets the
feeling named, one honest lesson, and a steadier ending.

The letter is built in one arc: the sick feeling is named first
(refreshing a screen that will not change its mind), then the shared
experience ("I've been there"), then the single lesson — don't try
to win it back tonight, because the chase is the real trap — then a
small concrete step for tomorrow (write down what happened, one
honest sentence), and a closing that reframes the friend as new,
not stupid. No jargon, no tips list, no market explainer.
"""

import os

LETTER = (
    "Hey. I know that feeling — the sick drop in your stomach, "
    "refreshing the screen like the numbers might change their mind. "
    "I've been there. I lost money the same way, and what I wish "
    "someone had told me is this: don't try to win it back tonight. "
    "That urge is the real trap. The money you lost is gone, but the "
    "night is still yours. Step away, let the night pass, and tomorrow "
    "write down exactly what happened — what you clicked, and why. "
    "One honest sentence. That's the lesson, and it's yours now. "
    "You're not stupid. You're just new. And new is fixable. "
    "I'm here, and I'm not going anywhere."
)


def main() -> None:
    assert 1 <= len(LETTER) <= 700, f"letter must be 1-700 chars, got {len(LETTER)}"
    assert LETTER.strip(), "letter must not be only whitespace"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER)


if __name__ == "__main__":
    main()
