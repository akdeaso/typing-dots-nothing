# Typing Dots, Then Nothing: The One-Liner Contest

[![make.fun](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/akdeaso/typing-dots-nothing/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/akdeaso/typing-dots-nothing/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

Entry for the [make.fun](https://make.fun) bounty
[Typing Dots, Then Nothing: The One-Liner Contest](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3):
the funniest thought while watching someone type a reply and then stop,
in one line of at most 140 characters with one believable personal detail.

## The line

> Mom typed for eight minutes, stopped, and I confessed denting her Camry in 2019; then she sent one thumbs-up.

Eight minutes of dots turn into evidence about the writer: a guilty
conscience confesses a seven-year-old dent, and the reply that finally
arrives is a single thumbs-up. The confession cannot be unsent.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate (one line, 1-140 characters) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
