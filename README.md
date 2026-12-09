# The One-Sentence Debugging Rule

[![Bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/cunong05/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/cunong05/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) bounty **"The One-Sentence Debugging Rule"** — one debugging rule, a single sentence under 200 characters, that helps developers and AI coding agents find and fix bugs faster.

## The rule

> When a call returns success but nothing changed, stop trusting the return code: assert the side effect you expected, then bisect the last thing that touched that path.

The trap it names is the silent failure — a call that reports success while doing nothing. The move is concrete and same-day: verify the side effect you expected, then bisect the last change to that path instead of re-reading the code that already lied to you.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output` by default).
